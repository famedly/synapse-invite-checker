<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-white.svg">
    <img src="docs/images/logo-dark.svg" alt="Famedly" height="36">
  </picture>
</p>

# Synapse Invite Checker

[![PyPI - Version](https://img.shields.io/pypi/v/synapse-invite-checker.svg)](https://pypi.org/project/synapse-invite-checker)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/synapse-invite-checker.svg)](https://pypi.org/project/synapse-invite-checker)

A Synapse module that makes a homeserver follow gematik's rules for the
TI-Messenger: who may invite whom, what a room may look like, and when a room
is cleaned up.

```mermaid
flowchart LR
  client["TI-M client<br/>the Famedly app"]
  other["Other homeserver<br/>invites over federation"]
  subgraph pod["Synapse pod · data cluster"]
    rp["tim-reverse-proxy<br/>checks client and origin"]
    synapse["Synapse<br/>the homeserver"]
    checker["invite checker<br/>decides who may invite whom"]
    fp["tim-forward-proxy<br/>the way out of the pod"]
  end
  subgraph control["Control cluster"]
    gm["gematik-manager<br/>hands out gematik's list"]
  end
  subgraph ti["Telematikinfrastruktur"]
    pki["TI PKI<br/>roots, sub-CAs, OCSP"]
  end
  client -->|gateway| rp
  other -->|federation| rp
  rp -->|HTTP| synapse
  synapse -->|callbacks| checker
  checker -->|proxy| fp
  fp -->|"list · SA token"| gm
  fp -->|"roots · sub-CA · OCSP"| pki
  style checker stroke-width:3px
```

It serves TI-M Pro and TI-M ePA; `tim-type` says which. Whether other
homeservers get through at all is checked in front of Synapse, by
[tim-proxy](https://github.com/famedly/tim-proxy).

## Features

- **Invites** pass only between domains of gematik's federation list, never
  between two insured persons, and only if the invited user's own
  permissions allow them.
- **Rooms** get an allowed version, do not federate when they are public, and
  stay private in TI-M ePA.
- **Events**: a reaction is one emoji, and one's own message can be redacted
  for 24 hours.
- **Cleanup**: rooms nobody used are deleted, and in TI-M ePA insured persons
  leave rooms in which nobody else is left.
- **`/tim-information`** tells TI-M Pro clients about the server and which
  domain belongs to an insurance.

## gematik compliance

<!-- requirements:start -->

| Product            | gematik's sheets                                                                                                                 | Specifications                                                                                                                                                                                                                   | Requirements                                                                                                                                                          |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **TI-M Pro 1.0.2** | [Fachdienst PTV 1.0.2-1](https://gemspec.gematik.de/docs/gemProdT/gemProdT_TI-M_FD_Pro/gemProdT_TI-M_FD_Pro_PTV_1.0.2-1_V1.0.0/) | [gemSpec_TI-M_Basis V1.2.0](https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Basis/gemSpec_TI-M_Basis_V1.2.0/), [gemSpec_TI-M_Pro V1.1.1](https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Pro/gemSpec_TI-M_Pro_V1.1.1/) | [![21 implemented, 81 elsewhere, 1 open](https://img.shields.io/badge/21_implemented-81_elsewhere,_1_open-yellow)](https://famedly.github.io/synapse-invite-checker/) |
| **TI-M ePA 1.1.2** | [Fachdienst PTV 1.1.2-0](https://gemspec.gematik.de/docs/gemProdT/gemProdT_TI-M_FD_ePA/gemProdT_TI-M_FD_ePA_PTV_1.1.2-0_V1.0.0/) | [gemSpec_TI-M_Basis V1.2.0](https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Basis/gemSpec_TI-M_Basis_V1.2.0/), [gemSpec_TI-M_ePA V1.2.0](https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_ePA/gemSpec_TI-M_ePA_V1.2.0/) | [![23 implemented, 82 elsewhere, 1 open](https://img.shields.io/badge/23_implemented-82_elsewhere,_1_open-yellow)](https://famedly.github.io/synapse-invite-checker/) |

<!-- requirements:end -->

A sheet says which requirements of the specifications apply. Implemented means
cited in code and test. Elsewhere means another part of the product has to
meet it: Synapse, its configuration, tim-proxy or the provider. The badges
open the full report; requirements of both
products are in it once. More in [Requirements](scripts/requirements/README.md).

## Quick start

```sh
pip install synapse-invite-checker   # into Synapse's environment
```

[Configuration](docs/configuration.md) has an example for `homeserver.yaml`.
To work on the module:

```sh
hatch test -p
```

## Documentation

| Read                                           | to learn                                                           |
| ---------------------------------------------- | ------------------------------------------------------------------ |
| [Concepts](docs/concepts.md)                   | the terms, what is checked when, how the list is verified          |
| [Configuration](docs/configuration.md)         | every setting, its default, the default permissions                |
| [Operations](docs/operations.md)               | what the module needs, its endpoints, what a failure looks like    |
| [Development](docs/development.md)             | the repository map, checks, tests, releases                        |
| [Requirements](scripts/requirements/README.md) | which requirement of gematik's specifications is implemented where |

## License

[AGPL-3.0-only](LICENSE). Copyright (c) 2026 Famedly GmbH.
