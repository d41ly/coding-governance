# TOOL-dSteadyHold-8 — the manifest-check self-test green: its arms match the card verbs and cells the checker now prints

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling+kickoff · closes TOOL-dCalibratedLens-51

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-8-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-25.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-25.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-26.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-26.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-27.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-27.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-28.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-28.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-29.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-29.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-30.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-30.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-31.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-31.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-deviation-32.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-deviation-32.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-red-fix-3.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-red-fix-3.md) | red-fix | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-widen-3.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-widen-3.md) | widen | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-widen-4.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-widen-4.md) | widen | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-widen-5.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-widen-5.md) | widen | — |
| [2026-12-23-build-TOOL-dSteadyHold-8-widen-6.md](../build/2026-12-23-build-TOOL-dSteadyHold-8-widen-6.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-8-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-8-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-8-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-8-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-8-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-8-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds 60 checks of the manifest-check self-test at dcfa9270. Three
causes are read off the log and the code: stub directories put on `PATH` in a spelling bash splits, a
card cell whose own text the card check grades as a claim, and arms written before the checker's
current lines. This unit fixes the three, then reproduces each check still red and fixes or classes it.

## 2. Scope (IN)

The held-step log is `held_manifest-check_self-test.txt` under the build's scratch `jobs/` folder, read
at writing time. Its counts are PINNED to that log, which ends `---- 60 failed ----`.

- **S1** — Every `PATH` entry `skills/session-kickoff/manifest-check.test.sh` builds from `$TMP` is
  spelled in the POSIX form, `cygpath -u`, while `$TMP` keeps the mixed form every file read needs. The
  suite sets `TMP=$(cygpath -m "$TMP")`, `C:/Users/RUNNER~1/...`, and `PATH="$TMP/clibin:$PATH"`
  then splits that entry at its drive colon, so no stub is found. The checks this reaches are the six
  `cli cell:` checks, the two `K2 AC1` spawn counts, the `K2 S1` git refusal, the two `KQ AC10` spawn
  counts, `AGH2 AC12` and `AGH32 AC14`. The two `K2 S1` id-reader refusals are no `PATH` defect: their
  arms name a shim by `GOV_PYTHON` that runs the real python for every call but the id reader's, since
  `skills/session-kickoff/manifest-check.sh#resolve_python` passes over a launcher that answers less.
  Observed by AC1.
- **S2** — `manifest-check.sh --card --check` grades no token on the `health —` cell's own line. On a
  node with no health log the cell prints `health — none recorded: no runlog/health.log in the git
  common dir`, and the extractor reads `runlog/health.log` as a tree path no tracked file matches. It
  annotates `UNVERIFIED — runlog/health.log` on the checker's own card. The extractor skips each line of
  a cell whose inputs sit outside the tree, the five cells the checker's comment names: `cli —`,
  `worktrees —`, `drift —`, `memory —` and `health —`. The checks this reaches include `K2 AC6`,
  `K2 AC11`, `F9`, `K2 S7` and the `TOOL-dPlacedRequest-2` card-store plants whose `MISSED` line quotes
  that annotation. `K2 AC11` and `F9` also need S4's citation by path, and the plants red for a cause of
  their own need S4's fixture edits. Observed by AC2.
- **S3** — The arms whose expectation predates the checker's current output move to it, each where the
  output is the behaviour its own unit landed: `--card with no verb` wants the usage line the parser
  prints now, which names twelve verbs where the arm names five. The eight `map block:` checks see a
  `card: NOTE - no policy kit resolves beside this kit` line ahead of the map, which the arms drop. They
  and `AC5 replay` also expect the `position —` and `context —` lines a replay prints after the stored
  card. `WOM23 AC6` meets a
  `card-file — took over:` segment in its load line. Observed by AC3.
- **S4** — Each check still red after S1 to S3 is reproduced by a direct run of its fixture and fixed in
  its kit or classed runner environment with its log line: `AC5 replay`, `WOM23 AC9`, the two `injected
  cell:` and four `retrofit cell:` checks, `RB5 M5`, `F1`, `RB3 AC2`, `KQ AC4`, the five `AGH2` checks and
  any card-store plant S2 leaves red. Three of the fixes reach past one check:
  - Every suite body that cited a line of `AGENTS.md` by basename cites `skills/session-kickoff/SKILL.md`
    by its whole path. The tree tracks a second `AGENTS.md` under the govkit fixtures, so the check
    annotates such a citation ambiguous. `F1` and `KQ AC4` red on it, as `K2 AC11` and `F9` do.
  - `tools/memory-tree/gen_build_index.py#cmd_latest_records` reads each kind through `resolve_kind`, so a
    record bound under the retired `journal` token counts as `log`, and the `pointers-render` plant
    expects that kind.
  - The suite clones the repository with no `--local` flag. Node d's `TEMP` is on another volume than the
    repository, where `--local` refuses with `Improper link` instead of copying, and every card arm reds.

  Observed by AC4.

## 3. Non-goals (OUT)

- The card's cells, verbs and layout, beyond S2's extractor rule and S4's latest-records read.
- The checker's manifest semantics, the `watch:` and `last-audit` reads.
- Every check the log prints `ok`.

### Edges

none

## 4. Design

S1 is a spelling defect in the suite. `skills/session-kickoff/manifest-check.test.sh@595344a70f0c`
converts its temp root once, `if command -v cygpath ...; then TMP=$(cygpath -m "$TMP"); fi`, so every
card-store plant reads forward slashes (`TOOL-dPlacedRequest-99` S1). That form carries a drive colon, and
bash splits `PATH` on `:`. So `PATH="$CLI_BIN:$cli_path"` puts `C` and `/Users/RUNNER~1/.../clibin` on
`PATH`, and neither names the stub's directory. Each `PATH` line the suite builds from `$TMP` takes a
POSIX spelling of its directory from one helper beside the `TMP` line.

S2 is a defect in the checker. `extract_card_tokens` in `skills/session-kickoff/manifest-check.sh@1004ec155a54`
already skips an absolute path because `the tree — cell carries one, and a checkout location is not a
claim about the tree`. The `health —` cell names a file in the git common dir, which is no claim about
the tree either, and only a node with no health log prints that text, so a developer's node never shows
it. The checker's comment at `render_keys_cell` names the five cells whose inputs sit outside the commit
and the refs. One list of those cell heads, read by the extractor, skips their lines, so a later cell of
that kind joins the list rather than meeting the same red.

S3's arms read output their own units changed. The usage line's verbs are the parser's
(`RB5 L1 the usage header's --card verbs are the parser's` passes in the same run), so the no-verb arm
reads the same list. The NOTE line and the `card-file —` segment are both printed by the current
checker on a tree with no policy kit, the fixture's state. The `position —` and `context —` lines stand
between the stored card and the `now —` line, so one constant in the suite holds both for each replay arm.

S4's checks carry a red line and nothing that classes it. The card for `retrofit cell:` was never
written (`awk: fatal: cannot open file ... retrocell/.git/orientation/...`), and `WOM23 AC9` failed to
write its stub renderer (`line 1610: ... hookload/memory-tree/gov_map.py: No such file or directory`).
Each is read from a direct run after S1, since a stub the fixture never found can fail a later write.

The card-store plants S2 leaves red have their causes in `skills/session-kickoff/card-store.fixture.sh`,
and it is edited there. Its `rebind-door` git shim carries S1's defect and takes the POSIX `PATH` entry
from the fixture's own `render_path_entry`. The slow replay of `position-skips` lowers `CARD_NEXT_BOUND`
beside `CARD_POSITION_BOUND`, the slow-fill row expects the closing `next —` line after `now —`, and the
mail plants' second build is named `fYard`.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/card-store.fixture.sh`
- `tools/memory-tree/gen_build_index.py`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, which the staged manifest leg demands
- `help/orientation-card.md`
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-8-1-acceptance-ledger.md`, the
  acceptance ledger a closed Tier-2 unit owes
- `memory/map/generated/symbols.json`, regenerated, since the new shell functions move the map's symbols

### Alternatives rejected

- Dropping the `cygpath -m` conversion. It reopens the backslashed-path class `TOOL-dPlacedRequest-99`
  S1 closed for every card-store plant.
- Rewording the `health —` cell so it names no path. It mends one cell and leaves the class open for the
  next cell whose input sits outside the tree.

## 5. Production-readiness checklist

- security — N/A: no write path or surface; S2 narrows what the card check grades to tree claims.
- perf / scale — N/A: one list lookup per card line in the extractor.
- error / empty / loading states — S2 is an empty state: a node with no health log no longer reds its card.
- observability — a check that fails prints a `not graded —` line with the count of skipped cell lines,
  so the narrowing is visible there. A clean check prints nothing, as `K2 AC6` and `F9` require.
- risks — a real claim on a skipped cell's line goes ungraded; those cells are the checker's own text.
- testing — AC1 to AC4 are direct runs of the suite's fixtures and of the checker's verbs.
- migration — N/A: no stored card changes; the next `--card --check` reads the rule.
- user docs — `help/orientation-card.md` names the cells the card check does not grade, beside its
  `health —` cell text.

## 6. Acceptance criteria

- **AC1** — When the `cli cell` fixture's stub `claude` sits in a directory under a mixed-form `$TMP`
  and `manifest-check.sh --card --write` runs with that directory on `PATH` as S1 spells it, the card's
  `cli —` line names the stub's `2.1.178`.
  Red when: the `PATH` entry keeps the drive-colon form.
- **AC2** — When `manifest-check.sh --card --check` runs over a card holding `health — none recorded:
  no runlog/health.log in the git common dir`, it exits 0 and prints no `UNVERIFIED` line.
  Red when: the extractor reads the health cell's line.
- **AC3** — When `manifest-check.sh --card` runs with no verb, its refusal holds the string the no-verb
  arm wants.
  Red when: the arm keeps its five-verb list.
- **AC4** — When each S4 check's fixture runs alone through `manifest-check.sh`, its output holds the
  line the check wants, or the unit's acceptance ledger quotes the runner-only log line that classes it.
  Red when: the S4 defect is left in place.

## 7. Gates

`manifest-check self-test` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `govkit selftest` · `tier2-review self-test`

The close runs the bar once. `gen_build_index.py` in §4's files touched trips the guards of the last two
legs. The manifest-check self-test is a held suite: it runs only on the owner's typed `slow suites:`, and
until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §2 S1 S2 S3 S4 · §3 · §4 · §5 · §7 · the fold of
  `2026-12-23-prompt-TOOL-dSteadyHold-8-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-8-deviation-25` (§4: the card-store fixture's edits, and S2's reach),
  `2026-12-23-build-TOOL-dSteadyHold-8-deviation-26` (S4: the latest-records read resolves the retired
  kind; §3 and §4 follow), `2026-12-23-build-TOOL-dSteadyHold-8-deviation-27` (S1: the id-reader refusals
  take a `GOV_PYTHON` shim), `2026-12-23-build-TOOL-dSteadyHold-8-deviation-28` (S2 and S4: bodies cite
  `SKILL.md` by path), `2026-12-23-build-TOOL-dSteadyHold-8-deviation-29` (§5: the ungraded count prints
  on a failing check alone), `2026-12-23-build-TOOL-dSteadyHold-8-deviation-30` (S3 and §4: the position
  and context lines), `2026-12-23-build-TOOL-dSteadyHold-8-deviation-31` (S4: the clone with no `--local`)
  and `2026-12-23-build-TOOL-dSteadyHold-8-deviation-32` (§4: the acceptance ledger and the map's symbols
  join Files touched). §7 names the two suites whose guards hold `gen_build_index.py`.

## 10. Reuse audit

The seams are the suite's one `TMP` conversion, extended by its POSIX twin for `PATH`, and
`extract_card_tokens`'s existing skip rules, extended by the outside-the-tree cell list. Beyond them, no
existing seam fits: no shared helper spells a directory for `PATH` under Git Bash.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
