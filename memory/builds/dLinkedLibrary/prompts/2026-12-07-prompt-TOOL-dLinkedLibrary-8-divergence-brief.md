**Serves:** journal TOOL-dLinkedLibrary-8
**Caused-by:** TOOL-dLinkedLibrary-8

# Divergence brief — TOOL-dLinkedLibrary-8, its builder's four findings at `8475bfb99`

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> speed this build up by: Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe. Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md` (rev-7) to rev-8, so its builder
can build it at the run branch's head. The builder, workflow run `wf_c3c37f19-6ca`, checked rev-7 against `8475bfb99`
and stopped before any edit. It found two statements that cannot be built as written and two design points left open.
It also found that every other precondition the spec cites holds at that head.

### Items

- **R1 — the decisions item's probe outcome.** `tools/loop/loop_lib.py#check_probe_outcomes` (TOOL-dPlacedRequest-7
  S8) refuses a role item outside `item.probe.` that lacks the outcome `probe` routed to
  `tools/loop/loop_lib.py#PROBE_STAND_IN`. `item.adopt.decisions` is a role item, so it gains `probe` routed there, in
  section 4 "The items", in S9 and in AC10.
- **R2 — the ruling's closed set.** `tools/memory-tree/build_records.py#read_record` compares a closed value exactly,
  so a parameterised `amend <tag>` can never be a member. The `ruling` row's `closed` holds this unit's own literal
  words alone: `import`, `translate`, `alongside` and `retire`, then `ratified` and `declined`. The
  instruction-paragraph rulings (`unit`, `amend <tag>`, `drop`) are TOOL-dLinkedLibrary-23's to add with the reader
  that holds them. Restate this as a hands-off edge to that unit and drop the set from section 4 "The kinds".
- **R3 — where the below-floor round count lives.** Settle it as section 8 F8, `RESOLVED (agent, 2026-12-07,
  delegated):` (a), with `options: (a) the build's budget > (b) a round flag · pick: (a) the build's budget ·
  admitted-by: principle.p18`. Under (a), each below-floor `--rate` draws one `re-dispatch` on the adoption build's
  budget through `tools/loop/budget.py` `draw`, the cause section 4 already names for `item.adopt.decisions`.
  `tools/loop/budget.py#count_returns` already answers the draws naming an item and whether they passed
  `flow.route-backs`, but no verb of `tools/loop/budget.py#main` prints it. So this unit adds a `count --build <slug>
  --item <tag>` verb over it, printing `<n> converging|non-converging`, and `tools/loop/budget.py` joins Files
  touched. `adopt_program.py` runs both verbs as subprocesses found by `resolve_kit_dir`, since no kit imports a
  sibling. `flow.route-backs` is then read by `count_returns`, not by S6: S10 says so. Against (b): a caller-typed
  `--round` is a count the caller could lie about. S6, S10 and AC4 say this.
- **R4 — the `at-adoption` trace and the dossier landing.** Settle it as section 8 F9, marked as R3's is, with
  `options: (a) a brief record through the door > (b) a marker file`, the pick (a). Under (a), a run under
  `at-adoption` or `on-ask` writes its brief through the door as a `research` record. The record is named
  `<date>-build-<unit id>-reconstruct-brief.md` and caused by the newest `census` record. A second `at-adoption` run
  finds it and exits 2 naming it. `adopt reconstruct --land <dossier file> --reconstructed-from <sha> --source
  <path>…` lands one returned dossier under the map's `features/` with the column-0 `**Origin:**` line S8 names. It
  refuses a dossier whose name already exists. Against (b): a marker file is an untyped record the door never sees.
  S8 and AC7 say this.
- **R5 — the untracked ledger homes.** Two `[[ledger]]` homes are untracked at `8475bfb99`:
  `memory/project/severity-unlabelled.txt` and `memory/project/live-rows.txt` (DERIVED, `git ls-files` at that head).
  The `ledger` sentinel's grade in S1 reads an untracked registered home as `unseeded` and prints it, never a
  refusal. Only a `leg` that names no leg of `tools/gate-legs.json` refuses, which is what AC9's exit 1 observes. S1
  and AC9 say this.
- Every bare `path:line` cite is re-spelled with a symbol or a section. Write no numeric fact without an id, a
  path#symbol, PINNED or DERIVED on its line. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the
  lander. List these items and this brief in the section 9 rev-8 line.

### Acceptance

- Unit 8 is at rev-8, `INPROGRESS`, and its section 9 rev-8 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-8` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. Nothing is built for unit 8 yet, and this revision builds nothing.
- Any spec but unit 8, TOOL-dLinkedLibrary-23 included: its edge names what it takes over, and its own spec moves
  when that unit is revised.
