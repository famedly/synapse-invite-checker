# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""
The TI's PKI, as far as the signature of the federation list needs it. The checks are
those of famedly/tim-proxy, crates/tim-federation-list.
"""

import base64
import datetime
import logging
import os
from collections.abc import Iterable, Sequence
from pathlib import Path

from cryptography import x509
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from cryptography.x509 import ocsp
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
from OpenSSL.crypto import X509, X509Store, X509StoreContext

logger = logging.getLogger(__name__)

# The common-pki certHash extension (gemSpec_PKI GS-A_4693-01)
CERT_HASH_OID = x509.ObjectIdentifier("1.3.36.8.3.13")
# CertHash ::= SEQUENCE { hashAlgorithm AlgorithmIdentifier, certificateHash OCTET
# STRING } up to the hash itself, for SHA-256 without and with the optional NULL
CERT_HASH_PREFIXES = (
    bytes.fromhex("302f300b06096086480165030402010420"),
    bytes.fromhex("3031300d060960864801650304020105000420"),
)

# GS-A_4957-01 allows up to 32, but the responders of the TI (PU and RU) call a request
# with more than 30 malformed
OCSP_NONCE_OCTETS = 16

# How far producedAt of an OCSP response may lie in the past and in the future
# (gemSpec_PKI A_23225)
OCSP_MAX_AGE = datetime.timedelta(hours=1)
OCSP_MAX_SKEW = datetime.timedelta(minutes=5)


class OcspError(Exception):
    """The OCSP responder did not call the certificate good"""


def _now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc)


def load_certificate(path: str) -> x509.Certificate:
    """Load a PEM or DER file"""
    data = Path(path).read_bytes()
    if b"-----BEGIN" in data:
        return x509.load_pem_x509_certificate(data)
    return x509.load_der_x509_certificate(data)


def common_name(name: x509.Name) -> str:
    """The CN of a name, which is how gematik's download server names CA files"""
    return str(name.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value)


def _is_issued_by(cert: x509.Certificate, issuer: x509.Certificate) -> bool:
    try:
        cert.verify_directly_issued_by(issuer)
    except (InvalidSignature, TypeError, UnsupportedAlgorithm, ValueError):
        return False
    return True


def _is_valid_now(cert: x509.Certificate) -> bool:
    return cert.not_valid_before_utc <= _now() <= cert.not_valid_after_utc


def _subject_and_key(cert: x509.Certificate) -> tuple[x509.Name, bytes]:
    return cert.subject, cert.public_key().public_bytes(
        Encoding.DER, PublicFormat.SubjectPublicKeyInfo
    )


def _load_base64(certs: Iterable[str | None]) -> list[x509.Certificate]:
    loaded = []
    for cert in certs:
        if cert:
            try:
                certificate = x509.load_der_x509_certificate(base64.b64decode(cert))
                certificate.public_key()  # raises if its algorithm is unknown
                loaded.append(certificate)
            except (UnsupportedAlgorithm, ValueError) as e:
                logger.warning("Skipping an unreadable TI root certificate: %r", e)
    return loaded


def import_roots(
    trusted: Sequence[x509.Certificate], entries: Iterable[dict[str, str]]
) -> list[x509.Certificate]:
    """
    Add every root of gematik's roots.json that a trusted root vouches for with a
    cross-certificate, until none is left.

    Args:
        trusted: the roots trusted so far
        entries: the content of roots.json. `next` and `prev` of an entry are
            cross-certificates which that root issued for its successor and predecessor

    Returns: the roots trusted from now on
    """
    candidates: dict[tuple[x509.Name, bytes], x509.Certificate] = {}
    crosses: list[x509.Certificate] = []
    for entry in entries:
        for root in _load_base64([entry.get("cert")]):
            candidates[_subject_and_key(root)] = root
        crosses += _load_base64([entry.get("next"), entry.get("prev")])

    roots = list(trusted)
    # Grows while it is walked: each new root may vouch for others
    for root in roots:
        for cross in crosses:
            vouched = candidates.get(_subject_and_key(cross))
            if (
                vouched is not None
                and vouched not in roots
                and _is_valid_now(cross)
                and _is_issued_by(cross, root)
            ):
                logger.info("Trusting the TI root %s", common_name(vouched.subject))
                roots.append(vouched)
    return roots


