# TOOL-cFencedWalk-10 — the port's closing review: the conf reader admits plain assignments alone, three branches gain the arm they lacked, and two records say what was built

**Status:** CLOSED · rev-1 · 2026-12-22 · node c · Tier-2 · base dcfa9270 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-cFencedWalk-10-override-2.md](../build/2026-12-22-build-TOOL-cFencedWalk-10-override-2.md) | override | — |
| [2026-12-22-build-TOOL-cFencedWalk-10-widen-2.md](../build/2026-12-22-build-TOOL-cFencedWalk-10-widen-2.md) | widen | — |
| [2026-12-23-build-TOOL-cFencedWalk-10-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-cFencedWalk-10-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-cFencedWalk-10-red-fix-1.md](../build/2026-12-23-build-TOOL-cFencedWalk-10-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-cFencedWalk-10-red-fix-2.md](../build/2026-12-23-build-TOOL-cFencedWalk-10-red-fix-2.md) | red-fix | — |
| [2026-12-23-build-TOOL-cFencedWalk-10-red-fix-3.md](../build/2026-12-23-build-TOOL-cFencedWalk-10-red-fix-3.md) | red-fix | — |

<!-- /gen:spec-records -->

## 1. Goal

The port's closing review, round 1, confirmed five medium and three low findings in six items. They are
one batch by M4's rule. The largest is that `read_declared_gate_cmd` can admit a conf that sourcing
reads as another bar, which is the disagreement `TOOL-cFencedWalk-7` was built to end.

## 2. Scope (IN)

- **S1** (ids 1, 3, 9) — `read_declared_gate_cmd` admits a conf only when every line that is neither
  blank nor a comment is one plain column-0 assignment. The value is a double-quoted string holding no
  `$`, backtick, backslash or `"`, a single-quoted string, or one unquoted literal word, each with an
  optional trailing comment. Any other line refuses, naming itself. Both carried copies stay
  byte-identical. Observed by AC1 and AC2.
- **S2** (ids 1, 3, 9) — The corpus arm of `.githooks/pre-push.test.sh` grades whole confs beside single
  lines, so a split that spans lines is seen. Observed by AC1.
- **S3** (id 5) — One arm in the hook suite and one in the evidence suite push and grade a tree whose
  conf declares the kit's own runner. Observed by AC3.
- **S4** (id 6) — The route fixture of `tools/run-gates/verdict_flow.py` compares each row's class beside
  its route. Observed by AC4.
- **S5** (id 7) — One canary arm sets the wall between one and two times the red legs' ceilings and reads
  the outrun warning. Observed by AC5.
- **S6** (ids 8, 10) — `TOOL-cFencedWalk-1`'s S1 and AC1 say the control runs with R at `HEAD` too, and
  the survey row of `adopt-memory-tree.sh` names the lines its pinned blob holds. Observed by AC6.

## 3. Non-goals (OUT)

- The left-shift gates the review proposes beyond these arms: a spec-token join for quoted reason
  strings, and a line check for blob pins. Each is a gate over records of its own.
- Moving the reader to Python, or making the unattended driver call it.
- Merging or pushing without the owner's ask.

### Edges

none

## 4. Design

One regular expression decides a line: a name, `=`, one of the three value shapes, then nothing or a
comment. A compound command, a heredoc, a continuation, an `eval`, an `export` and an indented line all
fail it, so the reader needs no list of the constructs it cannot follow. The value class for an unquoted
word gains `,`, `@`, `%`, `+` and `=`, which an assignment reads literally.

A comment inside a double-quoted value was refused before, because the comment was cut first. Sourcing
keeps it as text, and the expression reads it the same way, so that corpus row becomes an admitted one.

The cost is that a conf holding any other shape refuses every default-branch push that has no
`GOV_GATE_CMD`, whatever key the line sets. The refusal names the line and the two ways out: write it as
a plain assignment, or name the kit's runner as `GOV_GATE_CMD` in `.githooks/gate-env.sh`. Any other
`GOV_GATE_CMD` is compared with the declaration, so it meets the same refusal. This repository's conf and the
shipped example hold no such line.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `tools/run-gates/post-merge.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/verdict_flow.py`
- `tools/run-gates/README.md`

## 5. Production-readiness checklist

- security — the pushed conf stays unevaluated; the reader admits less than before, never more shell.
- perf / scale — N/A: one expression a line, no process.
- error / empty / loading states — an absent or empty conf still reads as no declaration.
- observability — the refusal names the line and the two ways out.
- risks — an adopter whose conf computes a value is refused at its next push; §4 names the way out.
- testing — AC1 to AC5 are arms, each seen red on the code it replaces.
- migration — N/A: no stored shape moves.
- user docs — the run-gates README states the wider refusal.

## 6. Acceptance criteria

- **AC1** — When `read_declared_gate_cmd` reads a conf from the corpus, it refuses, or its `DG_CMD` equals
  what a sourcing subshell reads. The confs of an `if false` block, a heredoc, a continuation, a
  conditional second value and a split `eval` all refuse.
  Red when: the reader of `a4fa0146` runs over the same corpus.
- **AC2** — When `read_declared_gate_cmd` reads this repository's `.unattended.conf` and the shipped
  example, it returns 0 with the declared `GATE_CMD`.
  Red when: the expression drops the trailing-comment arm or a value shape either file uses.
- **AC3** — When `.unattended.conf` declares the kit's runner and `GOV_GATE_CMD` is unset, the hook and
  `post-merge.sh` run the runner and print no line saying the bar is the declared `GATE_CMD`.
  Red when: either comparison with the runner is dropped.
- **AC4** — When `verdict_flow.py --fixture` runs its route case, the `e` row's class reads
  `ENVIRONMENT`.
  Red when: `ENVIRONMENT` is dropped from `CLASSES`.
- **AC5** — When a bar's wall sits between one and two times its red leg's ceiling, the prologue prints
  `it can outrun the`.
  Red when: the comparison reads the sum once.
- **AC6** — When `git grep "which is its own commit"` runs over the spec of `TOOL-cFencedWalk-1`, only its
  revision log answers, and each line the survey row pins holds a `find .` in that blob.
  Red when: either text is left as it stood at `a4fa0146`.

## 7. Gates

`pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `pre-push run-log line` · `run-gates canary` · `run-gates evidence` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest` · `memory hygiene`

New arm: .githooks/pre-push.test.sh · covers AC1 AC3 · the reader of a4fa0146, and a comparison with the runner dropped · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC3 · the same comparison dropped from post-merge · its assertion floor
New arm: tools/run-gates/run-gates.test.sh · covers AC5 · the comparison reading the sum once · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from the port's closing review, round 1 (ids 1, 3, 5, 6, 7, 8, 9, 10).

## 10. Reuse audit

The reader, its corpus, the BG and PM fixtures and the attribution fixture all exist, and each item
extends the one the review names; no existing seam fits beyond them.

Recall terms used: "how should the pre-push hook read GATE_CMD from .unattended.conf without sourcing
it" --terms "GATE_CMD declared bar parse never source conf shape refuse pre-push post-merge GATE_RUNNER
deny by default two readers"
