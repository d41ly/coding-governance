# TOOL-dPlumbTally-2 — the red attribution's changed paths name both sides of a rename

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base 1142b3cb · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dPlumbTally-2-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dPlumbTally-2-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dPlumbTally-2-widen-2.md](../build/2026-12-24-build-TOOL-dPlumbTally-2-widen-2.md) | widen | — |
| [2026-12-24-prompt-TOOL-dPlumbTally-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dPlumbTally-1-brief.md) | research | TOOL-dPlumbTally-1 |

<!-- /gen:spec-records -->

## 1. Goal

A branch that moves a file out of a checker's directory has edited that checker's grader, so the
leg's red reads OWN. Today the attribution's changed-path read shows a moved file under its new path
alone, so such a red can read INHERITED, which a landing may pass.

## 2. Scope (IN)

- **S1** — The changed-path read in `run_attribution` of `tools/run-gates/run-gates.sh` passes
  `--no-renames`, and a comment beside it says why. Observed by AC1, AC2 and AC3.
- **S2** — `build_attr_fixture` in `tools/run-gates/run-gates.test.sh` gains one leg whose helper the
  working tree moves out of its directory, and section 7 gains the two assertions §4 "The arm"
  states. `FLOOR_ASSERTIONS` rises by two with its comment line. The floor is observed by AC5. The
  arm itself is NOT OBSERVED by a criterion: it is a suite arm, which the main loop observes red and
  then green at the close.
- **S3** — The section "Whose red is it" of `tools/run-gates/README.md` and rule 3 of
  `help/bar-attribution.md` say that a file moved out of the comparator counts, under the path it had
  at `R`. Observed by AC4.
- **S4** — `memory/gotchas/porcelain-diff-names-a-rename-by-its-destination.md` records this instance
  under "Where it bit" and names its arm where the note lists the arms. Observed by AC4.
- **S5** — The `shell-role` row of `tools/run-gates/run-gates.test.sh` is set to its measured count
  through `ratchet.py widen`, in the unit's commit. The growth is S2's and is named here, so it owes
  the widen record and no deviation record. Observed by AC6.

## 3. Non-goals (OUT)

- No `-z` and no `core.quotePath` setting on the read. `derive_comparator` compares git's own
  spelling on both sides, and this unit leaves that as it is.
- No edit to `derive_comparator` or to `tools/run-gates/verdict_flow.py`, whose own read already
  passes the flag.
- No other rename-aware read in the tree changes.
- No change to the classifier's rules, their order, the printed lines or the record's columns.
- No kit version constant moves: the lander mints each kit's bump (`tools/push-main.sh@69a6185a:31`).

### Edges

none

## 4. Design

### What the code does today

`run_attribution` fills `ATTR_CHG` with a porcelain `git diff --name-only` against `R`
(`tools/run-gates/run-gates.sh@081e984f:5781`). Git detects renames there by default, and
`--name-only` prints a detected rename as its new path alone. Two readers match lines of that list:

| Reader | What it matches | What a move hides |
|---|---|---|
| the forced-OWN rule, KF3 (`tools/run-gates/run-gates.sh@081e984f:5791`) | the runner's own files and the pre-push hook, each whole | the hook or `lib-verdict.sh` moved away |
| `tools/run-gates/lib-attribute.sh#derive_comparator` | a path under a grader's directory, or a root file a grader names | a helper moved out of that directory, or a root file moved into a folder |

Three other reads feed the same kind of match, and all pass the flag: the runner's two whole-tree
diffs (`tools/run-gates/run-gates.sh@081e984f:3441`, `tools/run-gates/run-gates.sh@081e984f:3580`)
and `GRADER_PROBE` (`tools/run-gates/verdict_flow.py@57c44fcb:311`). `GRADER_PROBE` hands its list to
the same `derive_comparator`, so today the bar and the lap count can disagree on one moved file.

**The failing case**, probed on 2026-12-24 with the fixture §6 describes. The leg is red with the same
output at both ends, and the working tree moves its helper out of its directory:

