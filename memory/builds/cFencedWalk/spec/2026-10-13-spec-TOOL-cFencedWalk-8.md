# TOOL-cFencedWalk-8 — the closing review's minors: every reader of the landable set names ENVIRONMENT, its two guards are tested, and the fixture and the cost line follow

**Status:** INPROGRESS · rev-1 · 2026-10-13 · node c · Tier-2 · base 512c937f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md](../build/2026-10-14-build-TOOL-cFencedWalk-1-1-acceptance-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-7 |
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 |

<!-- /gen:spec-records -->

## 1. Goal

The closing review of `TOOL-cFencedWalk-1..4`, round 1, confirmed five medium and three low items
that `TOOL-cFencedWalk-7` does not close: M3, M4, M5, L1, L2 and L3. They are one batch by M4's rule.
Each is a place the landable set grew to INHERITED or ENVIRONMENT and a reader, a test or a doc kept
the old set, plus one missed fixture and one unprinted cost.

## 2. Scope (IN)

- **S1 (M3)** — `.githooks/pre-push.test.sh`'s `t16a` fixture is built with `BG_DECL="$BG_WRAP"`,
  like the other wrapper fixtures. Observed by AC1.
- **S2 (M4)** — `tools/unattended/unattended.test.sh` seeds an ENVIRONMENT row for the owner-landing
  handoff and for `--close --override gates-green`, and asserts each is admitted. Observed by AC2.
- **S3 (M5)** — `tools/unattended/STOPS.template.md` and `VERBS.template.md` state the landable set as
  INHERITED or ENVIRONMENT wherever they state it, and that an ENVIRONMENT leg gets no ask. The
  rendered `memory/guides/UNATTENDED-STOPS.md` and `UNATTENDED-VERBS.md` follow. Observed by AC3.
- **S4 (L1)** — `tools/unattended/unattended.sh`'s park hold line and the gates-inherited fact name the
  ENVIRONMENT legs when there are any, byte-unchanged otherwise, and the check_handoff_bar and S7
  headers say INHERITED or ENVIRONMENT. Observed by AC2 and AC3.
- **S5 (L2)** — the stamp-writer comment in `tools/run-gates/run-gates.sh`, the age section of
  `tools/run-gates/README.md` and the policy block of `.githooks/gate-env.sh` name ENVIRONMENT beside
  INHERITED. Observed by AC3.
- **S6 (L3)** — the attribution pass prints, beside its bound, that a leg green at R runs once more at
  its own commit under its R ceiling, and counts that run in the outrun-the-wall comparison. Observed
  by AC4.

## 3. Non-goals (OUT)

- No gate for the class "a verdict set grew and a reader kept the old one"; the review proposed one,
  and it is filed as an ask rather than built here.
- No change to which verdicts land.
- No merge to main and no push without the owner's ask.

### Edges

none

## 4. Design

Each item is the fix the review's skeptic judged sound, taken as written. The hold line and the fact
reuse the `_genv` phrase the MET line already builds. The cost line sits beside the age probe's own
line and has the same shape.

### Files touched (estimate)

- `.githooks/pre-push.test.sh`
- `.githooks/gate-env.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/STOPS.template.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-STOPS.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/README.md`

## 5. Production-readiness checklist

- security — N/A: text, tests and one printed line.
- perf / scale — N/A: no new run; S6 only prints and counts one that already happens.
- error / empty / loading states — N/A.
- observability — S6 is an observability fix; S4 makes two operator lines true.
- risks — none beyond a reworded line a reader may grep; the arms that grep it move with it.
- testing — AC1, AC2 and AC4 run in suites; AC3 is a grep.
- migration — N/A.
- user docs — S3 and S5.

## 6. Acceptance criteria

- **AC1** — When the hook suite runs, the T16 AC1 arm passes, and the suite's reds are exactly the set
  red at `7fdd3e80`.
  Red when: `t16a` is built without `BG_DECL`.
- **AC2** — When the unattended suite runs, the two new ENVIRONMENT arms pass: owner-landing reaches
  `HELD`, and `--close --override gates-green` is admitted; and a park-policy ENVIRONMENT-only red
  prints a hold line naming ENVIRONMENT.
  Red when: `check_inherited_override` admits INHERITED only, or the hold line drops `_genv`.
- **AC3** — When `git grep -n "INHERITED"` runs over the files S3, S4 and S5 name, every sentence that
  states which reds land, are overridable or are stamped names ENVIRONMENT beside INHERITED.
  Red when: one such sentence names INHERITED alone.
- **AC4** — When a bar with a red leg green at R runs under `GATE_ATTRIBUTE`, its attribution
  prologue prints the control line.
  Red when: the line is removed.

## 7. Gates

`pre-push self-test` · `run-gates canary` · `recall floor` · `recall floor arms` · `unattended kit gate` · `playbook validity gate` · `unattended skill wiring` · `memory hygiene` · `kit/dogfood doc parity` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `govkit selftest` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/unattended/unattended.test.sh · covers AC2 · ENVIRONMENT rows seeded for owner-landing, the gates-green override and a park hold · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-13 · initial draft, promoted from the closing review of TOOL-cFencedWalk-1..4, round 1: M3 (id 8), M4 (id 10), M5 (id 12), L1 (ids 4, 7), L2 (ids 5, 13), L3 (id 14).

## 10. Reuse audit

Every fix is the round-1 skeptic's sound proposal at the line it names; the hold line takes the MET
line's `_genv`, and the cost line takes the age probe's prologue line. No new seam.

`reuse_lookup.py "name every verdict a landing guard admits"` named only token neighbours;
no existing seam fits beyond the lines the review named.

Recall terms used: "how does red attribution treat green at R and what lands under INHERITED_RED
land" --terms "GOV_GATE_CMD GATE_CMD declared bar pre-push default runner attribution OWN green-at-R
scratch worktree untracked INHERITED_RED"
