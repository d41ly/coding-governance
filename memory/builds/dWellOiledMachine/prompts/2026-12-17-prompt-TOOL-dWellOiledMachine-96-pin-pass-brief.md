**Serves:** journal TOOL-dWellOiledMachine-96
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: the amendment tree's pin pass — every bare line cite and unpinned figure the spec waves left in the open specs is pinned

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 94's pass legs, run over `24b57d475..25001f26b`, read RED on two whole-tree legs, and the share of each that remains after the main loop's widen commit sits in the open specs the amendment-tree waves wrote. The positional leg reports 22 bare line cites (a path, a colon and a line number), and the writing-practice leg's pinned-facts check reports 5 unpinned figures. A bare line cite goes stale as the file moves, and the leg refuses one in a spec still to be built. These specs are open, so each cite is restated in a stable form and each figure is pinned, never widened. (DERIVED from the pass legs' log and the positional check after the widen commit)

### Items

1. Restate each bare line cite below as `path#symbol` where a symbol owns the line. Use a blob-pinned line, `python tools/playbook/positional.py pin <spec>`, only where no symbol does. Read the code at HEAD to choose:
   - spec 96: `design_lib.py` at line 579, `design_lib.py` at line 685, `gen_build_index.py` at line 548, `lib-unattended.sh` at line 1186
   - spec 97: `lib-unattended.sh` at line 1186
   - spec 98: `tools/unattended/lib-unattended.sh` at line 1149
   - spec 101: `routed_commits.py` at line 387
   - spec 103: `tools/memory-tree/design_lib.py` at line 685
   - spec 104: `routed_commits.py` at line 387
   - spec 106: `tools/check-spec-tokens.py` at line 951, `tools/memory-tree/design_lib.py` at line 620, `tools/runtime/stall-recorder.test.sh` at line 330
   - spec 107: `routed_commits.py` at line 387
   - spec 108: `govkit.py` at line 1200, `measure_legs.py` at line 2682, `tools/govkit/upgrade_steps.py` at line 532, `tools/run-gates/measure_legs.py` at line 3051
   - spec 115: `lib-unattended.sh` at line 1149, `tools/govkit/govkit.py` at line 1200, `tools/lib/resolve_bash.py` at line 15
   - spec 120: `tools/check-spec-tokens.py` at line 1104, `tools/check-spec-tokens.py` at line 1560
2. Pin each unpinned figure on its own line with an id, a cite in stable form, `PINNED <date>` or `DERIVED`: spec 97 `4 records`; spec 98 `04 s`, `9 lines` and `95 calls`; spec 99 `5 lines`. (DERIVED)
3. Change no meaning. A cite that no longer points at the code its sentence describes is corrected by M3, with the F-entry where the spec format puts resolved forks.
4. Leave every rev and every status word as it is. This pass is mechanical, so no §9 line is owed.

### Acceptance

- `python tools/playbook/positional.py check` lists no `unlisted` row in any spec named above.
- `python tools/playbook/writing_practice.py check pinned-facts` reads green.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The positional check, the pinned-facts check, the spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec (P19), and no edit to `memory/project/positional-refs.txt` or `memory/project/unpinned-facts.txt`.
- No edit to `tools/`.

### Limitations

Write only specs 96, 97, 98, 99, 101, 103, 104, 106, 107, 108, 115 and 120. Do not commit: the main loop commits the pass with its records.

### Reuse

`tools/playbook/positional.py#run_pin` is the tool's own pin. Specs already pinned in this build, such as spec 81 rev-6, show the cite forms the leg accepts.
