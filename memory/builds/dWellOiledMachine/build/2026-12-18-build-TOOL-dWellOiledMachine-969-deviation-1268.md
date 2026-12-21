# TOOL-dWellOiledMachine-969 deviation 1268 — GROUND and a typed stage's stamp open each text as a leading whole-line slot, and the ground handed on ends on a line break

**Serves:** deviation TOOL-dWellOiledMachine-969

- **Departs from:** TOOL-dWellOiledMachine-969@rev-4 [§2 S3, §4 "This script's texts"]
- **Hand-off:** spec-to-code
- **Before:** `#GROUND` and `#ROLE_STAMP` are fragments each text composes in-line at the start of its first line, and spec 968 R3 makes an in-line value `{name}` at its place with its slot line last; `#GROUND` stays the text handed on as `dispatch.args.ground`.
- **After:** Each of the five texts opens with a leading `{ground}` slot (spec 968 R11) holding the rendered `ground` section, joined on a line break to the `role-stamp` section where the stage is typed, so the host line is cut at that sentence boundary. `dispatch.args.ground` is the rendered `ground` section plus one line break, where the base text ended on a space.
- **Cause:** builder discovery
- **Reason:** `ground` holds values of its own, `{repo}`, `{slug}` and `{scratch}`, so placed in-line its value lines would split its host line (R7, F6), and R3's own echo would repeat the whole grounding text at each prompt's end. The ground now closes on its value lines, so a child appending its next sentence to it would join that sentence to the last value line; the line break keeps it a line of its own. Unit 968 placed its rubric and fix question the same way (its deviation 1265).
- **Evidence:** The AC5 probe classifies every changed line over 11 argument sets and 67 prompts as a value line, an R4-shaped cut or a code span, `bad 0`, and each returned ground holds `/tmp/s` (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-969, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
