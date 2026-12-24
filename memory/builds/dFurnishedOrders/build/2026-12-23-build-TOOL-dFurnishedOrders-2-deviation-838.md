# TOOL-dFurnishedOrders-2 deviation 838 — prompts.batch is read where several units are named and by no other render

**Serves:** deviation TOOL-dFurnishedOrders-2

- **Departs from:** `TOOL-dFurnishedOrders-2@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S5 reads the key once per render, and with no policy kit prints one note line
- **After:** The key is read once in a render naming several units, and the note is a line of that render's refusal; a render naming one unit reads no key and prints no note
- **Cause:** builder discovery
- **Reason:** The key decides nothing for one unit, whose block is the same under either value and with no policy kit, so a read there would run a reader and print a note about nothing
- **Evidence:** `tools/roles/handoff.py#check_batch_bound`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-2
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
