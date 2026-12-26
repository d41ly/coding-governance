# TOOL-aStraightErrand-1 deviation 10 — a kept fault answers only a caller who has not read it, and a kept commit only while HEAD holds it

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [4. Design, The answer and the join]
- **Hand-off:** spec-to-code
- **Before:** a kept fault is printed again where no later call has printed it and the input key is unchanged, and a kept commit where the pass file is unchanged and no listed file differs from it
- **After:** a run that ends inside the join wait marks its own printed fault as read, so the next call starts anew; a fault no call printed in that time is printed once with a closing line saying nothing was run; a call that joined a run always prints that run's answer; and a kept commit also needs HEAD to hold it
- **Cause:** review finding
- **Reason:** review findings M1 and M5: a fix outside the listed files was answered with the old fault, and a commit reset away was still answered as committed. The review's further step, HEAD and the index compared before a replay, is left out: the closing line covers a fix in the index and the fixes the index does not show
- **Evidence:** tools/roles/close_pass.py derive_kept_answer and main; check_close_pass_arm red with each part cut
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
