# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""
The checks of the federation list's signer, against a small PKI built like the TI's:
root -> component CA -> signer and OCSP responder, all on brainpoolP256r1.
"""

import base64
import datetime
import json
import types
import unittest
from dataclasses import dataclass
from unittest.mock import AsyncMock, patch

import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding
from cryptography.x509 import ocsp
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
from jwcrypto import jwk, jws
from OpenSSL.crypto import X509StoreContextError
from parameterized import parameterized
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor

from synapse_invite_checker import InviteChecker, pki
from synapse_invite_checker.invite_checker import ROOTS_CHECK_INTERVAL_MS
from tests.base import FederatingModuleApiTestCase

# Taken at import, before FederatingModuleApiTestCase.setUpClass() mocks it out
_real_check_ocsp = InviteChecker._check_ocsp

NOW = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
DAY = datetime.timedelta(days=1)


@dataclass
class Identity:
    cert: x509.Certificate
    key: ec.EllipticCurvePrivateKey

    def base64(self) -> str:
        return base64.b64encode(self.cert.public_bytes(Encoding.DER)).decode()


def issue(
    name: str,
    issuer: Identity | None = None,
    key: ec.EllipticCurvePrivateKey | None = None,
    is_ca: bool = False,
    is_responder: bool = False,
    expires: datetime.datetime = NOW + DAY,
) -> Identity:
    key = key or ec.generate_private_key(ec.BrainpoolP256R1())
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
    builder = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer.cert.subject if issuer else subject)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(NOW - 10 * DAY)
        .not_valid_after(expires)
        .add_extension(x509.BasicConstraints(ca=is_ca, path_length=None), critical=True)
    )
    if is_responder:
        builder = builder.add_extension(
            x509.ExtendedKeyUsage([ExtendedKeyUsageOID.OCSP_SIGNING]), critical=False
        )
    return Identity(builder.sign(issuer.key if issuer else key, hashes.SHA256()), key)


def der(tag: int, *content: bytes) -> bytes:
    body = b"".join(content)
    if len(body) < 0x80:
        return bytes([tag, len(body)]) + body
    length = len(body).to_bytes((len(body).bit_length() + 7) // 8, "big")
    return bytes([tag, 0x80 | len(length)]) + length + body


def der_time(time: datetime.datetime) -> bytes:
    return der(0x18, time.strftime("%Y%m%d%H%M%SZ").encode())


SEQUENCE, OCTETS, OID = 0x30, 0x04, 0x06
SHA1 = der(SEQUENCE, der(OID, bytes.fromhex("2b0e03021a")), der(0x05))
SHA256 = der(SEQUENCE, der(OID, bytes.fromhex("608648016503040201")))
ECDSA_SHA256 = der(SEQUENCE, der(OID, bytes.fromhex("2a8648ce3d040302")))
OCSP_BASIC = der(OID, bytes.fromhex("2b0601050507300101"))
OCSP_NONCE = der(OID, bytes.fromhex("2b0601050507300102"))
CERT_HASH = der(OID, bytes.fromhex("2b2408030d"))

GOOD, REVOKED, UNKNOWN = der(0x80), der(0xA1, der_time(NOW)), der(0x82)


def ocsp_response(
    request: ocsp.OCSPRequest,
    signer: Identity,
    responder: Identity,
    status: bytes = GOOD,
    produced_at: datetime.datetime | None = None,
    cert_hash: bool = True,
    nonce: bytes | None = None,
) -> bytes:
    """
    By hand, because the builder of cryptography can not add the extension certHash,
    which the TI's responder always sends
    """
    serial = request.serial_number
    cert_id = der(
        SEQUENCE,
        SHA1,
        der(OCTETS, request.issuer_name_hash),
        der(OCTETS, request.issuer_key_hash),
        der(0x02, serial.to_bytes(serial.bit_length() // 8 + 1, "big")),
    )
    fingerprint = der(OCTETS, signer.cert.fingerprint(hashes.SHA256()))
    single_extensions = der(
        0xA1,
        der(
            SEQUENCE,
            der(SEQUENCE, CERT_HASH, der(OCTETS, der(SEQUENCE, SHA256, fingerprint))),
        ),
    )
    if nonce is None:
        nonce = request.extensions.get_extension_for_class(x509.OCSPNonce).value.nonce
    tbs = der(
        SEQUENCE,
        der(0xA2, der(OCTETS, bytes(20))),
        der_time(produced_at or datetime.datetime.now(datetime.timezone.utc)),
        der(
            SEQUENCE,
            der(
                SEQUENCE,
                cert_id,
                status,
                der_time(NOW),
                single_extensions if cert_hash else b"",
            ),
        ),
        der(
            0xA1,
            der(
                SEQUENCE,
                der(SEQUENCE, OCSP_NONCE, der(OCTETS, der(OCTETS, nonce))),
            ),
        ),
    )
    basic = der(
        SEQUENCE,
        tbs,
        ECDSA_SHA256,
        der(0x03, b"\0", responder.key.sign(tbs, ec.ECDSA(hashes.SHA256()))),
        der(0xA0, der(SEQUENCE, responder.cert.public_bytes(Encoding.DER))),
    )
    return der(
        SEQUENCE,
        der(0x0A, b"\0"),
        der(0xA0, der(SEQUENCE, OCSP_BASIC, der(OCTETS, basic))),
    )


ROOT = issue("ROOT1", is_ca=True)
CA = issue("CA1", ROOT, is_ca=True)
SIGNER = issue("signer", CA)
RESPONDER = issue("responder", CA, is_responder=True)


class OcspTestCase(unittest.TestCase):
    """What the OCSP responder has to say for a signer to count as valid"""

    def setUp(self) -> None:
        self.request = pki.ocsp_request(SIGNER.cert, CA.cert)

    def check(self, response: bytes) -> None:
        pki.check_ocsp_response(response, self.request, SIGNER.cert, CA.cert)

    def test_good(self) -> None:
        self.check(ocsp_response(self.request, SIGNER, RESPONDER))
        # The CA may also answer itself
        self.check(ocsp_response(self.request, SIGNER, CA))

    def test_nonce_fits_the_responders_of_the_ti(self) -> None:
        nonce = self.request.extensions.get_extension_for_class(x509.OCSPNonce).value
        assert 16 <= len(nonce.nonce) <= 30

    @parameterized.expand(
        [
            ("revoked", {"status": REVOKED}, "REVOKED"),
            ("unknown", {"status": UNKNOWN}, "UNKNOWN"),
            ("old", {"produced_at": NOW - 2 * pki.OCSP_MAX_AGE}, "not current"),
            ("future", {"produced_at": NOW + DAY}, "not current"),
            ("no_cert_hash", {"cert_hash": False}, "Not an OCSP response of the TI"),
            ("other_nonce", {"nonce": bytes(32)}, "another request"),
            ("other_certificate", {"signer": RESPONDER}, "another certificate"),
            (
                "not_a_responder",
                {"responder": issue("plain", CA)},
                "not signed for the CA",
            ),
            (
                "expired_responder",
                {"responder": issue("old", CA, is_responder=True, expires=NOW - DAY)},
                "not signed for the CA",
            ),
            (
                "responder_of_another_ca",
                {"responder": issue("other", issue("CA1"), is_responder=True)},
                "not signed for the CA",
            ),
        ]
    )
    def test_refused(self, _: str, change: dict, reason: str) -> None:
        arguments = {"signer": SIGNER, "responder": RESPONDER, **change}
        with pytest.raises(pki.OcspError, match=reason):
            self.check(ocsp_response(self.request, **arguments))

    def test_tampered(self) -> None:
        response = ocsp_response(self.request, SIGNER, RESPONDER, status=UNKNOWN)
        with pytest.raises(pki.OcspError, match="not signed for the CA"):
            self.check(response.replace(UNKNOWN + der_time(NOW), GOOD + der_time(NOW)))

    def test_answer_about_another_certificate(self) -> None:
        other = pki.ocsp_request(RESPONDER.cert, CA.cert)
        nonce = self.request.extensions.get_extension_for_class(x509.OCSPNonce).value
        with pytest.raises(pki.OcspError, match="about another certificate"):
            self.check(ocsp_response(other, SIGNER, RESPONDER, nonce=nonce.nonce))

    @parameterized.expand(
        [("error", bytes.fromhex("30030a0106")), ("garbage", b"<html>"), ("empty", b"")]
    )
    def test_no_answer(self, _: str, response: bytes) -> None:
        with pytest.raises(pki.OcspError):
            self.check(response)


class TrustedRootsTestCase(unittest.TestCase):
    """Which roots of gematik's roots.json count as trusted"""

    def setUp(self) -> None:
        self.root2 = issue("ROOT2", is_ca=True)
        self.root3 = issue("ROOT3", is_ca=True)

    def cross(self, issuer: Identity, root: Identity, **kwargs) -> str:
        name = pki.common_name(root.cert.subject)
        return issue(name, issuer, root.key, is_ca=True, **kwargs).base64()

    def test_vouched_roots_are_imported(self) -> None:
        entries = [
            # In an order in which one pass over the entries is not enough
            {"cert": self.root3.base64(), "next": "", "prev": ""},
            {
                "cert": self.root2.base64(),
                "next": self.cross(self.root2, self.root3),
                "prev": self.cross(self.root2, ROOT),
            },
            {"cert": ROOT.base64(), "next": self.cross(ROOT, self.root2), "prev": ""},
        ]
        assert pki.import_roots([ROOT.cert], entries) == [
            ROOT.cert,
            self.root2.cert,
            self.root3.cert,
        ]

    def test_other_roots_are_not(self) -> None:
        impostor = issue("ROOT1", is_ca=True)
        entries = [
            {"cert": ROOT.base64()},
            # Vouched for by nobody, by a root of the same name, no longer, unreadably
            {"cert": self.root2.base64(), "next": "", "prev": ""},
            {"cert": self.root2.base64(), "prev": self.cross(impostor, self.root2)},
            {
                "cert": self.root3.base64(),
                "prev": self.cross(ROOT, self.root3, expires=NOW - DAY),
            },
            {"cert": "AAAA", "next": "AAAA"},
        ]
        assert pki.import_roots([ROOT.cert], entries) == [ROOT.cert]

    def test_unknown_algorithms_are_skipped(self) -> None:
        def swap(cert: str, old: str, new: str) -> str:
            data = base64.b64decode(cert)
            assert bytes.fromhex(old) in data
            data = data.replace(bytes.fromhex(old), bytes.fromhex(new))
            return base64.b64encode(data).decode()

        curve, signature = "2b2403030208010107", "2a8648ce3d040302"
        entries = [
            {"cert": swap(self.root3.base64(), curve, "2b240303020801017f")},
            {
                "cert": self.root2.base64(),
                "next": swap(
                    self.cross(ROOT, self.root2), signature, "2a8648ce3d04037f"
                ),
                "prev": self.cross(ROOT, self.root2),
            },
        ]
        assert pki.import_roots([ROOT.cert], entries) == [ROOT.cert, self.root2.cert]


