# Configuration

The module is installed into Synapse's Python environment
(`pip install synapse-invite-checker`) and configured in `homeserver.yaml`:

```yaml
modules:
  - module: synapse_invite_checker.InviteChecker
    config:
      tim-type: pro
      federation_list_url: https://gematik-manager.example.com/v1/federation-list
      federation_list_token_path: /var/run/secrets/gematik-manager/token
      federation_list_require_mtls: false
      gematik_ca_baseurl: https://download.tsl.ti-dienste.de
      gematik_trust_anchor_path: /etc/ti/trust-anchor.pem
      gematik_ocsp_url: http://download.crl.ti-dienste.de/ocsp/ec
```

Synapse does not start if a required setting is missing, a value is wrong, or
`tim_version` or `inactive_room_scan` of TI-M 1.1 is still set.

## Product

| Setting    | Default | What                                                     |
| ---------- | ------- | -------------------------------------------------------- |
| `tim-type` | `pro`   | `pro` or `epa`. Set it: a later release will require it. |

## Federation list

| Setting                        | Default  | What                                                                                                                            |
| ------------------------------ | -------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `federation_list_url`          | required | Where the list comes from.                                                                                                      |
| `federation_list_token_path`   |          | A file whose content is sent as bearer token with every fetch, and read anew each time. For gematik-manager.                    |
| `federation_list_client_cert`  |          | A PEM file with client certificate and key, for mTLS. Required for an `https` URL unless `federation_list_require_mtls` is off. |
| `federation_list_require_mtls` | `true`   | Off for a source that does not ask for a client certificate, such as gematik-manager.                                           |
| `gematik_ca_baseurl`           | required | The TI's download service, without `/ECC`.                                                                                      |
| `gematik_trust_anchor_path`    | required | The TI root certificate to start from, PEM or DER. Newer roots are trusted once this one vouches for them.                      |
| `gematik_ocsp_url`             | required | The TI's OCSP responder.                                                                                                        |

The TI has one set per environment:

| Environment | `gematik_ca_baseurl`                     | `gematik_ocsp_url`                                  |
| ----------- | ---------------------------------------- | --------------------------------------------------- |
| PU          | `https://download.tsl.ti-dienste.de`     | `http://download.crl.ti-dienste.de/ocsp/ec`         |
| RU, TU      | `https://download-ref.tsl.ti-dienste.de` | `http://download-testref.crl.ti-dienste.de/ocsp/ec` |

The trust anchor is in `/ECC/ROOT-CA/` of the same download service, for
example GEM.RCA8. Compare its fingerprint with one from another source: every
later check rests on it.

## Rules

| Setting                           | Default       | What                                                                                                       |
| --------------------------------- | ------------- | ---------------------------------------------------------------------------------------------------------- |
| `default_permissions`             | `allow all`   | [below](#default-permissions)                                                                              |
| `allowed_room_versions`           | `["9", "10"]` | Synapse's `default_room_version` must be one of them, or rooms without a version are refused.              |
| `redaction_max_age`               | `24h`         | How old one's own message may be to be redacted. Server admins are exempt.                                 |
| `limit_reactions`                 | `true`        | A reaction is exactly one emoji.                                                                           |
| `block_invites_into_dms`          | `true`        | No third person in a direct chat.                                                                          |
| `override_public_room_federation` | `true`        | Pro: public rooms are created with `m.federate: false`.                                                    |
| `prohibit_world_readable_rooms`   | `false`       | No `world_readable` rooms at all, not only those that federate.                                            |
| `disable_epa_communication`       | `false`       | No invites from or to insured persons. A decision of the organisation; the module logs a warning at start. |

## Cleanup

| Setting                                       | Default       | What                                                                                                     |
| --------------------------------------------- | ------------- | -------------------------------------------------------------------------------------------------------- |
| `room_scan_run_interval`                      | `1h`          | How often the rooms are looked through, at least `1m`. `0` turns every scan off.                         |
| `insured_only_room_scan.enabled`              | `true` in ePA | Has no effect in Pro.                                                                                    |
| `insured_only_room_scan.grace_period`         | `1w`          | How long insured persons may stay in a room alone.                                                       |
| `insured_only_room_scan.invites_grace_period` | `0`           | After this, an open invite to somebody who is not insured no longer keeps the room. `0`: it always does. |
| `state_only_room_purge.enabled`               | `true`        | Deletes rooms nobody wrote in and nobody joined.                                                         |
| `state_only_room_purge.grace_period`          | `14d`         | Age of the newest invite at which a room nobody wrote in is deleted.                                     |

Durations are a number with `s`, `m`, `h`, `d`, `w` or `y`, or milliseconds
without a unit.

## Information for clients

`title`, `description` and `contact` are what `/tim-information` answers (Pro).
Set `contact`: the default is Famedly's address.

## Default permissions

What a user gets who has not set any permissions. Exceptions turn
`defaultSetting` around:

```yaml
default_permissions:
  defaultSetting: "block all" # or "allow all"
  serverExceptions:
    "@LOCAL_SERVER@": # this server, without naming it
    "hospital.example":
  userExceptions:
    "@doctor:practice.example":
  groupExceptions:
    - groupName: isInsuredPerson # the only group there is
```

This one blocks everybody but the users of two servers, one more user, and
all insured persons. To let everybody in except insured persons:

```yaml
default_permissions:
  defaultSetting: "allow all"
  groupExceptions:
    - groupName: isInsuredPerson
```

Server and user names end with a colon and need the quotes. A changed default
reaches only users who have no permissions yet.
