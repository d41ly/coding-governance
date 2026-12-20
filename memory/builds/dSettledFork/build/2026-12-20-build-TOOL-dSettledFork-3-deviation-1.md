# TOOL-dSettledFork-3 deviation 1 — the commit shape refuses more than the five conditions the spec lists

**Serves:** deviation TOOL-dSettledFork-3

- **Departs from:** `TOOL-dSettledFork-3@rev-1` [4. Design, Judging a commit]
- **Hand-off:** spec-to-code
- **Before:** the index answers for a commit where five conditions hold; a prefix such as env -C or HOME=, a second cd, an unquoted expansion as an option's value and a read of a GIT_ variable are not among the refusals
- **After:** a commit also refuses behind any prefix but time or timeout, beside a second cd or a pushd, with an unquoted expansion as an option's value, and where a word outside its own arguments names a GIT_ variable at all; readStagedPaths adds --ignore-submodules=none
- **Cause:** builder discovery
- **Reason:** each is a way the commit carries a path the index read does not show, or lands in another tree or under another git configuration, which section 5 says an unread input refuses and AC5 reds when admitted
- **Evidence:** tools/hooks/scratch-guard.js#scanCommitShape
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-3
- **Made-by:** lease-dSettledFork
- **Origin:** written
