**Serves:** journal TOOL-dWellOiledMachine-1016
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 1016 rev-2 — the toolchain check that refuses the kit declaring the floor

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec 1016 rev-1 met a sixth red of this build's own and put it out of scope as another line. It joins the unit, as rev-2.

### Items

1. Add one scope item, S7, to spec 1016 and leave S1 to S6 as they stand. `python tools/runtime/conformance.py
   --check-toolchain` exits 1 on the tree, so the check `36 AC9 --check-toolchain over the tree exits 0` in
   `tools/runtime/selftest.py` fails. `check_toolchain` reads a kit as declaring node only where its `toolchain` key is a
   list that holds `node`. The runtime kit holds the floor, so its `toolchain` is the table `[toolchain] node = "22"`, and
   TOML lets one key be a list or a table and never both. Unit 28 then moved hook fragments that node runs into that kit.
2. The fix: in `check_toolchain`, the kit that holds the floor table declares node by that table, so its fragments are not
   refused. A kit holding the floor and shipping no fragment is not refused either, since the planted tool root of the
   suite's own arm is one. A kit with neither form is still refused, named. The comment in `tools/runtime/kit.toml` and
   the line on this check in `help/runtime.md` say so where they now say otherwise.
3. One arm in `tools/runtime/selftest.py`, beside the two it extends: a planted runtime kit with the floor table and a node
   fragment is not refused.
4. Correct AC7's note, whose command exits 0 once S7 lands. Update section 4's files, sections 6 and 7, and the log.

### Acceptance

- Spec 1016 reads rev-2, SPECCED, with S7 and a criterion whose command is the toolchain check itself.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no self-test suite runs.

### Non-goals

- No change to S1 to S6, and no edit to `tools/`, `help/` or `.governance/` in this pass.
- No new key in any kit descriptor.

### Limitations

Write only spec 1016. Pin every figure on its line. Do not commit: the main loop commits it with its records.

### Reuse

The `declared` list `check_toolchain` already builds, and the two `36 AC9` arms of the runtime suite.
