# TOOL-cFencedWalk-1 — a red leg green at R is re-run at the run's own commit, and green there too reads ENVIRONMENT and lands

**Status:** INPROGRESS · rev-3 · 2026-12-22 · node c · Tier-2 · base 2b852f5f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md](../build/2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md) | journal | TOOL-cFencedWalk-2 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-12-22-build-TOOL-cFencedWalk-1-override-1.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-override-1.md) | override | — |
| [2026-12-22-build-TOOL-cFencedWalk-1-widen-1.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-widen-1.md) | widen | — |
| [2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md](../prompts/2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md) | research | TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md](../reviews/2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md) | diff-review | TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |

<!-- /gen:spec-records -->

## 1. Goal

The bar's red attribution calls a red leg OWN when the leg is green at R. R runs in a clean scratch
worktree and L runs in the real working tree, so a red that only untracked content causes reads OWN,
and under `INHERITED_RED=land` pre-push refuses a commit that is green in a clean checkout of
itself (nc, 2026-10-11, ps-hygiene over nested worktrees). Before concluding OWN from green at R,
the attribution re-runs the leg at L's own commit in a clean checkout. Green there too is a new
verdict, ENVIRONMENT, printed with its reason and landable wherever an INHERITED red lands (owner
ruling at kickoff).

## 2. Scope (IN)

- **S1** — In `tools/run-gates/run-gates.sh` `derive_attribution`, a leg green at R runs once more,
  as the control, at `HEAD` in the R worktree after a forced checkout and `git clean -fdx`, under R's
  ceiling for its row. The control runs only when the tracked tree equals `HEAD`
  (`git diff --quiet HEAD`); otherwise the leg reads OWN, `green at R; the tracked tree differs from
  HEAD, so no clean commit holds what L ran`. It runs on L's own branch when L has one, with `HEAD`
  at R as well, because a leg can be green on any detached `HEAD` and red on its branch. Green:
  ENVIRONMENT, `green at R and at its own commit <sha8> in a clean checkout, so content this commit
  does not hold makes it red`. Red: OWN, `green at R and red at its own commit
  <sha8> in a clean checkout`. A control past its ceiling reads OWN saying so. A wall cut reads DEAD
  PROBE `cut by the wall`, as every R run does. Observed by AC1 and AC2.
  **Readers:**
  by name: `.githooks/pre-push` `check_inherited_verdict`; `tools/unattended/unattended.sh`
  `read_gates_record` and the owner-landing check before `fail 83`; the run-gates README's verdict
  list and the runner's header usage line; `tools/run-gates/run-gates.test.sh`'s record-shape arm.
  by value: `.githooks/pre-push` `check_inherited_verdict` and `tools/unattended/unattended.sh`
  `read_gates_record`, which compare the attribution record's verdict column with INHERITED.
- **S2** — The R worktree returns to R after a control as it does after an age probe: the return
  block runs after any verdict that moved the worktree, not after INHERITED alone. Observed by AC2.
- **S3** — ENVIRONMENT counts toward `ATTR_LANDABLE` and `ATTR_LAND_LEGS` beside INHERITED, and the
  inherited-green stamp line names both verdicts. Observed by AC3.
- **S4** — `.githooks/pre-push` `check_inherited_verdict` admits ENVIRONMENT rows. When any row reads
  ENVIRONMENT, the hook prints one line naming those legs and why they land, above the unchanged
  landing line. Observed by AC4.
- **S5** — `tools/unattended/unattended.sh` reads ENVIRONMENT as INHERITED reads in `read_gates_record`'s
  landable count and in the owner-landing refusal. The MET line names the ENVIRONMENT legs when there
  are any, and is byte-unchanged otherwise. `write_inherited_asks` files no ask for one: no commit at R
  owns it. Observed by AC5.
- **S6** — The classifier comment states rule 3's control. Its "does not check" paragraph says that a
  comparator hit reads OWN before any control runs: that is the safe direction, and it is kept. The
  run-gates README's attribution section lists ENVIRONMENT. Observed by AC6.

## 3. Non-goals (OUT)

- No change to the comparator rule, KF3, CONTENDED, DEAD PROBE or rule 5.
- No new knob: the control runs whenever rule 3 would have read green at R.
- No ask filed for an ENVIRONMENT leg and no gate for disk-walking legs; the class record is
  `TOOL-cFencedWalk-4`'s.
- The selftest runner's own attribution (`run-selftests.sh --attribute`) is unchanged.
- No merge to main and no push without the owner's ask.

### Edges

none

## 4. Design

The control reuses the R worktree, the way the age probe already moves it to `R~n` and back, so one
bar makes one worktree. It runs L's argv, which equals R's row by this point because rule 3 has
already read OWN on any argv difference. The control grades the leg's exit code alone, because the
question is whether the commit can be green and a clean exit answers it. The dirty-tree refusal is
what keeps the verdict about a commit: with tracked edits in the tree, L ran bytes no commit holds,
and a control at `HEAD` would grade the wrong ones.

