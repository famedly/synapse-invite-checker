# Requirements

Which requirement of gematik's TI-Messenger specifications this module implements,
where, and which test shows it. [Duvet](https://github.com/awslabs/duvet)
0.4.3 traces it.

gematik's product sheets (gemProdT) decide which requirements count. The module is
part of the Fachdienst, so it needs only that sheet of each product:

| Sheet               | TI-M Pro | TI-M ePA |
| ------------------- | -------- | -------- |
| Product, Fachdienst | 1.0.2    | 1.1.2    |

The versions after them (Pro 1.1.0, ePA 1.2.0) are not tracked yet. TI-M 1.1
stays on the releases up to 0.6.1.

| Specification      | File (its first line names the version)                                                  |
| ------------------ | ---------------------------------------------------------------------------------------- |
| gemSpec_TI-M_Basis | [docs/requirements/gemSpec_TI-M_Basis.md](../../docs/requirements/gemSpec_TI-M_Basis.md) |
| gemSpec_TI-M_Pro   | [docs/requirements/gemSpec_TI-M_Pro.md](../../docs/requirements/gemSpec_TI-M_Pro.md)     |
| gemSpec_TI-M_ePA   | [docs/requirements/gemSpec_TI-M_ePA.md](../../docs/requirements/gemSpec_TI-M_ePA.md)     |

A specification has its own number, which is not that of the product type.

## Check

```sh
cargo install duvet --version 0.4.3 --locked   # once; another version writes another snapshot
python3 scripts/requirements/generate.py --check && duvet report --ci && python3 scripts/requirements/convert_test.py && python3 scripts/requirements/gate_test.py && python3 scripts/requirements/gate.py --ci
```

CI runs the same. The report is `.duvet/reports/report.html`. CI keeps it as
the artifact `duvet-report` and publishes the one of `next`
[as a page](https://famedly.github.io/synapse-invite-checker/).

## How a requirement is accounted for

Every requirement (`A_…`) a sheet binds is in exactly one of three states:

| State       | Means                                               | Where              |
| ----------- | --------------------------------------------------- | ------------------ |
| implemented | code cites it, and a test cites it with `type=test` | the Python sources |
| exception   | the module does not implement it, with the reason   | `scope.toml`       |
| todo        | missing, only partly there, or the reading is open  | `scope.toml`       |

Use cases (`AF_…`) describe a flow; nothing has to cite them.

A citation names the section and quotes the requirement's first paragraph
word for word:

```python
##= docs/requirements/gemSpec_TI-M_Basis.md#a-25537-01
##% Kann ein zu prüfender Servername nicht in der Föderationsliste gefunden
##% werden, so MUSS der TI-M Fachdienst zunächst bei seinem
##% Registrierungs-Dienst eine neue Version abrufen.
fed_list = await self._fetch_federation_list.refresh(self)
```

In a test, the line after `##=` is `##= type=test`. The anchor is the
identifier in lower case with `_` as `-`. The marks are doubled because black
rewrites `#=`.

## Files

| File                                     | Is                                                                                                                                                                                                    |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `docs/requirements/*.md`                 | gematik's wording, one section per requirement. Generated, never edited by hand.                                                                                                                      |
| `docs/requirements/product-types/*.toml` | What each sheet binds. Generated.                                                                                                                                                                     |
| `convert.py`                             | Makes such a file from the HTML page of a specification or a sheet.                                                                                                                                   |
| `generate.py`                            | Registers every bound requirement with Duvet (`generated/`), because Duvet only recognises English MUST/SHOULD/MAY, with the exceptions and todos of `scope.toml`.                                    |
| `scope.toml`                             | The exceptions and todos, grouped by reason.                                                                                                                                                          |
| `gate.py`                                | Fails unless every requirement is in one of the three states, and writes the table of products into the top README (`--ci`: fails when it is stale). Removes from the report what Duvet counts twice. |
| `convert_test.py`                        | Checks that `convert.py` reads gematik's pages.                                                                                                                                                       |
| `gate_test.py`                           | Checks that `gate.py` fails where it must.                                                                                                                                                            |
| `.duvet/snapshot.txt`                    | The state of every requirement. `duvet report --ci` fails when it is stale: run `duvet report` and commit it.                                                                                         |

## The same scripts in other repositories

famedly/tim-proxy and famedly/gematik-manager use the scripts of this
directory: their `scripts/requirements/run.sh` fetches them at the commit it
names. So a script works on the repository it is run in, and takes what differs
from that repository's `.duvet/config.toml` (sources, comment style) and
`scope.toml` (`report`, the page of the published report). To change a script,
change it here, then raise the commit in both `run.sh`.

## A new version of a specification

1. Save the specification's page from gemspec.gematik.de as HTML.
2. `python3 scripts/requirements/convert.py <page.html> <its URL> > docs/requirements/<spec>.md`
3. `python3 scripts/requirements/generate.py`, then `duvet report`, then
   `python3 scripts/requirements/gate.py`.
4. The diff of the markdown is the diff of the requirements. A changed
   wording breaks the citations of it: read the change, adjust the code,
   quote the new wording. A new requirement fails the gate until it is
   implemented or listed in `scope.toml`.

## A new or dropped product version

1. Save the sheet's page and run
   `python3 scripts/requirements/convert.py <page.html> <its URL> > docs/requirements/product-types/<sheet>.toml`.
   To drop a version, delete its file.
2. Run the commands of step 3 above. They name every
   requirement that is new, has no text yet or is no longer bound by any sheet.

## Limits

- Only the first paragraph of a requirement is traced. Lists and tables
  that follow it are in the markdown for reading, not for citing.
- Most exceptions were assigned by whom the sentence addresses (client,
  Registrierungs-Dienst, Matrix-Homeserver). A requirement on the TI-M
  Fachdienst as a whole that the module should carry would be in the wrong
  group; correct `scope.toml` when one is found.
