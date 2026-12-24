# TOOL-dWaggedTail-1 — the readers of the exhaustion row expect the tail the driver writes

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base 1142b3cb · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dWaggedTail-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dWaggedTail-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dWaggedTail-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dWaggedTail-1-agent-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dWaggedTail-1-seen-red.md](../build/2026-12-24-build-TOOL-dWaggedTail-1-seen-red.md) | log | — |
| [2026-12-24-prompt-TOOL-dWaggedTail-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dWaggedTail-1-brief.md) | research | — |
| [2026-12-24-review-TOOL-dWaggedTail-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dWaggedTail-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dSettledFork-1 gave every exhaustion row a tail after its cause. The spend fixture and the
driver suite still match a row that ends at the cause, so both red on a correct driver. The verbs
guide and two help pages still describe that older row. This unit makes each of them expect or state
the row the driver writes.

## 2. Scope (IN)

- **S1** — In `tools/runtime/spend.py#run_fixture`, the AC3 row match owes the pick tail after the
  cause, and the pick must equal the ending the same row opens with. Observed by AC1 and AC2.
- **S2** — In `tools/unattended/unattended.test.sh`, the `driver-exhausted-by` assertion
  "--by spend-cap parks one row naming its cause" owes the same tail by the same rule. The comment
  above the arm states the row's end with its tail. Observed by AC2 and AC3.
- **S3** — The `--exhausted` bullet of `tools/unattended/VERBS.template.md` states both rows with
  their tails: the bare form's and the `--by` form's. `memory/guides/UNATTENDED-VERBS.md` is
  re-rendered by `tools/unattended/adopt-unattended.sh`, never edited by hand. Observed by AC3, AC4
  and AC5.
- **S4** — `help/loop.md`, "End a spent build", and `help/runtime.md`, "The cap's ending", state the
  `--by` row with its tail. Observed by AC3 and AC4.

## 3. Non-goals (OUT)

- The driver's row grammar. `run_exhausted`, `derive_exhausted_tail` and `read_exhausted_row` in
  `tools/unattended/unattended.sh` stay as they are, and so does the line `run_exhausted` prints,
  which ends at the cause and carries no tail.
- `tools/loop/budget.py`, which TOOL-dMendedMail-4 corrected.
- Any other arm of the driver suite. Build dRedeemedHarness edits that file on another branch, so
  the edit here stays on the two lines S2 names.
- A `park-for-owner` case in the fixture or the suite. Neither plants that ending under a spend cap.
- The fixture's failures where the temp directory and the kit sit on two drives. That defect is
  outside this build, and AC1 states the way round it.
- The records of closed builds under `memory/builds/`, and a kit version, which the lander mints.

### Edges

- **consumes-from** external — the row grammar TOOL-dSettledFork-1 landed; without it the tail these
  readers owe does not exist
- **hands-off** external — reconciling the two suite lines with build dRedeemedHarness, at landing

## 4. Design

### The row, as written today

`tools/unattended/unattended.sh#run_exhausted` parks the row at
`tools/unattended/unattended.sh@482c4e98c4fc:10095`. Its reason is, in order: the ending, the spent
count, the open ids, the cause where `--by` named one, and the tail
`tools/unattended/unattended.sh#derive_exhausted_tail` prints. That tail is ` · withheld policy` for
`park-for-owner` and ` · pick <ending>` for every other ending.

A row the driver wrote in the spend fixture on 2026-12-24, its timestamp dropped:

```
decision · item flow.on-exhausted · reason ending close-incomplete · spent 0/6 · open TOOL-tHz-1 · cause spend-cap · pick close-incomplete
```

### The two matches

Both plants leave `flow.on-exhausted` at its default and hold an open unit, so the ending is one that
is picked. Each pattern captures the ending and refers back to it, so no ending is typed.

In `tools/runtime/spend.py`, replacing the pattern at `tools/runtime/spend.py@dd2486f03325:422`:

```python
r" decision · item flow\.on-exhausted · reason ending (\S+) · .* · cause spend-cap · pick \1$"
```

In `tools/unattended/unattended.test.sh`, replacing the `grep -c` pattern at
`tools/unattended/unattended.test.sh@d46172f9acc3:9627`:

```
' decision · item flow.on-exhausted · reason ending \([a-z-]*\) · .* · cause spend-cap · pick \1$'
```

Each stays on one source line, because AC2 extracts it from there. The assertion's name and expected
count do not change, nor does the count of fixture cases, which
`tools/runtime/selftest.py#test_spend` pins. The comment at
`tools/unattended/unattended.test.sh@d46172f9acc3:9614` reads
`` ending ` · cause spend-cap · pick <its ending>` `` in place of the bare cause. The arm's other
check on the cause reads the printed line, not the row, and stays.

### The pages

| Place | Read at | What it states after |
|---|---|---|
| verbs guide, bare form | `tools/unattended/VERBS.template.md@412e069cca2f:476` | the row ends ``open <ids> · pick <e>``, or ` · withheld policy` in the pick's place under `park-for-owner` |
| verbs guide, `--by` form | `tools/unattended/VERBS.template.md@412e069cca2f:485` | the cause sits before the tail, so the row ends as below |
| `help/loop.md` | `help/loop.md@b6720cf36723:2467` | the row ends as below |
| `help/runtime.md` | `help/runtime.md@601294e83fb4:1096` | the row ends as below |

The `--by` row ends ` · cause spend-cap · pick <ending>`, or
` · cause spend-cap · withheld policy` under `park-for-owner`. The guide spells the ending `<e>`, as
its bullet already does. Each of these code spans stays on one line, so a line-based search finds it.
The words around them are the builder's.

The guide's copy is made by running `bash tools/unattended/adopt-unattended.sh`, which copies the
template where the two differ. The `<!-- usage: … -->` stamp in `help/loop.md` does not move: a
prototype of this guide edit derived the same fingerprint, `4241e6f7`.

### The sweep

Run at `bc2a68c0`, whose tree differs from the base only in records, with `git grep` over the tree
outside `memory/builds`:

- `cause spend-cap` and `on-exhausted` name the five places of S1 to S4, the guide's rendered copy,
  and `tools/loop/budget.py`, which already owes the tail at `tools/loop/budget.py@4442fd40b129:1169`.
- `reason ending` adds two readers that hold. `tools/unattended/unattended.sh#read_exhausted_row`
  takes the first word after `reason ending`. The `driver-exhausted` plant of `tools/loop/budget.py`
  matches a substring that stops before the tail.
- `withheld policy` adds `tools/loop/position.py`, which already parses the tail.

No sixth place was found. AC3 re-runs the search that finds a row spelled as ending at its cause.

### Inventory

No name, file, key or verb is minted.

### Files touched (estimate)

- `tools/runtime/spend.py`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `help/loop.md`
- `help/runtime.md`

### Alternatives rejected

- **Type `close-incomplete` as the owed pick.** The bare form's assertion does, and it holds. Here it
  would be a second typed copy of the default ending, and a changed default would strand it.
- **Drop the `$` anchor, or accept any pick.** The match would then pass a row whose tail is missing
  or disagrees with its ending, so a later change to the tail would go unseen.
- **Share one pattern between the two readers.** The kits are copy-installed and one reader is bash,
  so a shared source would be a new mechanism for one line.

## 5. Production-readiness checklist

- security — N/A — no input, write path or grant changes.
- perf / scale — N/A — one pattern replaces another in each reader.
- error / empty / loading states — a run-state file with no row still counts none, and the case reds.
- observability — the fixture's failure line still prints the rows it matched.
- risks — build dRedeemedHarness edits the same suite; S2 is held to two lines and reconciled at
  landing.
- testing — the fixture runs whole, the suite's pattern runs alone over a row the driver wrote, and
  the suite itself is named owed.
- migration — N/A — rows already written are not rewritten, and no reader of them changes.
- user docs — `help/loop.md` and `help/runtime.md`, S4.

## 6. Acceptance criteria

Two scratch files serve AC2. The first, `keep-row.py`, runs the spend fixture and leaves its scratch
repository in place, so the row in it is one the driver wrote:

```python
import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, sys.argv[1] + "/tools/runtime")
import spend
kept = []
spend.remove_tree = kept.append
spend.run_fixture(None)
print("%s/r/memory/builds/tHz/RUN.md" % kept[0].as_posix())
```

The second, `row-check.sh`, runs from the top of the worktree with that path as its argument. It
extracts each reader's pattern from its file, at the base and in the tree, and counts matches over
the row as written, over the row with another pick, and over the row with no pick:

```bash
run=$1; base=1142b3cb26; t=tools/unattended/unattended.test.sh; s=tools/runtime/spend.py
read_suite() { sed -n "s/^same \"--by spend-cap parks one row naming its cause\" .*grep -c '\(.*\)' memory.*/\1/p"; }
read_fixture() { sed -n 's/.*re\.search(r"\(.*on-exhausted.*\)", ln).*/\1/p'; }
count() { # label · suite pattern · fixture pattern
  local e
  for e in 's/^//' 's/ · pick [a-z-]*$/ · pick other/' 's/ · pick [a-z-]*$//'; do
    printf '%s · suite %s · fixture %s · %s\n' "$1" "$(sed "$e" "$run" | grep -c -- "${2:?}")" "$(sed "$e" "$run" |
      python -X utf8 -c 'import re, sys; print(sum(bool(re.search(sys.argv[1], l.rstrip("\r\n"))) for l in sys.stdin))' "${3:?}")" "$e"
  done
}
count base "$(git show "$base:$t" | read_suite)" "$(git show "$base:$s" | read_fixture)"
count tree "$(read_suite <"$t")" "$(read_fixture <"$s")"
```

- **AC1** — When `python tools/runtime/spend.py --fixture` runs, it prints
  `spend: PASS — 7 case(s) · 0 failed` and exits 0, its AC3 cap case among the `ok` lines.
  Red when: the match still ends at the cause, as at base, where that one case prints `spend: FAIL`.
  cost: two to four minutes (PINNED, node d, 2026-12-24).
  fixture: on this node, a clone of this worktree under `%TEMP%`, because the fixture needs the kit
  and the temp directory on one drive. The clone takes the edited `tools/runtime/spend.py` by copy
  where the edit is not committed yet.
  figure: seven is PINNED, the case count at base.
- **AC2** — When `keep-row.py` runs with that clone's path, and `bash row-check.sh` then runs over the
  file it names, the three `base` lines count 0, 0 and 1 for both readers, and the three `tree` lines
  count 1, 0 and 0.
  Red when: a reader still ends at the cause, so its first `tree` count is 0; or it accepts any pick,
  so its second is 1; or it treats the tail as optional, so its third is 1.
  cost: one more run of the fixture. Remove the scratch repository afterwards.
  permission: the suite itself may not run in this build, so its assertion is observed as its pattern.
- **AC3** — When ``git grep -nE 'cause spend-cap[$`]' -- . ':!memory/builds'`` runs, it prints nothing
  and exits 1.
  Red when: a pattern, a comment or a page still ends the row at its cause. At base it prints seven
  lines, in `help/loop.md`, `help/runtime.md`, the guide, its copy, `tools/runtime/spend.py` and twice
  in the suite.
  figure: seven is PINNED, counted at base on 2026-12-24.
- **AC4** — When `git grep -cF 'cause spend-cap · pick <'` and
  `git grep -cF 'cause spend-cap · withheld policy'` run over `help/loop.md`, `help/runtime.md`,
  `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`, each names all four
  files. `git grep -cF 'open <ids> · pick <e>'` over the last two names both.
  Red when: a page drops the cause without stating the tail, or states the pick alone, or the guide's
  bare form keeps its row with no tail. At base all three searches print nothing.
- **AC5** — When `cmp tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md` runs, it
  exits 0, and `git diff --stat 1142b3cb26 -- tools/unattended/unattended.sh` run at the unit's commit
  prints nothing.
  Red when: the template is edited and the guide is not re-rendered, or the driver is changed to fit
  its readers.

## 7. Gates

`unattended kit gate` · `unattended protocol size` · `unattended skill wiring` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `docs` · `help page commands` · `lexicon naming predicates` · `runtime selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms`

New arm: tools/unattended/unattended.test.sh · covers AC2 · the base's pattern over a row the driver wrote counts none, and so does the new pattern over that row with another pick · none

`runtime selftest` is the leg that runs the spend fixture. The last six legs are owed by their guards
alone and grade nothing this unit changes. The driver suite is named OWED: it runs
only on the owner's typed `slow suites:` line, as any other held suite does. The full bar runs once,
at the push boundary.

What these checks do not see: a ` · withheld policy` row written under a spend cap, which no plant
stages, and a page that wraps the cause's code span across two lines.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 10. Reuse audit

The seam is the check TOOL-dMendedMail-4 built in `tools/loop/budget.py#run_budget_plant`, which owes
the cause and then the derived pick. The suite's bare-form assertion "--exhausted parks one
exhaustion row" is its twin for the row with no cause. This unit gives the two stale readers the same
rule in place and adds no function. The scout's record
`memory/builds/dSettledFork/build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md` names the
readers of a decision row's tail, `AWK_DECISION_TAIL` and `parse_decision_tail`. Neither fits: each
splits a tail off a row, and these two readers assert one whole row. No scout ran for this build.

Recall terms used: `python tools/memory-recall/query.py "which readers match the exhaustion decision
row and its tail" --terms "exhaustion row flow.on-exhausted pick tail withheld policy cause spend-cap
derive_exhausted_tail dSettledFork decision row park"`
