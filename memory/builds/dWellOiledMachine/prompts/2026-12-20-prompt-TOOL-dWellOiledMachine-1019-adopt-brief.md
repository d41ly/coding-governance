**Serves:** journal TOOL-dWellOiledMachine-1019
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1019 — the two upgrade steps that stop this build's own landing

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

`push-main.sh --prepare` runs `govkit.py update` over gov's own tree before it lands. Run on 2026-12-20 over this build's merge,
two steps stop it. In a clone with one worktree every other step of the walk held.

### Items

1. Write spec 1019: order 107, Tier-2, base the HEAD you read, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with the
   `**Derived:**` line its siblings carry. Both causes are found, so keep it as short as the template lets it be.
2. `cmd_u2_witness` in `tools/govkit/steps/unattended_dissolve.py`, the witness of `runtime/resume-tick-to-runtime`, runs both
   ticks over the target itself, each bounded by `TICK_BOUND_S`. A tick walks every worktree of the target and every run
   record in each, so on a node with many worktrees it can never end inside the bound, and the witness can never hold. It has
   only to show that the forwarder reaches the runtime kit's tick. So it runs the two ticks over a scratch repository it
   writes and removes, the scripts still the target's, with one run record in it, so equal output is never two empty ones.
3. The same `run_tick` outlives its bound: on expiry `subprocess.run` kills the outer Git-Bash shell alone, then waits on the
   pipe the inner shell holds. It was still waiting 27 minutes (PINNED 2026-12-20) after a bound of two. The bound has to end
   everything the tick started and return. `tools/lib/run_tree_kill.py` is the canonical tree kill and says what its copies
   owe the parity table; its docstring names the MSYS descendant a kill can miss, and why output goes to a file.
   Say whether the same module's other bounded calls can hang the same way, and leave them alone where they cannot.
4. `cmd_witness` in `tools/govkit/steps/spawn_guard_pack.py`, the witness of `agent-cap/spawn-guard-to-roles-pack`, reads
   `.claude/settings.json` alone. This build wires every hook behind one dispatcher whose rows are in `.claude/hook-packs.json`,
   and the spawn guard is a row there at `PreToolUse` `Workflow|Agent`, so the witness reads a wired guard as missing and the
   receipt's `applied` row as false. It reads the pack table too, the event and matcher still held to. `read_commands` in the
   sibling step reads both files and is the seam to follow.
5. Read the same step's `cmd_up` against a target still wiring `agent-cap.js` whose `settings-merge.py` is this tree's, which may
   write the pack table and not the settings file. State what its before-image covers and what its down restores, by running
   it over a scratch target. Where the pack table is written and not imaged, the spec repairs it; where it is not, say so.
6. List in Files touched every file the repair writes, `tools/govkit/selftest.py` included where an arm is added.

### Acceptance

- Spec 1019 is written with status SPECCED, and names for each item the cause, the fix and a direct command that observes it
  without running the govkit selftest.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no self-test suite runs.

### Non-goals

- The time one resume tick takes, which main has too and TOOL-dWellOiledMachine-1020 records.
- The steps' ids, their rows in the kit descriptors and their order.
- No edit to `tools/` or `.governance/` in this pass.

### Limitations

Write only spec 1019 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-20. Open no table row and no bullet of it
with an ask id of another build. Pin every figure on its line. Do not commit: the main loop commits it with its records.
Run no `govkit.py update` and no step over this checkout: a scratch target only, and never the `node_salt` step, which
writes the machine's credential store.

### Reuse

Spec 1016 for the form. `unattended_dissolve.py`'s own `write_record` and `write_fixture` for a scratch repository.
