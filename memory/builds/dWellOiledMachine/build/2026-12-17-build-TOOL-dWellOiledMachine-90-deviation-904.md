# TOOL-dWellOiledMachine-90 deviation 904 — five paths the build needed that Files touched did not list

**Serves:** deviation TOOL-dWellOiledMachine-90

- **Departs from:** `TOOL-dWellOiledMachine-90@rev-9 [§4 Files touched]`
- **Hand-off:** spec-to-code
- **Before:** Files touched lists `tools/govkit/registry.toml`, `skills/session-kickoff/manifest-check.sh`, `tools/runtime/stall-recorder.js` and the three workflow scripts. It does not list `tools/gate-legs.json`, `tools/runtime/witnesses.toml`, `tools/runtime/stall-recorder.fragment.json`, `tools/runtime/returns-block.js` or `memory/guides/SESSION-KICKOFF.md`.
- **After:** the pass declared those five paths with `--dispatch --writes` and wrote them. `tools/gate-legs.json` is the manifest `leg_factory.py --write` renders from S35's registry row. The witness record in `witnesses.toml` and `stall-recorder.fragment.json` still named the retired `stall.<slug>.log`, the sidecar S41 retires. `tools/runtime/returns-block.js` is the canonical copy of the byte-identical `gov_returns_js` block, which holds S17's label join. `memory/guides/SESSION-KICKOFF.md` carries the kickoff manifest's `last-audit` stamp, which the pre-commit ratchet (check 5) asks to be re-stamped in the same commit, because both `tools/gate-legs.json` and `manifest-check.sh` are watched files.
- **Cause:** builder discovery
- **Reason:** S35 names the `leg_factory.py --write` render, and S41's AC7 grep matched the two witness rows. A change to any copy of the `gov_returns_js` block has to be made in all of them, and a commit touching a watched file has to carry the re-stamp.
- **Evidence:** the RUN.md dispatch rows of 2026-12-17 for TOOL-dWellOiledMachine-90, and `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-90-acceptance-ledger.md`.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-90, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
