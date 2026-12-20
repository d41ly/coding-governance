# TOOL-dEarlyVerdict-8 deviation 12 — the lander ask's text names tools/push-main.sh, as AC7 grades

**Serves:** deviation TOOL-dEarlyVerdict-8

- **Departs from:** `TOOL-dEarlyVerdict-8@rev-1` [4. Design, The ask (S5)]
- **Hand-off:** spec-to-code
- **Before:** S5's --text opens "the attended lander writes Gov-Mint: ..." and names no file, while AC7 wants the ask row to name tools/push-main.sh's mint
- **After:** the ask's --text opens "the attended lander, tools/push-main.sh, writes Gov-Mint: ...", the rest of the S5 command as written; filed as TOOL-dEarlyVerdict-9
- **Cause:** builder discovery
- **Reason:** the design's command text and AC7 cannot both hold: the row S5 writes would not name tools/push-main.sh, so AC7's grep would find no row naming the lander's file; the criterion wins
- **Evidence:** memory/builds/dEarlyVerdict/BACKLOG.md#TOOL-dEarlyVerdict-9
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-8
- **Made-by:** lease-dEarlyVerdict
