# Invite Checker Agent Guide

Read [README.md](README.md) first; the facts are in `docs/`. Run the tests and
checks in [docs/development.md](docs/development.md) before a push: no Git
hook does.

## Invariants

- Synapse stays as it is: the module uses its callbacks and never patches it.
  What a callback cannot do belongs into Synapse's configuration or into
  [tim-proxy](https://github.com/famedly/tim-proxy), with a reason in
  `scripts/requirements/scope.toml`.
- A domain is checked with `is_domain_allowed`, which fetches the list anew
  before it refuses. Whether somebody is an insured person comes from
  `is_domain_insurance`, nothing else.
- The list is used only after `_fetch_federation_list` verified signature,
  chain and OCSP status. There is no setting to skip that.
- Every callback is registered through `_wrap_callback`: an error in a check
  refuses, it never lets through.
- `check_event_allowed` runs for every event of the server. Return early, and
  never judge another server's event: that breaks federation.
- A room scan touches only this server's users and this server's copy of a
  room.
- Logs name no user above `debug` (A_25317).
- One product version of each is supported, named in README.md. A new rule says
  for which product it holds and is tested for the other too.

## Requirements

- Code that implements a requirement of gematik's TI-Messenger specifications
  cites it, and so does its test
  ([scripts/requirements/README.md](scripts/requirements/README.md)). One the
  module does not implement is listed in `scripts/requirements/scope.toml`
  with the reason.
- Never edit `docs/requirements/` or `scripts/requirements/generated/` by
  hand. `gate.py` writes the table in README.md.
- gematik's German text is excluded from the spelling check in `typos.toml`:
  a "corrected" citation no longer matches its requirement.

## Conventions

- A new setting goes into `config.py`, `parse_config` with its validation,
  `tests/test_config.py` and [docs/configuration.md](docs/configuration.md).
- A changed rule changes [docs/concepts.md](docs/concepts.md).
- The module runs in whatever Synapse the image has. Use `ModuleApi` where it
  offers something; everything below it (`api._hs`, `api._store`) can change
  with any Synapse release and needs a test.
- Tests come first; a bug fix brings a regression test. Time is the test
  clock's, never a sleep.
- Commits use `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, and are
  signed. Famedly's newer work is on `next`.
- Comments explain the why in one line. Repository files are in English; docs
  are for people: short sentences, tables, one place per fact.
