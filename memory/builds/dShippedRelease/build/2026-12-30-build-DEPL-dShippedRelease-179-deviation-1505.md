# DEPL-dShippedRelease-179 deviation 1505 — a key or a job written in a form the reader reads no key from is a job of any name

**Serves:** deviation DEPL-dShippedRelease-179

- **Departs from:** `DEPL-dShippedRelease-179@rev-2` [4 Whose row it is]
- **Hand-off:** spec-to-code
- **Before:** Only a line at the job ids' own indent that is no key stands for a job with the form of any name, and a job has needs where its block has the key.
- **After:** The same holds inside a job. A quoted `name` key, an alias and a mapping on one line leave the job with a name nobody knows, and a quoted `needs` key counts as one that is there. A `jobs:` key with a comment behind it is read, and a text with no `jobs:` key is a dead probe. The inventory gains `read_unread_lines`, `read_jobs_block`, `read_run_text`, `check_row_name`, `UNREAD_NAME` and `EXPRESSION`.
- **Cause:** builder discovery
- **Reason:** Each of these forms is one GitHub reads. Taken for the job's id or for no needs, it would let another job's row, or the parent's green, stand for the job without a word.
- **Evidence:** `tools/integrations/ci_import.py#read_unread_lines`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-179
- **Made-by:** lease-dShippedRelease
- **Origin:** written
