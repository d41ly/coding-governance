# TOOL-aScopedCheck-1 deviation 3 — the git listing that tells an untracked file from a failed blame is asked only once blame fails

**Serves:** deviation TOOL-aScopedCheck-1

- **Departs from:** TOOL-aScopedCheck-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** read_line_commits answers no line for every path git ls-files does not list
- **After:** read_line_commits runs blame first, and answers no line where it fails for a path git ls-files does not list
- **Cause:** builder discovery
- **Reason:** the whole run blames each record with an unlisted row, so asking first would start one more git process for each; the two differ only for a file taken out of the index and still in HEAD, whose lines blame names truly
- **Evidence:** tools/playbook/positional.py#read_line_commits
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aScopedCheck under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aScopedCheck-1
- **Made-by:** owner
- **Origin:** written
