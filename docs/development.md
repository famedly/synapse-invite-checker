# Development

## Repository map

| Path                                       | What                                                                                                  |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------------- |
| `synapse_invite_checker/invite_checker.py` | The module: its settings, the callbacks, the list, the room scans                                     |
| `synapse_invite_checker/permissions.py`    | A user's permissions in their account data                                                            |
| `synapse_invite_checker/pki.py`            | The list's signature: chain, roots, OCSP                                                              |
| `synapse_invite_checker/rest/`             | `/tim-information`                                                                                    |
| `synapse_invite_checker/types.py`          | The federation list and the permissions as types                                                      |
| `tests/`                                   | The tests; `base.py` is the server they share, `server.py`, `rest.py` and `unittest.py` are Synapse's |
| `docs/requirements/`                       | gematik's specifications and what the supported products bind                                         |
| `scripts/requirements/`                    | Which requirement is implemented where ([README](../scripts/requirements/README.md))                  |
| `docs/diagrams/`                           | The overview picture ([README](diagrams/README.md))                                                   |
| `flake.nix`                                | The devshell, hooks and formatting: Famedly's engineering standards                                   |

## Tests

[Hatch](https://hatch.pypa.io) makes the environment, with Famedly's Synapse
from its `master`:

```sh
hatch test -p                                                       # all, in parallel
hatch test -c                                                       # with coverage, as lcov.info
hatch test tests/test_reactions.py                                  # one file
SYNAPSE_POSTGRES=1 SYNAPSE_POSTGRES_USER=postgres hatch test -p     # on PostgreSQL
```

Without `SYNAPSE_POSTGRES` they run on SQLite; CI runs both. Every test starts
a real Synapse homeserver with the module in memory. Only the network is
replaced: the list, and in `test_pki.py` the TI's PKI, which that file builds
itself, with roots, cross-certificates, sub-CA and OCSP responder.

## Checks

```sh
hatch fmt              # black, isort, ruff and mypy; --check changes nothing
nix develop --command prek run --from-ref origin/main --to-ref HEAD
```

The second runs the hooks of the
[engineering standards](https://github.com/famedly/engineering-standards)
on the branch: spelling, licence headers, and the formatting of everything
that is not Python. CI runs both. Run them before a push: no Git hook does.

A change that implements or drops a requirement also needs the
[requirements check](../scripts/requirements/README.md#check).

The standards generate some files, each marked `managed-by:
engineering-standards`. Change `flake.nix` instead and run
`nix run .#filegen-activate`.

## Release

1. Set the version in `pyproject.toml` and in `InviteChecker.__version__`.
2. Describe the release in `CHANGELOG.md`, new required settings first.
3. Publish a GitHub release `v<version>`: the workflow builds the package and
   uploads it to PyPI.
4. Famedly's Synapse image takes the new version as a mod pack in
   [famedly/synapse](https://github.com/famedly/synapse)
   (`.ci/scripts/calculate_builds.py`).
