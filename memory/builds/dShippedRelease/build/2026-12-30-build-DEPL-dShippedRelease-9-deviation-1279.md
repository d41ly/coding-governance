# DEPL-dShippedRelease-9 deviation 1279 — the write keeps the file's bytes and gives the region its marker's own line ending

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [2 S1, 4 The flow]
- **Hand-off:** spec-to-code
- **Before:** One write with a line feed for each new line.
- **After:** The file is read and written as bytes, and each line of the region takes the ending of the open marker's line. The check leaves one trailing carriage return of a line aside.
- **Cause:** builder discovery
- **Reason:** A checkout of this file holds CRLF on this node, and a text-mode write would move every byte outside the pair. DEPL-dShippedRelease-78 S33 asks for the same, so it has nothing left to build here.
- **Evidence:** tools/playbook/render_playbook.py#write_runbook_order
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
