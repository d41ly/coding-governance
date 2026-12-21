**Serves:** journal TOOL-dWellOiledMachine-34
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: revise spec TOOL-dWellOiledMachine-34 to rev-9 past its rev-8 builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 34's rev-8 builder (run wf_d22a7cd7-b51) probed every claim in the spec at HEAD `1e10cb667` and handed it
back before writing anything. The unit is DEFERRED again, and its `--rescope defer` row is in `RUN.md`. Every other
claim it probed held at HEAD. Three gaps sit in §2 S8 and §4, each caused by moving the health log to
`<git-common-dir>/runlog/health.log`:

1. `tools/process-monitor/tether.py#resolve_home` derives the repository's common dir from the folder that holds
   the health log, and tether's registry and sweeps log live under that home. Rev-8 lists tether.py as a caller
   that only appends. Once the log moves, those two files would silently move under `runlog/`.
   `tools/process-monitor/selftest.py` reads the sweeps log the same way.
2. `tools/runlog/selftest.py#test_kit_declarations` checks that `PRODUCER_FILES` holds exactly the four producers.
   Adding `health` turns the `runlog selftest` leg red. `tools/runtime/README.md` also states the count.
3. The `health-logs` row in `tools/memory-tree/record-kinds.toml` still names `<git-common-dir>/health.log` as its
   home, and `tools/memory-tree/HYGIENE.template.md` renders that row. The `runlog-journal` row already covers the
   new home.

### Items

1. Revise spec 34 to rev-9, keeping order 32. Fold all three gaps:
   - S8 names `tether.py#resolve_home` as a reader that is re-pointed to a common dir that does not depend on the
     log's folder, and names the process-monitor selftest's reader the same way. Files touched gains both files.
   - S8 states that the declaration case in `tools/runlog/selftest.py` gains `health`. Files touched gains that
     file and `tools/runtime/README.md`.
   - §4 Migration says whether the `health-logs` row is re-homed or narrowed, and Files touched gains
     `record-kinds.toml` and the render the hygiene kit derives from it.
2. Re-read every file the folds add at HEAD, and cite it in the format the spec format gives.
3. Keep rev-8's design: git-based reads and `build_run_model`'s filesystem reads. §7 gains any leg the added files
   trip.

### Acceptance

Spec 34 at rev-9, READY to build, with §8 holding no open fork that blocks a pass.
`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No redesign beyond the three folds.
