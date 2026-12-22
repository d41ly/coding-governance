# TOOL-dWellOiledMachine-977 deviation 1620 — TOOL-dWellOiledMachine-977 added to the roster

**Serves:** deviation TOOL-dWellOiledMachine-977

- **Departs from:** dWellOiledMachine [roster]
- **Hand-off:** design-to-spec
- **Before:** the roster as the build's rescope rows before 2026-12-13T15:45:37Z left it, without `TOOL-dWellOiledMachine-977`.
- **After:** the roster also carries `TOOL-dWellOiledMachine-977`, whose spec is titled: TOOL-dWellOiledMachine-977 — unit 21's tag-index loader fix: `load_extractors` registers an extractor module before it runs it.
- **Cause:** builder discovery
- **Reason:** the rescope row gives it: adopted discovery (doc.build-method#m10-if-the-run-is-unattended): unit 21 added tools/playbook/instruction_units.py as a tag_index extractor, and tag_index.py load_extractors runs exec_module without registering the module in sys.modules, so gov_record.py find and show crash; the write gate refuses a fix pass on CLOSED unit 21's files (run wf_bbafaff2-d0c), so a new unit carries the one-line loader fix
- **Evidence:** the rescope add row of `TOOL-dWellOiledMachine-977` in `memory/builds/dWellOiledMachine/RUN.md`, and its spec `memory/builds/dWellOiledMachine/spec/2026-12-13-spec-TOOL-dWellOiledMachine-977.md`.
- **Risk:** additive
- **Approver:** author, the run's main loop, which wrote the rescope row, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** new unit TOOL-dWellOiledMachine-977
- **Caused-by:** TOOL-dWellOiledMachine-62
