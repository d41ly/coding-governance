# DEPL-dShippedRelease-179 deviation 1506 — a job whose own name is an expression has no row

**Serves:** deviation DEPL-dShippedRelease-179

- **Departs from:** `DEPL-dShippedRelease-179@rev-2` [4 One run, read in order]
- **Hand-off:** spec-to-code
- **Before:** A form is a text in which each expression stands for any text and a row is the job's where a form takes it, and the last line of the table still includes an older commit where the job's name was an expression.
- **After:** No row is taken for such a job in the leg, so a run that ended well is a dead probe there. The forms with an expression decide between siblings, and the matrix form and the workflow form still take rows behind a name that is text.
- **Cause:** builder discovery
- **Reason:** The two sentences cannot both hold, since the form of an expression alone takes every row. The table is the stricter one and is what the goal asks for.
- **Evidence:** `tools/integrations/ci_import.py#read_job_conclusion`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-179
- **Made-by:** lease-dShippedRelease
- **Origin:** written
