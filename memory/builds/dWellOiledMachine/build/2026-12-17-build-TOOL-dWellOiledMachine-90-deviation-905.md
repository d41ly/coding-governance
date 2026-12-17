# TOOL-dWellOiledMachine-90 deviation 905 — six scope items whose premise HEAD no longer holds

**Serves:** deviation TOOL-dWellOiledMachine-90

- **Departs from:** `TOOL-dWellOiledMachine-90@rev-9 [§2 S6 S21 S34 S48 S51 S53 S54]`
- **Hand-off:** spec-to-code
- **Before:** S6 adds a synthetic prompt-submit log under `tools/runtime/fixtures/conformance/claude-code-2.1.292/`. S21, S34 and S53 re-point suite reads of `health.log` to `journal.py read --producer health`. S48 moves the pack table to `<target root>/.claude/hook-packs.json`. S51 refuses a landing whose trusted hooks copy is absent. S54 spawns `procmon-hook.js`'s Python through `pyrun.sh`.
- **After:** none of these is built. S6: the record directory is now `claude-code-2.1.332`, a `synthetic` record whose `main` holds no hook log. A log added there would also turn `hook-events` from unmeasured to a measured `no`, and `tools/runtime/kit.toml` names each fixture file. S21, S34 and S53: `health.log` is not retired. It is the journal's `health` producer file (`tools/runtime/journal.py@1c97be0a:90`, `<common>/runlog/health.log`), which `reap.resolve_health_log` also resolves, and the `os.path.join(tmp, "health.log")` sites test the writer itself. S48: `settings-merge.py`'s own self-test wires two settings files with a table beside each (`tools/settings-merge.py@d277f0e7:1091-1093`), and TOOL-dWellOiledMachine-94 S17 re-specifies S48. S51: `derive_abs_dir` already returns 1 on a missing directory, and two missing directories never compare equal. Refusing an absent trusted copy contradicts the lander's rollout rule, `hooks-path — no trusted copy yet`, under which the landing goes on. S54: `tools/runtime/pyrun.sh` runs only a script beside it, so it cannot launch `process-monitor`'s `tether.py` or `reap.py`, and TOOL-dWellOiledMachine-94 S20 re-specifies S54.
- **Cause:** builder discovery
- **Reason:** each item's design reads code that later units moved or that never held. Building it as written would fail its own criterion or break a shipped rule. A builder edits no spec, so these go to a spec revision or a new unit.
- **Evidence:** the paths and lines cited above at base 4ccedd059, and the acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-90-acceptance-ledger.md`.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-90, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