| Runner | Changed paths | Verdict |
|---|---|---|
| at `1142b3cb` | `other/moved.txt` | `INHERITED · offenders 1` |
| a scratch copy with the flag | `fx17/helper.txt`, `other/moved.txt` | `OWN · the diff against R touches its comparator: fx17/helper.txt` |

The same edit made to the helper in place reads OWN today, so only the move escapes the rule.

### The change

The read becomes:

```bash
git diff --name-only --no-renames "$ATTR_RSHA" -- 2>/dev/null
```

Its failure branch stays: a diff that cannot be read makes every red a DEAD PROBE. The new list is the
old one plus the source of each detected rename, so a verdict can only move toward OWN, the direction
that blocks. A comment above the read says that both names must print, and points at the reason
already written above the runner's first whole-tree diff rather than repeating it. The edit is made
in place, so the runner's `shell-role` count holds.

### The arm

`build_attr_fixture` already commits `R` and then stages its working-tree edits with `git add -A`.
The new leg joins it:

| Where | What is added |
|---|---|
| after `git init` | `git config diff.renames true`, so a host that turned rename detection off cannot make the arm pass on the old read |
| at `R` | `fx17/c.sh`, which prints one constant `FAIL` line and exits 1 whatever its helper holds; `fx17/helper.txt`, with text no other fixture file has |
| in the manifest | a row `cmpmoved` whose argv is `bash fx17/c.sh`, with no `signature` |
| at L | `fx17/helper.txt` moved to `other/moved.txt`, before the existing `git add -A` |

Two assertions follow the existing comparator ones on the first bar's output:

1. The fixture is live: `git diff --name-only HEAD --` in it lists `other/moved.txt` and does not list
   `fx17/helper.txt`. Without this a move git did not detect would pass on the old read.
2. `check_attr_line` on `cmpmoved` wants
   `OWN · the diff against R touches its comparator: fx17/helper.txt`.

The second is red on the base's runner, where the leg reads INHERITED. The legs `same` and `siginh`
of the same bar still read INHERITED, which shows the flag does not make every red OWN. No bar run is
added, since the leg joins the first one.

### Inventory

