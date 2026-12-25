# TOOL-dRedeemedHarness-2 deviation 9 — the Skill's render measured ten bytes more than the spec's figure

**Serves:** deviation TOOL-dRedeemedHarness-2

- **Departs from:** `TOOL-dRedeemedHarness-2@rev-2` [4. Design, The Skill's size row]
- **Hand-off:** spec-to-code
- **Before:** The render measures 11480 bytes (PINNED at 96b4f31baf) against a row of 11495
- **After:** the render measured 11490 before the four lines and 11628 after them, and the row is 11628
- **Cause:** builder discovery
- **Reason:** the figure was read at the spec's base ecaffd7a, and the merge the run started from moved the Skill by ten bytes; the four lines add the 138 the spec counted
- **Evidence:** tools/template-size-limits.txt#.claude/skills/unattended/SKILL.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-2
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
