# TOOL-aMendedHold-20 — the dead-path suite's fixture carries every python module of gov's lib dir, so the ledger factory imports

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 19

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `dead-path carriers self-test` fails every arm that writes a waiver registry, because its
fixture copies four modules of gov's lib dir and the ledger factory imports seven. The fixture
copies every python module of that directory, as the gate finds it in gov, so the factory imports
and each waiver arm reads the verdict it was written to read.

## 2. Scope (IN)

- **S1** — `mkrepo` in `tools/check-dead-paths.test.sh` copies every `*.py` file of gov's lib dir
  into the fixture's lib dir, in place of the four files it names today. Observed by AC1 and AC2.
- **S2** — Nothing else of the suite moves: no arm, no owed exit, no needle, and
  `FLOOR_ASSERTIONS` stays 24. Observed by AC3.
- **S3** — The leg, run alone, exits 0 with no fewer assertions than its floor. Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/check-dead-paths.sh`. Its refusal on a factory that does not import is correct,
  and section 4 says why.
- No edit under `tools/lib/`. The factory's imports are landed units' work.
- No import-closure walk in the suite. Section 4 states why the whole directory is the fixture.
- No speed-up of the leg and no change to its row in `tools/gate-legs.json`.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's `slow suites: all`. It exits 1, and each
failing line reads `wanted rc=<0 or 1> got 2: Traceback (most recent call last):`. The record is
`memory/builds/aMendedHold/build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md`.

Where a waiver registry exists, the gate reads it through the ledger factory: one python run that
puts the gate's own lib dir first on `sys.path` and imports `legacy_ledger`
(`tools/check-dead-paths.sh@c532a99a2bc5:420`). A run that fails prints `REFUSING` and exits 2
(`tools/check-dead-paths.sh@c532a99a2bc5:426`). With no registry the gate starts no python, which
is why the arms before the waiver section pass.

The fixture's lib dir holds `legacy_ledger.py`, `coverage_join.py`, `compare_base.py` and
`resolve_kit_dir.py` (`tools/check-dead-paths.test.sh@d903c943b660:138`). The factory imports three
modules beyond those.

| Importer | Imports | Read at |
|---|---|---|
| `compare_base.py` | `resolve_remote` | `tools/lib/compare_base.py@59e9c1c8b653:12` |
| `legacy_ledger.py` | `resolve_prefix_token` | `tools/lib/legacy_ledger.py@07dd80f81c3b:61` |
| `legacy_ledger.py` | `resolve_bash` | `tools/lib/legacy_ledger.py@07dd80f81c3b:62` |

A probe on 2026-12-03 imported `legacy_ledger` with `python -I` from a scratch directory holding
the four files. It ends `ModuleNotFoundError: No module named 'resolve_remote'`. With
`resolve_remote.py` added it names `resolve_prefix_token`, then `resolve_bash`, and with all seven
it imports.

The copy line arrived with commit 3a7a51471, TOOL-dWitnessedBar-16. The same probe over the four
files as that commit holds them ends on `resolve_remote` too, so the four-file copy has not
satisfied the import since it landed. The two later imports arrived with commits 9a29f1e96,
TOOL-dWitnessedBar-17, and 55e427e66, TOOL-dWitnessedBar-51.

### Product or suite

The defect is in the suite. In gov the gate sits beside the whole lib dir, where every import of
the factory resolves, and `tools/govkit/registry.toml` exempts the gate from shipping, so no
adopter holds it beside a partial lib dir. The fixture is the only place the gate meets four
modules of seven. The gate's exit 2 on a factory that cannot read the registry is deny by default
and stays.

### The fix

The two-line `cp` of four named files becomes one copy of the directory's python modules:

```bash
cp "$LIB_SRC"/*.py "$d/${PFX}lib/"
```

The comment above it is reworded to say the fixture carries gov's lib dir's python modules as the
gate finds them, since it names "the three modules it imports" today.

A named list of seven would go stale at the factory's next import, as the list of four did twice.
The directory is what the gate reads in gov, so the fixture is gov's layout and holds no list.

The fix was probed on 2026-12-03 in a scratch repository built as `mkrepo` builds it, once with the
four files and once with every `*.py` file of `tools/lib/`, and the gate run by `--check`.

| Fixture lib dir | Waiver registry | Exit | Line read |
|---|---|---|---|
| four files | none | 0 | `0 declared waiver(s), no undeclared carrier` |
| four files | one row, count 1 | 2 | `ModuleNotFoundError`, then `REFUSING` |
| every `*.py` | none | 0 | `3 derived needle(s), 0 declared waiver(s)` |
| every `*.py` | one row, count 1 | 0 | `1 declared waiver(s), no undeclared carrier` |
| every `*.py` | one row, count 0 | 1 | `MALFORMED waiver row(s)` |

All five readings are PINNED, measured 2026-12-03 on node `a`. The needle count stays 3 with the
whole directory tracked in the fixture, so no lib module spells a name the fixture retires. The
waiver arms the probe did not stage are UNVERIFIED until the main loop runs the leg alone.

No help page moves. No page under `help/` names this suite's fixture.

### Alternatives rejected

- Naming the three missing modules in the copy line. It repairs this instance and keeps the list
  that went stale.
- Walking the factory's imports with `tools/memory-tree/import_walk.py` to derive the copy. It adds
  a mechanism where a glob over one directory holds.
- Making the gate fall back when the factory does not import. That is the grader edited so its own
  red goes away, and it would read a registry it could not parse as no waivers.

### Files touched (estimate)

- `tools/check-dead-paths.test.sh`

## 5. Acceptance criteria

- **AC1** — When `grep -c 'cp "$LIB_SRC"/\*\.py' tools/check-dead-paths.test.sh` runs, it prints
  `1`, and `grep -c 'compare_base.py' tools/check-dead-paths.test.sh` prints `0`.
  Red when: `mkrepo` still names the lib modules it copies one by one.
- **AC2** — When a scratch repository is built as `mkrepo` builds it with the new copy line, holds
  the carrier line and one waiver row of count 1, and `bash tools/check-dead-paths.sh --check` runs
  in it, the gate exits 0 and prints `1 declared waiver(s), no undeclared carrier`.
  Red when: the fixture's lib dir lacks a module the factory imports, where the gate exits 2 on
  `ModuleNotFoundError`, the base reading.
  - `fixture:` a scratch repository under `%TEMP%`, built by the pass; the tree holds none.
  - `cost:` under a minute.
- **AC3** — When `git diff --numstat 41554698f -- tools/check-dead-paths.test.sh` runs, it prints
  at most `3` added and `4` removed lines, and `grep -c '^FLOOR_ASSERTIONS=24$'
  tools/check-dead-paths.test.sh` prints `1`.
  Red when: the diff moves an arm, an owed exit, a needle or the floor.
  - `figure:` PINNED. The copy is `tools/check-dead-paths.test.sh@d903c943b660:138` and its comment
    the two lines above it, read 2026-12-03.
- **AC4** — When the leg `dead-path carriers self-test` runs alone at the fix commit, it exits 0
  and its last line reads `PASS (<n> assertions)` with `<n>` at 24 or above.
  Red when: any line reads `FAIL:`, or the count is under the floor.
  - `permission:` the main loop runs the leg, under the owner's typed opt-in for this slow suite; a
    role agent runs no suite.
  - `figure:` DERIVED. The count is read from the run's own log, and 24 is `FLOOR_ASSERTIONS`.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with no fewer
passed arms than the base run counted. Both readings land under `build/`. The unit adds and moves
no arm: the waiver arms are red at the base and are the regression arm.

`dead-path carriers self-test`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `mkrepo` of `tools/check-dead-paths.test.sh` itself, which already copies the gate and
its lib modules into the fixture; the unit changes which files that copy names and builds nothing.
`tools/codebase-map/reuse_lookup.py "a self-test fixture copies the ledger factory and the modules
it imports"` ranked the `fixture` helpers of three other suites, none of which lays a lib dir.
Recall returned the TOOL-dWitnessedBar-13 red fix, where the factory and `coverage_join.py` were
missing from a list of delegates, and no earlier sighting of this leg's traceback.

Recall terms used: legacy_ledger dead-path waivers DELEGATES import_walk receipt CODEX_MAX charter
cap check-8 exit table RUNLOG_CLEAN refuse_wrong_shell policy-unrecorded bypass