def verify_chain(
    signer: x509.Certificate,
    issuer: x509.Certificate,
    roots: Iterable[x509.Certificate],
) -> None:
    """Raise X509StoreContextError unless `signer` chains to a root through `issuer`"""
    store = X509Store()
    for root in roots:
        store.add_cert(X509.from_cryptography(root))
    X509StoreContext(
        store, X509.from_cryptography(signer), chain=[X509.from_cryptography(issuer)]
    ).verify_certificate()


def ocsp_request(
    signer: x509.Certificate, issuer: x509.Certificate
) -> ocsp.OCSPRequest:
    """The question whether `signer` is good, with a nonce (gemSpec_PKI GS-A_4957-01)"""
    return (
        ocsp.OCSPRequestBuilder()
        .add_certificate(signer, issuer, hashes.SHA1())
        .add_extension(x509.OCSPNonce(os.urandom(OCSP_NONCE_OCTETS)), critical=False)
        .build()
    )


def check_ocsp_response(
    raw_response: bytes,
    request: ocsp.OCSPRequest,
    signer: x509.Certificate,
    issuer: x509.Certificate,
) -> None:
    """Raise OcspError unless the responder of `issuer` calls `signer` good, now"""
    try:
        response = ocsp.load_der_ocsp_response(raw_response)
        status = response.response_status
        if status != ocsp.OCSPResponseStatus.SUCCESSFUL:
            raise OcspError(f"The OCSP responder said {status.name}")
        _check_ocsp_answer(response, request, signer, issuer)
    except (ValueError, x509.ExtensionNotFound) as e:
        raise OcspError(f"Not an OCSP response of the TI: {e}") from e


def _check_ocsp_answer(
    response: ocsp.OCSPResponse,
    request: ocsp.OCSPRequest,
    signer: x509.Certificate,
    issuer: x509.Certificate,
) -> None:
    # Either the CA itself answers, or a responder it issued a certificate for
    responders = [
        issuer,
        *(cert for cert in response.certificates if _is_responder_of(cert, issuer)),
    ]
    if not any(_has_signed(responder, response) for responder in responders):
        raise OcspError("The OCSP response is not signed for the CA of the signer")

    age = _now() - response.produced_at_utc
    if not -OCSP_MAX_SKEW <= age <= OCSP_MAX_AGE:
        raise OcspError("The OCSP response is not current")

    nonce = request.extensions.get_extension_for_class(x509.OCSPNonce).value
    for extension in response.extensions:
        if isinstance(extension.value, x509.OCSPNonce) and extension.value != nonce:
            raise OcspError("The OCSP response answers another request")

    # The attributes below only exist when there is exactly one answer
    if (
        response.serial_number != request.serial_number
        or response.issuer_key_hash != request.issuer_key_hash
        or response.issuer_name_hash != request.issuer_name_hash
    ):
        raise OcspError("The OCSP response is about another certificate")
    if response.certificate_status != ocsp.OCSPCertStatus.GOOD:
        raise OcspError(
            f"The signer of the federation list is {response.certificate_status.name}"
        )

    # The responder knows this very certificate, not only its serial number
    cert_hash = response.single_extensions.get_extension_for_oid(CERT_HASH_OID).value
    fingerprint = signer.fingerprint(hashes.SHA256())
    if not isinstance(cert_hash, x509.UnrecognizedExtension) or cert_hash.value not in [
        prefix + fingerprint for prefix in CERT_HASH_PREFIXES
    ]:
        raise OcspError("The OCSP responder knows another certificate")


def _is_responder_of(cert: x509.Certificate, issuer: x509.Certificate) -> bool:
    try:
        usage = cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value
    except (ValueError, x509.ExtensionNotFound):
        return False
    return (
        ExtendedKeyUsageOID.OCSP_SIGNING in usage
        and _is_valid_now(cert)
        and _is_issued_by(cert, issuer)
    )


def _has_signed(responder: x509.Certificate, response: ocsp.OCSPResponse) -> bool:
    key = responder.public_key()
    algorithm = response.signature_hash_algorithm
    if not isinstance(key, ec.EllipticCurvePublicKey) or not isinstance(
        algorithm, hashes.SHA256
    ):
        return False
    try:
        key.verify(response.signature, response.tbs_response_bytes, ec.ECDSA(algorithm))
    except InvalidSignature:
        return False
    return True
