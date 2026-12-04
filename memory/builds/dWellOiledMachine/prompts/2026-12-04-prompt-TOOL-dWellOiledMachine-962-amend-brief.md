**Serves:** journal TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-27
**Caused-by:** TOOL-dWellOiledMachine-19

# Brief: dWellOiledMachine's build run specs the AMEND unit for the shape-run kind's act form, and repairs spec 27's native row

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The 2026-12-04 fork sweep resolved TOOL-dWellOiledMachine-19 §8 F6 to (a): a unit of this build, added by M2's AMEND,
builds the shape-run kind's act form, consumed by TOOL-dWellOiledMachine-19 S6 and TOOL-dWellOiledMachine-30 S5. The
run minted it as TOOL-dWellOiledMachine-962 and scaffolded its spec. Author that spec so it grades READY, and repair
the one spec defect the sweep left in TOOL-dWellOiledMachine-27, so neither holds the build loop.

### Items

1. **TOOL-dWellOiledMachine-962**, `memory/builds/dWellOiledMachine/spec/2026-12-04-spec-TOOL-dWellOiledMachine-962.md`,
   tier 2: fill every `<fill: …>` slot. Its one mechanism is the act form of the shape-run record kind, to
   TOOL-dTotalRecall-105's accept line in `memory/builds/dTotalRecall/BACKLOG.md` with TOOL-dWellOiledMachine-19
   §8 F5's `Act` field: `gov_record.py new shape-run --act <act>` writes a record whose `Kind` is `act`, with
   `Workflow`, `Shape`, `Act` and the fields 19 S6 names, `Rerun` optional; `build_records.py#SHAPE_KINDS`, its
   required fields and the `record-kinds.toml` row admit it; `shape_run.py#check_shape_runs` grades it, seen red on
   an act form missing `Shape`. Read 19 S6 and §8 F2, F5, F6 and 30 S5 for what the two readers need, and the
   door's as-built `run_shape_run`, `SHAPE_KINDS` and `check_shape_runs` for the seam. Its §3 names 19 and 30 as
   the units that consume it, and it closes TOOL-dTotalRecall-105's need for this build. Resolve every fork by M3
   and the README's rungs; a rung 5 or 6 choice cites its ruling (ER:240, ER:388, ER:328) and carries `widens:` and
   `relaxes:`. Nothing parks.
2. **TOOL-dWellOiledMachine-27**, `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-27.md`:
   its `[[native]]` row names `pattern = "intake:KEY_RE"`, but `tools/playbook/edge_grammar.py#read_native_classes`
   imports a pattern's module with only memory-tree on `sys.path` (`ti.load_memory_tree()`), and the intake module
   is specced at `tools/runtime/intake.py`, so the read raises `EdgeError` and every edge check refuses. Choose by M3
   a pattern the reader resolves (for example a key pattern the memory-tree already owns, or one this unit places
   where the reader imports from), fold it into scope, files touched and acceptance, and add one acceptance
   observation that `edge_grammar.py --native-classes` prints the row. Bump `rev-<n>` once and add one
   revision-log line.
3. Name this brief, `2026-12-04-prompt-TOOL-dWellOiledMachine-962-amend-brief`, in each revision-log line.
4. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>` on both, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades TOOL-dWellOiledMachine-962 and
TOOL-dWellOiledMachine-27 READY; the token checker and hygiene check 12 print no hit for either.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12 per spec. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No spec beyond the two. No fork the owner resolved is re-opened; no status word moves; no other unit is
added or retired. No park.

### Limitations

Write only the two spec files. Commit nothing: the main loop commits the pass. Another writer is revising specs 32 and
48 at the same time: read them, never write them.

### Reuse

The door `tools/memory-tree/gov_record.py#run_shape_run`, `tools/memory-tree/build_records.py#SHAPE_KINDS` and
`tools/memory-tree/shape_run.py#check_shape_runs` are the seam 962 extends; 27's own reuse section names its seam.
