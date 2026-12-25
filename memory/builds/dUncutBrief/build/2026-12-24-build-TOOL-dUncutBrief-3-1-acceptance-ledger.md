# TOOL-dUncutBrief-3 — acceptance ledger

**Serves:** log TOOL-dUncutBrief-3
**Caused-by:** TOOL-dUncutBrief-3

One builder pass over `d12eff6fd2`. No merge bar, no self-test suite and no slice of one ran in it. Each
line below is the spec's `probe.py` over the pass's working tree. On the unedited tree it printed what
section 6 says of the base: `none: refused-lines-answers, refused-lines-breaker`, `CUT NOT FOUND` for the
last two cuts, and all seven cases on its `plants:` line.

A second scratch probe rendered seven returns through `handoff.py render --framed-by` over a git fixture,
with arm 24's two new assertion expressions: `framed-lines`, `framed-lines-mixed` and the five new plants of
that arm. All seven held. With the `handoff.py` of `d12eff6fd2` in place, the returns of
`refused-lines-answers` and `refused-lines-breaker` failed and the other five held. The arms themselves have
not run: each plant's red on its cut and green at the unit are owed to the main loop at the close.

**Evidences:** TOOL-dUncutBrief-3
- AC1 — `probe.py` — `plants: all held` and `none: all ok`; `first-read` named `answers-other-order`, `one-line` named `answers-one-line`, `framed-read` named `framed-lines-answers`.
- AC2 — `probe.py` — `second-read` named `refused-lines`, `refused-lines-answers` and `refused-lines-breaker`; `join` named `refused-lines-wrapped`.
- AC3 — `probe.py` — `none: all ok`; `remedy-answers` named `refused-lines-answers` and `remedy-optional` named `refused-lines-breaker`.
