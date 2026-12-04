**Serves:** journal TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-962
**Caused-by:** TOOL-dWellOiledMachine-962

# Brief: dWellOiledMachine's build run folds the 2026-12-04 spec writers' hand-offs into the specs they name

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Two 2026-12-04 spec passes (briefs `2026-12-04-prompt-TOOL-dWellOiledMachine-32-rung-sweep-brief` and
`2026-12-04-prompt-TOOL-dWellOiledMachine-962-amend-brief`, committed at `c7ac65f4e`) returned three hand-offs to the
main loop that touch specs outside their own scope. Each is owed a disposition the close can see. Fold each into the
spec it names, so every spec of this batch grades READY with no hand-off left in prose.

### Items

Revise these specs, and no other, each under `memory/builds/dWellOiledMachine/spec/`: TOOL-dWellOiledMachine-19, -30,
-35, -63 and -962.

1. **19 and 30 consume 962.** Unit 962 now builds the shape-run kind's act form, which 19 S6 and 30 S5 read. Each
   still names it in §3 as `consumes-from external` (ask TOOL-dTotalRecall-105). Change that edge to `consumes-from`
   `TOOL-dWellOiledMachine-962`, and in 962's §3 add the matching `hands-off` edges to 19 and 30, replacing the
   prose naming them, so the §3 edge join matches both ends.
2. **35's native rows.** Its `[[native]]` rows name patterns or resolvers such as `act:ACT_RE`,
   `handoff:SESSION_ID_RE` and `session_node:resolve_*`. `tools/playbook/edge_grammar.py#read_native_classes`
   imports a pattern's module with only memory-tree on `sys.path`, and calls a function resolver with
   `DESIGN_VIEW`, so a module outside memory-tree raises `EdgeError` and every edge check refuses. Spec 27 rev-5
   met the same defect (its F6) and resolved it to a memory-tree-owned pattern and resolver; read it. Fix each row
   of 35 the same way, choosing by M3, and add an acceptance observation that `edge_grammar.py --native-classes`
   prints its rows.
3. **63 reuses 32's session reader.** Spec 32 rev-8 adds S12, a node-writer arm with `read_run_session`, the
   hosted run's session read from its `RUN.md` with a host check. Unit 63's `read_node_writer` reads the same fact.
   Have 63 read it through 32's `read_run_session` rather than a second `RUN.md` reader in the same kit, and add the
   `consumes-from` `TOOL-dWellOiledMachine-32` edge (and 32's matching `hands-off` only if 32's §3 needs it for the
   join; 32 is otherwise out of scope). Confirm the order: 32 builds before 63.
4. Resolve any fork by M3 and the README's rungs; a rung 5 or 6 choice cites its ruling (ER:240, ER:388, ER:328) and
   carries `widens:` and `relaxes:`. Nothing parks. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`,
   `**Retired:**` and `**Deferred:**` line and every quoted clause token byte-identical.
5. Bump `rev-<n>` once per revised spec and add one revision-log line in its existing form, naming this brief
   `2026-12-04-prompt-TOOL-dWellOiledMachine-19-handoff-brief`.
6. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>` on each, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades all five READY; the token checker and
hygiene check 12 print no hit for any; no revised spec hands a discovery to the main loop in prose.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12 per spec. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No spec beyond the five, save 32's §3 edge if the join needs it. No fork the owner resolved is re-opened; no
status word moves; no unit is added or retired. No park.

### Limitations

Write only those spec files. Commit nothing: the main loop commits the pass.

### Reuse

Spec 27 rev-5's F6 is the precedent for item 2; spec 32 rev-8's S12 is the seam for item 3.
