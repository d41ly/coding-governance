# dSettledFork — asks

## Asks
- TOOL-dSettledFork-9 · filed 2026-12-21 · A READER'S FALLBACK BRANCH CAN SHIP WITH NO ARM. The closing review of this build (M3) found `check_open_decision`'s fallback in tools/unattended/unattended.sh unexercised by any arm while every primary reading was green. The `harness arms (fail branches armed or pinned)` leg should treat a reader's fallback branch, the path taken when its primary source does not resolve, as a branch that owes an arm or a pin, so a fallback with neither reds the bar · accept a leg that names an unarmed fallback branch red, seen red on a staged break that deletes the arm
- TOOL-dSettledFork-10 · filed 2026-12-21 · A VERB'S DOCUMENTED EXIT LIST CAN LAG ITS FUNCTION. The closing review of this build (L4) found `--pay-leg` documented with exits 0, 1 and 77 while `run_leg_payment` also reaches 2 through `print_env_failure`. The `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` leg should compare each verb's documented exit list with the exit codes its function reaches, helpers included · accept a leg that names a reached exit no page lists, seen red on a staged break that drops one from the verbs guide

## Dispositions
- SEV · TOOL-dSettledFork-9 · LOW · a fallback with no arm is a test gap, not a wrong verdict; unit 8 of this build arms the one the review found
- KEEP · TOOL-dSettledFork-9 · a gate of its own in the run-gates kit, so a build of its own; the left-shift of this build's closing-review M3
- SEV · TOOL-dSettledFork-10 · LOW · a documentation lag, which unit 8 of this build closes for --pay-leg
- KEEP · TOOL-dSettledFork-10 · a gate of its own in the unattended kit's driver-populations leg, so a build of its own; the left-shift of this build's closing-review L4
