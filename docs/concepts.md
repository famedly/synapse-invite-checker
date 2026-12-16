# Concepts

## What it is for

gematik's TI-Messenger specifications ask more of a homeserver than Matrix
does. Part of it is settled in front of Synapse by the Messenger-Proxies
([tim-proxy](https://github.com/famedly/tim-proxy)): whether a server or a
client gets through at all. This module settles what only Synapse can know:
who invites whom, what is in a room, what a user has allowed.

| Question                                                     | Answered by          |
| ------------------------------------------------------------ | -------------------- |
| May this homeserver or client talk to us?                    | tim-proxy            |
| May this user invite that one, join this room, send this?    | this module          |
| How long do tokens live, what is the default room version, … | Synapse's own config |

[Requirements](../scripts/requirements/README.md) has the split requirement
by requirement.

## Terms

| Term               | Means                                                                                                           |
| ------------------ | --------------------------------------------------------------------------------------------------------------- |
| Federation list    | gematik's signed list of all TI-Messenger domains, with `isInsurance` for ePA domains.                          |
| Insured person     | A user whose domain has `isInsurance` in the list. Nothing else makes a user one.                               |
| Pro, ePA           | The two products: Pro for professionals, ePA for insured persons. `tim-type` sets which one this server is.     |
| Permissions        | Whom a user lets invite them: allow or block everyone, with exceptions. Kept in the user's Matrix account data. |
| Trust anchor       | The TI root certificate the module starts from (`gematik_trust_anchor_path`).                                   |
| Signer certificate | The certificate in the list's `x5c` header. A sub-CA of the TI issued it, a TI root issued the sub-CA.          |

## What is checked when

Synapse asks the module through its callbacks. It only judges what this
server's own users do, and invites in both directions; other servers' events
pass.

### An invite

`/invite`, `/createRoom` and invites over federation pass the same steps. The
first that fails refuses the invite with `403 M_FORBIDDEN`:

1. The room is not a direct chat of the inviter with somebody else
   (`block_invites_into_dms`).
2. Both domains are in the federation list. If one is missing, the list is
   fetched anew before the invite is refused (A_25537-01, A_25534-01).
3. Not both are insured persons (A_25704, A_25705).
4. Neither is an insured person, with `disable_epa_communication`.
5. The room is not public, if one of the two is on another server.
6. The invited user, if local, exists and their permissions allow the inviter
   (A_26021-01).

### A join

| Case                                                      | Answer                             |
| --------------------------------------------------------- | ---------------------------------- |
| no invite, a known room that is not public elsewhere      | passes; Synapse's own rules decide |
| no invite, room unknown here                              | `403`                              |
| public room of another server, with or without an invite  | `403`                              |
| invited by an insured person, `disable_epa_communication` | `403`                              |
| any other invite                                          | passes                             |

### A new room

| Rule                                                        | Otherwise                  | Requirement |
| ----------------------------------------------------------- | -------------------------- | ----------- |
| at most one invite in `/createRoom`                         | `400 M_FORBIDDEN`          | A_25368-01  |
| its version is in `allowed_room_versions`; an upgrade's too | `400 M_FORBIDDEN`          | A_26202     |
| not of the type `de.gematik.tim.roomtype.default.v2`        | `400 M_FORBIDDEN`          | A_28596     |
| history visibility is `invited` if the request names none   | set by the module          | A_25481     |
| Pro: a public room does not federate                        | set by the module          | A_26515-01  |
| ePA: no public rooms                                        | `400 M_INVALID_ROOM_STATE` | A_25996-01  |
| not `world_readable` if it can federate, and in ePA never   | `400 M_INVALID_ROOM_STATE` |             |

Server admins are exempt from the first two, and their `/createRoom` from the
steps of an invite.

### An event in a room

| Rule                                                                            | Otherwise                  | Requirement |
| ------------------------------------------------------------------------------- | -------------------------- | ----------- |
| a reaction is exactly one emoji; a joined one (👩‍⚕️) counts as one                | `400 M_BAD_JSON`           | A_26228-01  |
| one's own message is redacted within 24 hours (not for admins)                  | `403 M_FORBIDDEN`          | A_28358     |
| Pro: a room does not become public after its creation                           | `400 M_INVALID_ROOM_STATE` | A_28271     |
| ePA: the join rule is not `public`, `knock`, `restricted` or `knock_restricted` | `400 M_INVALID_ROOM_STATE` | A_25996-01  |
| history visibility as for a new room                                            | `400 M_INVALID_ROOM_STATE` |             |

## Permissions

A user's permissions are in their account data, as
`de.gematik.tim.account.permissionconfig.pro.v1` or `….epa.v1`. The client
edits them there; the module reads them for every invite. A user without any
gets the server's [default](configuration.md#default-permissions) at login or
with the first invite, and so does one whose entry is broken.

`defaultSetting` is `allow all` or `block all`. A match in `userExceptions`,
`serverExceptions` or `groupExceptions` turns it around for that inviter.

## The federation list

The module keeps its own copy, for at most an hour, per Synapse process. It
fetches the list from `federation_list_url`, which is
[gematik-manager](https://github.com/famedly/gematik-manager) or a VZD-FHIR
proxy, and uses it only if all of this holds:

1. The signer certificate is valid, and so is its chain through the sub-CA to
   a trusted root (A_25632). The sub-CA comes from `gematik_ca_baseurl`.
2. The list is signed with that certificate, with `BP256R1` (A_26421).
3. The responder at `gematik_ocsp_url` calls the certificate good (A_25635).

**Roots.** The module starts with the trust anchor. Once a week it reads
gematik's `roots.json` and adds every root that a trusted one vouches for
with a cross-certificate (A_25634).

All of it goes through Synapse's `http_proxy`/`https_proxy`, if set. Only a
list that needs a client certificate is fetched directly: a proxy that
terminates TLS could not present it.

## Cleanup

Every `room_scan_run_interval` the module looks through all rooms except the
server notices. Only the Synapse process that runs background tasks does.

| Scan                     | For      | Finds                                                                                                         | Then                                                                   |
| ------------------------ | -------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `insured_only_room_scan` | ePA      | only insured persons left, `grace_period` after the last other user left or the room was created (A_26348-01) | this server's users leave, the room is blocked, its content stays      |
| `state_only_room_purge`  | Pro, ePA | nobody wrote anything, only the creator joined, the newest invite is older than `grace_period` (A_28564)      | this server's users leave, the room is deleted from this server's copy |

In the first scan an open invite to somebody who is not insured counts as a
participant, so the room stays. `invites_grace_period` puts an end to that.

Neither scan deletes what somebody wrote: a room with any message is never
purged (A_28338).