The unit mints no function, key or file name outside its test fixture.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/bar-attribution.md`
- `memory/gotchas/porcelain-diff-names-a-rename-by-its-destination.md`
- `memory/project/shell-role.txt`, the suite's row, through the widen door
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamped, since its `watch:` line names the runner
- under the build's `build/` folder, the widen record and the unit's acceptance ledger (new)
- `memory/builds/dPlumbTally/spec/2026-12-24-spec-TOOL-dPlumbTally-2.md`

The commit also carries what the index generator renders: the generated regions of the build's
README and of this spec, `memory/LIVE.md`, and the month's ledger.

### Alternatives rejected

- Reading the list the runner already keeps in its work directory, `base.moved`. It is a diff against
  the bar's own base and not against `R`, and a full bar or one with no guarded leg writes none.
- Plumbing `git diff-index`, which has rename detection off. It gives the same list, but the kit's
  other reads spell the flag, and one spelling is what a reviewer can look for.
- Having `derive_comparator` look for renames itself. Its other caller already hands it both names.

## 5. Production-readiness checklist

- security — no new write path or input. The change closes a way for a branch that moved its
  grader's helper to have its red pass as inherited, and opens none.
- perf / scale — the same one diff per attributed bar, without the rename pass.
- error / empty / loading states — a failed diff is still the DEAD PROBE reason it is today, and an
  empty list still means that nothing tracked changed.
- observability — the OWN line names the old path, so the reader sees which move decided it.
- risks — a branch that moves a file out of a checker's directory now blocks on that leg's older red.
  An in-place edit of the same file blocks on it today.
- testing — the probes of §6 and the arm of §7.
- migration — none; no record or stored fact changes form.
- user docs — `help/bar-attribution.md`, rule 3.

## 6. Acceptance criteria

`F` is a fixture repository at a short path under `%TEMP%`, built as section 7 of the canary builds
its own: the runner with its two libraries, its fingerprint helper and its profile file, and a leg
manifest whose one row is §4's `cmpmoved`. `R` is its one commit, and its working tree stages the move.
Its bar is run with `GATE_ATTRIBUTE=HEAD` and with `GATE_TURNSTILE=0`, so that it waits behind no other
bar of the host.

- **AC1** — When `F`'s bar runs, its `GATE attr  cmpmoved` line holds
  `OWN · the diff against R touches its comparator:` and then the helper's old path. With the base's
  runner it holds `INHERITED · offenders 1`, observed first, while
  `git diff --name-only HEAD --` in `F` lists the helper's new path alone.
  Red when: the read drops `--no-renames`.
  cost: about 32 s a run, PINNED 2026-12-24 on node d.
  fixture: `F` is built by the pass; the tree holds none.
- **AC2** — When `git grep -n -e "--name-only" -- tools/run-gates/run-gates.sh` runs, every line that
  runs a diff also holds `--no-renames`. At the base one line does not, the attribution's.
  Red when: the attribution's read is left as it was, or a new one is added without the flag.
- **AC3** — When `F` leaves the leg's helper in place and stages instead a move of one file inside
  `other/`, its `GATE attr  cmpmoved` line holds `INHERITED · offenders 1`.
  Red when: a rename outside the leg's comparator makes its red OWN.
- **AC4** — When `git grep -n -i "moved out" -- tools/run-gates/README.md help/bar-attribution.md`
  runs, each file has a line, in the passage S3 names, saying that a file moved out of the comparator
  counts under its old path. `git grep -n "run_attribution" -- memory/gotchas/` lists the rename note,
  which also names the suite holding the arm.
  Red when: a document still describes the comparator without the move, or the note omits this read.
- **AC5** — When the kit's canary suite is read with `git diff HEAD~1` after the unit's commit, it adds
  one `check_attr_line` call on `cmpmoved` and one counted assertion on the fixture's own diff, and
  `FLOOR_ASSERTIONS` is two above its value at the parent, with a comment line naming this unit.
  Red when: the floor stays below the arm it guards.
  figure: DERIVED from the parent commit, since the unit before this one moves the floor too.
- **AC6** — When `python tools/run-gates/pass_shell.py --base HEAD~1` runs at the repository root after
  the unit's commit, it prints no `FINDING shell` line of the shell-role row on the runner or on the
  canary suite.
  Red when: the suite's row is left at its old count, or the runner gains a code line.

## 7. Gates

`run-gates canary` · `portability (shell lines only shrink)` · `docs` · `recall floor` · `recall floor arms` · `govkit selftest`

New arm: tools/run-gates/run-gates.test.sh · covers AC1 · section 7's `cmpmoved` leg, seen red with the base's `run-gates.sh` in the fixture kit, and its fixture assertion seen red with the move left out · `FLOOR_ASSERTIONS` up by two

The run-gates canary is a held slow suite. It runs only on the owner's typed `slow suites:` line, and is
reported owed. The arm is observed alone, by a probe built from the suite's own setup.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 10. Reuse audit

This unit extends the read of `ATTR_CHG` in `tools/run-gates/run-gates.sh`, spelled as the runner's
own read of `base.moved` spells it, and the fixture `build_attr_fixture` with its `check_attr_line`
helper in `tools/run-gates/run-gates.test.sh`. No existing seam fits as a shared changed-path reader:
`git grep` for `--name-only` over the kit finds each caller running its own diff against its own
base. No reuse scout has run for this unit.

The class is recorded in `memory/gotchas/porcelain-diff-names-a-rename-by-its-destination.md`, which
says why no gate can hold it and that each instance is held by an arm. The recall query returned
TOOL-dDerivedDocket-23, which built the attribution, and TOOL-dMendedMail-16, which gave
`derive_comparator` its second caller. No record returned mentions a rename in this read.

Recall terms used: `attribution comparator rename no-renames KF3 changed paths derive_comparator OWN
INHERITED GATE_ATTRIBUTE`.