class SignerOfTheFederationListTest(FederatingModuleApiTestCase):
    """Fetching a federation list signed within the test PKI"""

    def prepare(
        self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer
    ) -> None:
        super().prepare(reactor, clock, homeserver)
        self.ocsp_status = GOOD
        token = jws.JWS(json.dumps({"version": 1, "domainList": []}))
        token.allowed_algs = ["BP256R1"]
        token.add_signature(
            jwk.JWK.from_pyca(SIGNER.key),
            protected=json.dumps({"alg": "BP256R1", "x5c": [SIGNER.base64()]}),
        )

        async def answer(request: bytes) -> bytes:
            return ocsp_response(
                ocsp.load_der_ocsp_request(request),
                SIGNER,
                RESPONDER,
                status=self.ocsp_status,
            )

        self.roots_fetch = AsyncMock(return_value=[])
        for name, replacement in {
            "_raw_federation_list_fetch": AsyncMock(return_value=token.serialize(True)),
            "_raw_gematik_root_ca_fetch": self.roots_fetch,
            "_raw_gematik_intermediate_cert_fetch": AsyncMock(
                return_value=CA.cert.public_bytes(Encoding.DER)
            ),
            "_raw_ocsp_fetch": answer,
            "_check_ocsp": types.MethodType(_real_check_ocsp, self.inv_checker),
            "trusted_roots": [ROOT.cert],
            "roots_checked_ts": None,
        }.items():
            patcher = patch.object(self.inv_checker, name, replacement)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.inv_checker._federation_list = None

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25635
    ##= type=test
    ##% Die Gültigkeit des Signaturzertifikates MUSS mit Hilfe des [OCSP-Responder]
    ##% validiert werden.
    async def test_ocsp_decides(self) -> None:
        assert (await self.inv_checker._fetch_federation_list()).domainList == []

        self.inv_checker._federation_list = None
        self.ocsp_status = REVOKED
        with pytest.raises(pki.OcspError, match="REVOKED"):
            await self.inv_checker._fetch_federation_list()

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25634
    ##= type=test
    ##% Der Messenger-Proxy MUSS wöchentlich prüfen, ob neue X.509-Root-CA-Versionen
    ##% existieren und Cross-Zertifikate verfügbar sind. Ist dies der Fall, MUSS der
    ##% Messenger-Proxy diese neuen Root-Versionen in seinen Truststore importieren.
    async def test_roots_are_checked_weekly(self) -> None:
        async def fetch() -> None:
            self.inv_checker._federation_list = None
            await self.inv_checker._fetch_federation_list()

        await fetch()
        await fetch()
        self.roots_fetch.assert_called_once()

        # The list is signed below a root only the new roots.json knows
        old = issue("ROOT0", is_ca=True)
        cross = issue("ROOT1", old, ROOT.key, is_ca=True)
        self.inv_checker.trusted_roots = [old.cert]
        self.roots_fetch.return_value = [
            {"cert": ROOT.base64(), "next": "", "prev": ""},
            {"cert": old.base64(), "next": cross.base64(), "prev": ""},
        ]
        with pytest.raises(X509StoreContextError):
            await fetch()

        self.reactor.advance(ROOTS_CHECK_INTERVAL_MS / 1000)
        await fetch()
        assert self.inv_checker.trusted_roots == [old.cert, ROOT.cert]

    async def test_roots_unavailable(self) -> None:
        """The roots known so far are enough, and the next fetch asks again"""
        # Not there, and not what it should be
        for side_effect, entries in ((ConnectionError, []), (None, [None])):
            self.roots_fetch.reset_mock()
            self.roots_fetch.configure_mock(
                side_effect=side_effect, return_value=entries
            )
            self.inv_checker._federation_list = None
            await self.inv_checker._fetch_federation_list()
            self.inv_checker._federation_list = None
            await self.inv_checker._fetch_federation_list()
            assert self.roots_fetch.call_count == 2
