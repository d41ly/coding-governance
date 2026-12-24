# TOOL-cFencedWalk-10 — acceptance ledger, and the build's close with its slow suites unrun

**Serves:** journal TOOL-cFencedWalk-10
**Caused-by:** TOOL-cFencedWalk-10

Observed on node c over `093c49bd`, on 2026-12-22. No self-test suite ran. Each arm was cut from its
suite's own text into a scratch harness holding that suite's fixture functions, then run once over the
shipped code and once over a copy carrying the staged break.

**Evidences:** TOOL-cFencedWalk-10
- AC1 — `read_declared_gate_cmd` — the reader of `a4fa0146` admitted all six whole confs and missed four corpus rows; the new one refuses the six and agrees with a sourcing subshell on every admitted row.
- AC2 — `.unattended.conf` — it and the shipped example read back their declared `GATE_CMD`; with the trailing-comment arm dropped from the expression, two commented corpus rows were refused.
- AC3 — `GATE_CMD` — with the conf naming the runner, the hook ran the runner once and landed, and `post-merge.sh` ran it with no declared-bar line; with either comparison dropped, each named the runner as another bar.
- AC4 — `ENVIRONMENT` — the route fixture reads ok; with the word out of `CLASSES` it reads FAILED.
- AC5 — `it can outrun the` — printed with 1598 seconds left against a 1000-second bound (at 093c49bdc); with the sum read once, no warning.
- AC6 — `git grep "which is its own commit"` — over the spec of `TOOL-cFencedWalk-1` only its revision log answers, and lines 846 and 849 of the pinned blob each hold a `find .`.
- seen-red — `pre-push self-test` — red `a4fa0146` — green `093c49bd` — the corpus and whole-conf arms over the old reader, and the runner arm over a hook whose comparison with the runner always holds
- seen-red — `run-gates evidence` — red `093c49bd` — green `093c49bd` — the runner arm over a post-merge whose comparison with the default bar always holds
- seen-red — `run-gates canary` — red `093c49bd` — green `093c49bd` — the outrun arm over a runner that compares the sum once

## The close

The owner's word on 2026-12-23 was "land it without any slow suites". It is the ask for the merge and the
push, and it leaves these suites unrun over the port: `pre-push.test.sh`, `pre_push_bar_selftest.py`,
`run-gates.test.sh`, `run-gates.evidence.test.sh`, `unattended.test.sh` and
`check-memory-hygiene.test.sh`. Their runs stay owed, and wait for the owner's typed opt-in.

What stands in for them is the scratch checks above and those of the port ledger. The arms of
`TOOL-cFencedWalk-1`, `-2`, `-7` and `-8` were last run inside their suites on the old branch, in October.
No suite has run them over today's main.
