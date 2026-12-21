# TOOL-dWellOiledMachine-48 deviation 1655 — TOOL-dWellOiledMachine-48's §8 F8 mark joined to a record

**Serves:** deviation TOOL-dWellOiledMachine-48

- **Departs from:** `TOOL-dWellOiledMachine-48@rev-5` [§8 F8]
- **Hand-off:** spec-revised
- **Before:** the mailbox reads `project` as a build's slug, and an acked or expired question takes no answer.
- **After:** `project` is read as the recipient word first, and an acked or expired question still takes an answer.
- **Cause:** design defect
- **Reason:** an item posted to the whole project had no reader, since the word matched the slug shape before the recipient test.
- **Evidence:** the `Decided:` trailer of c7ac65f4e and spec 48's §8 F8.
- **Risk:** additive
- **Approver:** author, the run's main loop, which wrote the choice and this record, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Surface:** read_mailbox reads the recipient word `project` before the slug shape, and write_mail_answer answers an acked or expired question
- **Caused-by:** TOOL-dWellOiledMachine-62
