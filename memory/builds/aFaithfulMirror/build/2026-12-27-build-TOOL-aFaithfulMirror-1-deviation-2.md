# TOOL-aFaithfulMirror-1 deviation 2 — a known answer holds the rule that a changed derivation moves the schema's number

**Serves:** deviation TOOL-aFaithfulMirror-1

- **Departs from:** `TOOL-aFaithfulMirror-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The schema says "No check holds this rule: nothing can tell a change of derivation from another edit", section 5 says that only the two comments guard it, and the table of the plant has four steps
- **After:** `neighbour-version` has a fifth step. Over two kits of fixed bytes in a scratch directory it derives the versions map, a conf key and a versions digest, and compares them and `INDEX_SCHEMA` with `KNOWN_ANSWER` of `tools/playbook/gov_tag.py`. The comment above `INDEX_SCHEMA` names that check. It also says what the check does not see: an install receipt, the fallback, a tie of file names, what a caller hands `derive_conf_key`, and new values pinned with the number left alone
- **Cause:** review finding
- **Reason:** finding M2 of the closing review's round 1. The derivations are functions of their inputs, so over fixed inputs the answer moves only when the rule does
- **Evidence:** `tools/playbook/gov_tag.py#KNOWN_ANSWER`; step 5 read red in a scratch clone with the sort of `derive_closure_version` reversed, with `derive_extractor_versions` reading the running kit's memory-tree, and with `INDEX_SCHEMA` moved while the values stay
- **Risk:** stricter
- **Approver:** author, the gov-builder fix pass of TOOL-aFaithfulMirror-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFaithfulMirror-1
- **Made-by:** owner
- **Origin:** written
