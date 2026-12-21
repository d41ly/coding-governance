**Serves:** journal TOOL-dWellOiledMachine-7
**Caused-by:** TOOL-dWellOiledMachine-7

# Brief: each refuse pack ships its own refusal rows, so spec 7 and spec 43 absorb unit 66 and spec 66 retires

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 7's builder handed rev-7 back before writing anything (run wf_2a3080b8-cbd, base `880a5a19f`). §2 S5 ships
`tools/runtime/act-binding.fragment.json` and `act-binding-early.fragment.json` with class `refuse` and no
`refusal` rows, "until TOOL-dWellOiledMachine-66 gives both packs `refusal` rows". Unit 31 is CLOSED, and its
`tools/settings-merge.py#check_refusal_fields`, called by `load_fragment`, refuses any refuse-class fragment
without a non-empty `refusal` list. The builder ran `load_fragment` on the S5 fragment in scratch and saw that
refusal. So the packs cannot ship first and gain their rows later. Spec 43 S2 has the same flaw: it declares
`tools/runtime/inflight-admit.fragment.json` as class `refuse` and leaves its row to unit 66 (order 37, after 43
at 36), so its builder would hand back the same way. By `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, the reading that keeps every unit's
design is that each refuse pack ships with its own rows and rule lines in the unit that creates it. That leaves
unit 66 with nothing to build.

### Items

1. Revise spec TOOL-dWellOiledMachine-7 to rev-8.
   - S5 gives both act-binding fragments the `refusal` list of spec 66's S1 table, verbatim in rule, actor and
     remedy: `no-binding`, `stale-epoch`, `unnamed-call`, `agent-call`, `shell-allow`, `write-tool`.
   - S4 ends each deny `act-binding.js` emits with `rule — <rule>`, the rule of that table for the case that
     answered, and keeps the first line `BLOCKED by act-binding: <rule> · <act> · <what differs>`. This is spec
     66's S2.
   - Drop the S5 sentences that read an unruled deny as a failed pack. With the rows declared,
     `dispatch.js#resolveRefusal` reads each pack's own deny, so the PermissionRequest pack's deny is no longer
     `BLOCKED by dispatch`, and the early twin's is no longer journaled as a hook failure.
   - Reword AC4 and AC6 to match, and fold in spec 66's AC1 (registration through
     `python <prefix>/settings-merge.py --resolve-pack`, which exits 0 and prints the rules) and AC2 (the
     `refusal — act-binding · rule <rule> · actor <actor>` line through `dispatch.js`), restricted to the two
     act-binding packs.
   - Replace the `hands-off` edge to TOOL-dWellOiledMachine-66 with one to TOOL-dWellOiledMachine-49 for the four
     `self` rows, each owed a `remedy-call` once 49 S7 requires one. That is the edge spec 66 declared.
   - §7 names every leg the new rows and rule lines trip, including the `check-wiring self-test` leg.
2. Revise spec TOOL-dWellOiledMachine-43 to its next rev.
   - S2's `inflight-admit.fragment.json` carries the one-row `refusal` list of spec 66's S3: `held-past-hold`, actor
     `driver`, remedy "the admission queue takes the call over and re-asks once a slot frees".
   - `inflight.py admit` ends its deny past the hold with `rule — held-past-hold`.
   - Fold in spec 66's AC1 (for this pack) and AC3.
   - Replace its `hands-off` edge to unit 66 with nothing, or with unit 49 if a `self` row results. None does: the
     row's actor is `driver`.
3. Retire spec TOOL-dWellOiledMachine-66: status `WONTDO`, with successor TOOL-dWellOiledMachine-7 in the tail as
   TEMPLATE-SPEC requires, and a §9 line citing this brief.
   - Every spec that names unit 66 in an edge is re-pointed to 7 or 43, whichever now builds what it consumes. The
     driver records the roster change with `--rescope --act supersede --item TOOL-dWellOiledMachine-66 --successor
     TOOL-dWellOiledMachine-7`.
   - A CLOSED spec is frozen. A CLOSED spec that names unit 66 keeps its text, and the §9 line of spec 7 says so.
4. Record each revision in its spec's §9, citing this brief and the builder's run.

### Acceptance

- Spec 7 reads rev-8, spec 43 reads its next rev, and spec 66 reads `WONTDO` naming TOOL-dWellOiledMachine-7.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on each, and so does
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`.
- No live spec keeps an edge to unit 66.

### Gates

The spec-token checker and hygiene check 12 over each spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to the deny cases themselves, to the epoch check, or to unit 43's hold.
- Spec 7 and spec 43 keep their orders, 33 and 36.

### Limitations

Write only the specs this brief names, the specs whose edges name unit 66, and the shared renders
`gen_build_index.py --write` produces. Specs 7 and 43 stay DEFERRED. Spec 7's rescope defer row is the hand-back,
and the driver re-dispatches it.

### Reuse

Spec 66's own S1 to S3 tables and criteria, moved as written; `tools/settings-merge.py#check_refusal_fields` as
the contract; `dispatch.js#resolveRefusal` as the reader.
