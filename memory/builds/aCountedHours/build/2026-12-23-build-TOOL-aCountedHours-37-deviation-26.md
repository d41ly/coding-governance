# TOOL-aCountedHours-37 deviation 26 — a commit with no pass-legs.sh is refused before a copy is made

**Serves:** deviation TOOL-aCountedHours-37

- **Departs from:** TOOL-aCountedHours-37@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the refusal belongs to step 4, after the dead copies are swept and the copy is cut
- **After:** the script reads the commit tree for that path right after step 1, so the refusal cuts no copy and sweeps none
- **Cause:** builder discovery
- **Reason:** git answers the question from the commit alone, and a copy costs 11 to 56 s (PINNED 2026-12-22)
- **Evidence:** tools/run-gates/pass-legs.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-37
- **Made-by:** lease-aCountedHours
- **Origin:** written
