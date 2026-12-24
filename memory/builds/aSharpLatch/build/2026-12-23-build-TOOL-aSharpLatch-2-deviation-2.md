# TOOL-aSharpLatch-2 deviation 2 — derive_prompt_name counts a name in any letter case, or the retry never ends on Windows

**Serves:** deviation TOOL-aSharpLatch-2

- **Departs from:** `TOOL-aSharpLatch-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** derive_prompt_name does not change, since each pass of the loop finds one more file and derives a higher number
- **After:** its number pattern ignores letter case, one flag, it lists the folder whole in place of a glob, which minds the case on macOS, and arm 24 gains the row rival-case
- **Cause:** builder discovery
- **Reason:** a Windows folder matches in any letter case and the pattern did not, so a render for a build slug typed in another case derived a taken name each time; under the exclusive open that repeats for ever, where before it overwrote the file
- **Evidence:** tools/roles/handoff.py#derive_prompt_name
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSharpLatch under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharpLatch-2
- **Made-by:** owner
- **Origin:** written
