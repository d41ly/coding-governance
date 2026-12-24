# cFencedWalk — acceptance ledger for the four Tier-2 units

**Serves:** journal TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8
**Caused-by:** TOOL-cFencedWalk-1

Observed on node c (Git for Windows, Python 3.14). "Pre-unit" runs used a detached worktree at the
commit before the unit with the new test files copied in; "at the tip" means the reconcile with
origin/main, `9138bdd0`, or `14d7aa0b` for the evidence suite after its helper-name fix. The held
suites ran by hand: no default bar runs them. Results at the tip: `pre-push.test.sh` all cases ok,
`pre_push_bar_selftest.py` 30/30, `run-gates.test.sh` 436 assertions, `check-memory-hygiene.test.sh`
649 assertions, `run-gates.evidence.test.sh` and `unattended.test.sh` as each line below says.

**Evidences:** TOOL-cFencedWalk-1
- AC1 — `junk/x` — on the two-leg fixture the BASE runner read the untracked-file leg `OWN · green at R`; the new runner read `ENVIRONMENT · green at R and at its own commit`, `ENVIRONMENT · green at R, which is its own commit` with R at HEAD, and the committed leg `OWN · green at R and red at its own commit`. The canary's arms pass at the tip; the dirty `greenr` leg reads the tracked-tree reason.
- AC2 — `HEAD` — with the return to R limited to INHERITED (a staged break in a scratch copy of the runner), the OWN leg graded after the control misread INHERITED; restored, it reads OWN, and one worktree is registered after the run.
- AC3 — `gate-inherited-green` — the canary's ENVIRONMENT-only arm under `GATE_INHERITED_RED=land` wrote the stamp naming `env leg` at the tip.
- AC4 — `check_inherited_verdict` — the hook suite's ENVIRONMENT arm red at the pre-unit hook (`x reads ENVIRONMENT`) and green at the tip, landing with the ENVIRONMENT line first.
- AC5 — `gates-green MET` — the unattended suite's ENVIRONMENT arm; its verdict at the tip is in the closing line below.
- AC6 — `git grep -n ENVIRONMENT -- tools/run-gates/README.md tools/run-gates/run-gates.sh` — the README's verdict list, the header usage line and the classifier's rule 3 each name it.

**Evidences:** TOOL-cFencedWalk-2
- AC1 — `DEFAULT BAR RAN - RED` — arm 0c of the bar self-test red at the pre-unit hook, where that text ran, and green at the tip, 30/30.
- AC2 — `pre-push: bar —` — the hook suite's two declared-bar arms red at the pre-unit hook and green at the tip, now in a fixture whose runner resolves (moved there by TOOL-cFencedWalk-7).
- AC3 — `post-merge.sh` — the evidence suite's two arms red at the pre-unit post-merge (`7fdd3e80`), green at `33c30051`, and at the tip after the helper-name fix.
- AC4 — `git grep -n "GATE_CMD" -- .githooks/gate-env.sh tools/run-gates/README.md tools/run-gates/post-merge.sh` — each states the default.

**Evidences:** TOOL-cFencedWalk-7
- AC1 — `read_declared_bar` — the pre-unit reader, fed a conf line that touches a sentinel, ran it and left the sentinel; the new parser refused the line by shape and left none. The hook suite's sentinel and unquoted arms are green at the tip.
- AC2 — `post-merge.sh` — the hook suite's parity arm finds the two marked parser regions byte-identical, and its 17-line corpus agrees with a sourcing subshell on every admitted line, at the tip.
- AC3 — `GATE_CMD="bash bar.sh" # the bar` — the evidence suite's four arms at `14d7aa0b`, after the merge stranded them on main's renamed helpers; verdict in the closing line below.
- AC4 — `GOV_GATE_CMD` — the unresolved-runner arm red at `512c937f` (`push SUCCEEDED`) and green at the tip.

**Evidences:** TOOL-cFencedWalk-8
- AC1 — `t16a` — the T16 AC1 arm red at `512c937f` and green at the tip, where the hook suite's reds are none at all: main fixed the four that were red at `7fdd3e80`.
- AC2 — `check_inherited_override` — the unattended suite's owner-landing, override and park-hold ENVIRONMENT arms; verdict in the closing line below. Not observed red: at `512c937f` the guard already admitted ENVIRONMENT, and a staged break would cost a three-hour suite run.
- AC3 — `git grep -n "INHERITED"` — over the files S3 to S5 name, every sentence stating which reds land, are overridable or are stamped names ENVIRONMENT; the remaining hits continue onto a line that does.
- AC4 — `GATE_ATTRIBUTE` — the fixture bar printed the control line beside its bound, and the canary's arm is green at the tip.
