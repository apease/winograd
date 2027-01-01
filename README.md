# Winograd schemas in SUMO

The sentences of the Winograd Schema Challenge collection (WSC285, Levesque,
Davis and Morgenstern), formalized in [SUMO](https://github.com/ontologyportal/sumo)
(SUO-KIF) as Sigma-rs test queries (`.kif.tq`), and proved with the three
theorem provers Sigma-rs drives: its embedded Vampire, the E prover, and its
native prover SUPr.  All 285 sentences are formalized (142 schemas: twin
pairs, plus a triple and two pairs of pairs at the end of the collection).
281 are tested: WSC089, WSC090, WSC157 and WSC158 are excluded (the `EXCLUDED`
table of `scripts/winograd_data.py`) because their answers ascribe emotions or
character traits to animals, which is anthropomorphization.

Each test states the sentence's main clause and the pronoun's clause, with a
constant (`It1`, `He1`, `She1`, `They1`, `Them1`) for the pronoun that is
restricted to the two candidates, and asks the query `(equal PRONOUN ANSWER)`.
The commonsense knowledge that resolves the pronoun is in SUMO's
`WinogradBackground.kif` as general rules; terms SUMO lacked are in SUMO's
`WinogradTerms.kif`.

The ontology files and the tests are part of SUMO
([ontologyportal/sumo](https://github.com/ontologyportal/sumo)):
`WinogradTerms.kif` and `WinogradBackground.kif` are constituents of its
`config.xml`, and the tests and their controls are in its
`tests/WinogradSchema` and `tests/WinoGrande`.  This repository keeps the
sources they are generated from and the reports on them.

| file | contents |
|---|---|
| `data/WSCollection.xml` | WSC285 as published (cs.nyu.edu/~davise/papers/WinogradSchemas) |
| `data/wsc285.json` | the same, extracted by `scripts/extract.py` |
| `scripts/winograd_data.py` | the formalizations: **edit this** |
| `scripts/generate.py` | checks every term against SUMO, writes the tests and controls into SUMO's `tests/WinogradSchema` (`tests/WinoGrande` with `--collection wg`), and writes `winograd_problems.md` here |
| `scripts/term.py` | looks up SUMO terms (`-s` for substring search) |
| `scripts/run_tests.sh` | builds the knowledge base and runs every test on every prover |
| `scripts/report.py` | rebuilds the results section of `report.md` from a run |
| SUMO `tests/WinogradSchema/WSCnnn_slug.kif.tq` | one test per sentence (generated) |
| SUMO `tests/WinogradSchema/WSCnnn_slug_control.kif.tq` | the same facts asking for the wrong candidate; must not be proved (generated) |
| `probe/consistency_probe.kif.tq` | full-KB probe for a contradiction between the background and SUMO |
| SUMO `WinogradTerms.kif` | the new terms, each placed under the closest SUMO term |
| SUMO `WinogradBackground.kif` | the commonsense rules WB01-WB395 (WB160 on are for WinoGrande) |
| `winograd_problems.md` | the sentences with their formalizations (generated) |
| `data/winogrande_dev.jsonl` | the WinoGrande 1.1 dev set (allenai/winogrande, CC-BY) |
| `data/winogrande_sample.json` | all 284 complete twin pairs of it, drawn by `scripts/sample_winogrande.py` in blocks of 50 (the last block has 34); WG001-WG568, the whole sample, are formalized and tested except WG389 and WG390, which ascribe love and hatred to a dog and are excluded (`EXCLUDED` in `scripts/winogrande_data.py`) |
| `scripts/winogrande_data.py` | their formalizations (`generate.py --collection wg`) |
| `winogrande/winogrande_problems.md` | the WinoGrande problem list (generated); the tests and controls are in SUMO's `tests/WinoGrande` |
| `report.md` | method, results per prover, and findings |
| `results/*.csv` | the latest runs: test, prover, SZS status, seconds |
| `update.sh` | regenerates the tests, commits this repository, and (unless `--no-push`) creates the GitHub repository and pushes; the regenerated tests are committed in SUMO |

Every test carries the original sentence, the candidates and the correct
answer in its header comment, and names the files it needs with `(file F)`:
`Merge.kif`, `Mid-level-ontology.kif`, the SUMO file defining each term it uses
(and the files of that term's superclasses), `WinogradTerms.kif` and
`WinogradBackground.kif`.

## Running

You need Sigma-rs (`sumo`), a SUMO checkout, and E.  The tests also run in
the tq-batch runs, as the source `winograd`.

```bash
python3 scripts/generate.py --kbdir ~/workspace/sumo
mkdir -p logs/run logs/controls
SUMO=sumo KBDIR=~/workspace/sumo EPROVER=eprover LIMIT=60 JOBS=4 LOGDIR=logs/run \
  scripts/run_tests.sh results/results.csv
SUMO=sumo KBDIR=~/workspace/sumo EPROVER=eprover LIMIT=60 JOBS=4 LOGDIR=logs/controls \
  scripts/run_tests.sh results/controls.csv \
  ~/workspace/sumo/tests/WinogradSchema/WSC*_control.kif.tq
python3 scripts/report.py --logs logs/run --fullkb-logs logs/controls \
  results/results.csv results/controls.csv
```

`TQFILES=1` runs each test against a knowledge base of exactly its own
`(file F)` files, to check that they are enough.