Why ENVIRONMENT lands: the pushed object is the commit, and the control shows the commit green for
that leg in a clean checkout of itself, which is stronger evidence than INHERITED gives. What it
costs: a leg that is flaky on the disk can pass once in a clean checkout and land. That is the
same trust a green bar gives a flaky leg, and the line names it every time.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`

### Alternatives rejected

- A second scratch worktree at `HEAD`. It costs one more `worktree add` per bar, and the R worktree
  already has a tested move-and-return path.
- ENVIRONMENT blocks rather than lands. The owner chose landing at kickoff.
- A diff of untracked paths against the leg's argv. An untracked file is invisible to every probe the
  classifier holds, and naming which file did it would need the leg's own population.

## 5. Production-readiness checklist

- security — N/A: the control runs the same argv R already ran, in the same scratch worktree.
- perf / scale — at most one more run of each red leg that is green at R, under R's ceiling and inside
  the bar's wall; nothing runs on a green bar.
- error / empty / loading states — a dirty tree, a control past its ceiling, a wall cut and a
  worktree that cannot return each have a named verdict (S1, S2).
- observability — each verdict prints its reason on its `GATE attr` line and in the record's reason
  column; the hook names the ENVIRONMENT legs it lands (S4).
- risks — a flaky leg green once in a clean checkout lands; said in §4 and on every such line.
- testing — AC1 to AC5, each observed red first.
- migration — N/A: the record gains one verdict value in an existing column; an older reader treats
  it as not INHERITED and refuses, the safe direction.
- user docs — the run-gates README (S6).

## 6. Acceptance criteria

- **AC1** — When a one-leg fixture whose leg reds while an untracked `junk/x` exists is committed
  clean and its bar runs with R at `HEAD~1`, the leg reads `ENVIRONMENT · green at R and at its own
  commit`. With R at `HEAD` it reads the same. With
  `junk/x` committed it reads `OWN · green at R and red at its own commit`. The existing `greenr`
  leg, whose tracked tree is dirty, reads `OWN · green at R; the tracked tree differs from HEAD`.
  Red when: the control is removed, so the untracked leg reads `OWN · green at R` (observed against
  BASE first); the clean-tree check is dropped (the dirty leg reads ENVIRONMENT); the control runs on a
  detached `HEAD`, so a leg green on any detached `HEAD` reads ENVIRONMENT and not OWN.
- **AC2** — When the same fixture carries a second red leg that reads INHERITED, sorted after the
  ENVIRONMENT leg, that leg still reads INHERITED, and one worktree is registered after the run.
  Red when: the return to R still runs after INHERITED only, so the second leg runs at `HEAD`.
- **AC3** — When the ENVIRONMENT-only fixture runs under `GATE_INHERITED_RED=land` on a tree whose
  porcelain is empty (the untracked file ignored), `gate-inherited-green` is written naming the leg.
  Red when: ENVIRONMENT is not counted landable.
- **AC4** — When the hook's inherited-red stub plants an ENVIRONMENT row under `land` at R, the push
  lands, printing the ENVIRONMENT line above the landing line, and a MIXED row still blocks.
  Red when: `check_inherited_verdict` admits INHERITED only (observed against BASE first).
- **AC5** — When the unattended driver's gates-green record carries an ENVIRONMENT row under `land`,
  the item reads `gates-green MET`, names the leg as ENVIRONMENT, and files no ask for it.
  Red when: `read_gates_record` counts INHERITED only.
- **AC6** — When `git grep -n ENVIRONMENT -- tools/run-gates/README.md tools/run-gates/run-gates.sh`
  runs, the README's verdict list, the header usage line and the classifier's rule 3 each name it.
  Red when: any of the three omits it.

## 7. Gates

`run-gates canary` · `pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `lexicon naming predicates` · `python resolver (behaviour + inline parity + idiom ban)` · `foreign-prefix parity (every self-test at three prefixes)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `govkit selftest` · `run-gates gov canary` · `scratch-guard self-test` · `measure-legs selftest` · `tier2-review self-test`

New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC3 · a one-leg fixture whose leg reds on an untracked file · none
New arm: .githooks/pre-push.test.sh · covers AC4 · the inherited-red stub with IR_VERDICT=ENVIRONMENT · none
New arm: tools/unattended/unattended.test.sh · covers AC5 · a planted attribution row reading ENVIRONMENT · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-13 · initial draft.
- rev-2 · 2026-12-22 · ported onto dcfa92709. What lands is now main's block table (`lib-verdict.sh`),
  so ENVIRONMENT is a row of it, `pass` wherever INHERITED is, and the hook and the driver read the
  row's `blocks` instead of a verdict list. A leg the attribution cache holds green at R takes the same
  control. The control runs on L's own branch, not detached, and also when R is HEAD: a leg that
  passes on any detached HEAD (the fixture of TOOL-dEarlyRed-9 AC7) would otherwise clear its own red.
- rev-3 · 2026-12-22 · S1, AC1: the control runs with R at `HEAD` too, on L's branch, as built. Both had
  described a shortcut, reading `green at R, which is its own commit`, that no code holds (closing review id 8).

## 10. Reuse audit

The worktree move is the age probe's: `derive_age` checks the R worktree out at `R~n` and the
attribution loop returns it to R with `checkout -f --detach` and `clean -fdx`. S2 widens that
return to any moved verdict rather than adding a second worktree. The run is `run_leg_at`, the
helper every R run uses. `reuse_lookup.py "re-run a red leg in a scratch worktree at another
commit"` named `add_scratch_worktree` in `tools/run-gates/lib-attribute.sh` and token neighbours only.
Recall returned `TOOL-dDerivedDocket-23` (the classifier) and `-24` (the age probe and the
inherited-green stamp), the records this unit extends.

Recall terms used: "how does red attribution treat green at R and what lands under INHERITED_RED
land" --terms "GOV_GATE_CMD GATE_CMD declared bar pre-push default runner attribution OWN green-at-R
scratch worktree untracked INHERITED_RED"
