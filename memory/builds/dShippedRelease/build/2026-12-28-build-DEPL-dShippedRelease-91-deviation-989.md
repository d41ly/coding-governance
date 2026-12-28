# DEPL-dShippedRelease-91 deviation 989 — a halted environment keeps its own line until the owner resumes it

**Serves:** deviation DEPL-dShippedRelease-91

- **Departs from:** `DEPL-dShippedRelease-91@rev-5` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** A tick with nothing to pick because of a stop prints nothing, stopped at the commit, and the outcome.
- **After:** It does for a verified, held, rolled-forward, rolled-back or unverified stop, and for a halted one once the owner answered resume. Until then the tick prints skip, halted at the commit, and no owner answered resume, as it did. help/release.md gives both lines and what each waits for.
- **Cause:** builder discovery
- **Reason:** A halt waits for an answer and not for a landing, so the line of the other stops would send its reader to the wrong act. DEPL-dShippedRelease-15 gave the halt that line and DEPL-dShippedRelease-86 reads it.
- **Evidence:** `tools/integrations/release.py#run_release_pick`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-91
- **Made-by:** lease-dShippedRelease
- **Origin:** written
