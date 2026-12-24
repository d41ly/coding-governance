# TOOL-dSteadyBar-11 — the merge-loss check is armed on the three accept cases of its ask

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 11 · closes TOOL-dUnstuckLanding-26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-12 |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-12 |
| [2026-12-24-build-TOOL-dSteadyBar-11-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dSteadyBar-11-acceptance-ledger.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 |

<!-- /gen:spec-records -->

## 1. Goal

The check TOOL-dUnstuckLanding-26 asks for already ships: TOOL-aMendedFleet-3 landed it in October, and
the pre-push hook and the lander both run it. No unit ever closed the ask. This unit arms the parts of
the ask's accept line that no test holds today, and closes it.

## 2. Scope (IN)

The first three items are in the merge-loss block of `tools/lexicon/selftest.py`.

- **S1** — The arm for a merge that takes one side asserts the whole loss line, with the merge's eight
  hex digits, the parent, the file and the name. Observed by AC1.
- **S2** — A new case keeps both sides in the merge, then takes the second parent's function out in a
  later commit. The check reports nothing. Observed by AC2.
- **S3** — A new case merges the second parent's branch again after S2's removal, while that branch still
  carries the function. The check reports nothing. Observed by AC3.
- **S4** — The ask's three cases hold at the push itself, through this tree's pre-push hook, with no
  change to the hook. Observed by AC4.

## 3. Non-goals (OUT)

- A second gate, or a merge-bar leg. The pushed range is known only at the push, so a leg over the
  branch would grade landed history again on every run (TOOL-aMendedFleet-3, section 3).
- A check on lines. Section 4 gives the evidence against it.
- Any change to `tools/lexicon/lexicon.py`, `.githooks/pre-push` or `tools/push-main.sh`.
- Any change to `.githooks/pre-push.test.sh` or `tools/push-main.test.sh`. Both already hold a
  merge-loss arm, and units 5 and 6 of this build own those suites.

### Edges

none

## 4. Design

### The build's premise, corrected

The brief says a grep on 2026-12-23 found no such gate. That grep missed one. Read at BASE:

| Part | Where |
|---|---|
| the check, `lexicon.py --merge-losses <a>..<b>` | `tools/lexicon/lexicon.py#check_merge_losses` |
| the refusal at a default-branch push, token `merge-loss` | `.githooks/pre-push`, the block headed MERGE LOSS |
| the refusal at `--prepare` | `tools/push-main.sh#check_merge_losses` |

Over `01c22e155~1..01c22e155`, the merge the ask names, the check exits 1 and prints
`LOSS 01c22e15 parent 2: tools/unattended/unattended.sh: write_ask_views`. It has refused real merges
since: TOOL-aTrimmedWait-19 and KICK-dKeptSession-89 each repaired one. The hook copy that gates pushes
on node d carries it too.

### What the ask's accept line has, and lacks

Each case was run against the check at BASE in a scratch repository, and again as a raw push through
this tree's hook, on 2026-12-23.

| Accept case | Result today | Held by a test |
|---|---|---|
| one side taken, the other's function lost: red, naming the merge and the file | refused as `merge-loss`, both named | in part: no arm reads the merge's hash |
| both sides kept: green | passes | yes |
| added by the second parent, taken out by a later commit: not reported | passes | no |

The build's prompt defines done for this ask as met by its accept line. The behaviour meets it, so what
is owed is the missing arms.

### Why the check stays on definitions

The ask's first sentence is about lines, and its accept line is about a function. TOOL-aMendedFleet-3
chose definitions, because a line check demanded a 368-line list for one documented rewrite. The report
behind that unit lists a line check under "Do not build".

The choice was measured again on 2026-12-23, over the 60 newest merges on `origin/main` at `de682d1f`.
A probe counted each line the second parent added over the merge base that the merge lacks. It flagged
28 merges, and 11 of them in Python, shell or JavaScript files. The definition check over the same span
graded 92 merges, reached through both parents, and found no loss (PINNED). The merge flagged most,
`62e2dd91`, says in its message that it joined sixteen conflicts to carry both builds. A line check
would refuse close to half of all merges.

What stays unseen is a body that lost lines while its name survived, and a loss in prose, a record row
or a configuration key. The check's docstring, the hook's header and the kit's README all say so.

### The arms

The block builds one history and writes a different resolution of the same merge per case. Its loop
gains two reads on the `keep` case, before that case's own run, whose range is fixed by hash:

1. `later`: a commit on top of the merge rewrites `a.sh` without `fb`. The range ends at that commit.
2. `again`: a new branch from `sideB` adds an unrelated file, `c.sh`, and is merged into `later`'s
   commit. The range ends at that merge.

The new branch leaves `sideB` where it is, because the later cases merge it. Both expect exit 0 and
`losses=0 masked=0 restored=0`. The two extra zeros show that nothing was found and then cleared. They
also expect `graded=1` and `graded=2`, so a range that held no merge cannot pass.

The `lose` case keeps its merge's hash, and its check compares the full line,
`LOSS <hash> parent 2: a.sh: fb`.

A prototype of all three passed against the check at BASE. Three breaks were then staged in a scratch
copy of the kit. Every arm shipped today passed under each of them:

| Staged break in `check_merge_losses` | New arm that reds |
|---|---|
| the loss line without the merge's hash | S1 |
| a definition must be in the range tip as well as in the merge | S2 and S3 |
| the merge-base clause applied to the first parent only | S3 |

### Inventory

No function, file or flag is minted. The new fixture names are locals of the block, with its `_ml_`
prefix.

### Files touched (estimate)

- `tools/lexicon/selftest.py`

### Alternatives rejected

- **A new leg that counts lines.** It would refuse the merges measured above, and be a second answer to
  a question the shipped check settles.
- **A line count that only warns.** Nobody has asked for it, and it would print on almost half of all
  merges.
- **Closing the ask with no code.** Its third case would stay unarmed, and three breaks would pass.

## 5. Production-readiness checklist

- security — N/A — test arms only, with no new write path or input.
- perf / scale — two more runs of the check and a few git calls in one suite, a few seconds.
- error / empty / loading states — `graded=` is asserted, so a fixture merge that failed reds the arm.
- observability — each arm prints the check's output when it fails.
- risks — a reader may take the closed ask for a guarantee about lines. Section 4 says what is unseen.
- testing — the arms are the unit, and each was seen red on a staged break in a prototype.
- migration — none.
- user docs — N/A — behaviour does not change, and `tools/lexicon/README.md` already describes the check.

## 6. Acceptance criteria

The first three criteria use a driver in the run's scratch folder. It cuts the merge-loss block out of
`tools/lexicon/selftest.py`, by the two section comments around it, and runs it with its own `check` and
`build_scratch_dir`. It runs no other part of the suite.

- **AC1** — When the driver runs the block, the `lose` check passes on the full line
  `LOSS <hash> parent 2: a.sh: fb`, the hash being that merge's first eight digits.
  Red when: `check_merge_losses` prints the loss without the merge's hash.
- **AC2** — When the driver runs the block, the `later` case exits 0 with `graded=1` and
  `losses=0 masked=0 restored=0`.
  Red when: the check also requires a definition to be in the range tip.
- **AC3** — When the driver runs the block, the `again` case exits 0 with `graded=2` and
  `losses=0 masked=0 restored=0`.
  Red when: the merge-base clause covers the first parent only.
- **AC4** — When a scratch repository whose `core.hooksPath` is a copy of this tree's `.githooks` runs
  `git push origin main`, the merge that lost `fb` is refused with the token `merge-loss` in
  `.git/pre-push-refusal`, its output names the merge and `a.sh`, and the remote does not move. The same
  merge keeping both, and that merge followed by a commit taking `fb` out, each get past the check to the
  later `raw-push` refusal.
  Red when: the losing merge reaches `raw-push`, or either other push is refused as `merge-loss`.
  fixture: a short path under `%TEMP%`, with `GOV_DEFAULT_BRANCH=main`.

## 7. Gates

`lexicon selftest` · `lexicon naming predicates` · `codebase-map kit selftest` · `playbook render selftest`

New arm: tools/lexicon/selftest.py · covers AC1 · the `lose` case's full line; staged by printing the loss without the merge's hash · none
New arm: tools/lexicon/selftest.py · covers AC2 · the `later` case; staged by also requiring the definition in the range tip · none
New arm: tools/lexicon/selftest.py · covers AC3 · the `again` case; staged by applying the merge-base clause to parent 1 only · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from item 11 of the build's brief, the ask's accept line and the
  probes section 4 names.

## 10. Reuse audit

The seam extended is the merge-loss block of `tools/lexicon/selftest.py`, which already builds the
history the ask describes. The brief points at the per-parent readers of TOOL-dMindYourWords-36 and -43.
Unit 36 judges the rows of one configuration file and is DEFERRED, so it offers nothing to reuse. No
reuse scout record exists for this build at the time of writing. The check was found by reading
`.githooks/pre-push`, and for a second gate no existing seam fits, because the first one already answers.

`gotchas.py --for-paths` over the suite selects `fixture-passes-by-finding-nothing`, which the asserted
`graded=` counts and the staged breaks answer.

Recall terms used: merge-losses merge-loss auto-took both parents superseded line-level definition-level dropped hunks pre-push reconcile restored masked
