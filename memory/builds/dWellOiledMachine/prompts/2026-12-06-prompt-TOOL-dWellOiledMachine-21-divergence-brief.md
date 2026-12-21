**Serves:** journal TOOL-dWellOiledMachine-21
**Caused-by:** TOOL-dWellOiledMachine-21

# Brief: dWellOiledMachine's build run settles the four points unit 21's builder handed back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The builder's pass on spec 21 rev-4 (run `wf_827b6697-008`, base `66d8dc40e`) wrote nothing and handed back four
points the spec cannot be built past. The main loop decides each one under
`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, by `principle.p18`, as the decisions
under Items state. Revise spec 21 so each decision is its design, and so a builder builds it from the spec's own
text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-21.md`.

1. The expander, S2 and S4. `tools/playbook/render_playbook.py#render_unit_slots` always composes the repository
   overlay, and `tools/playbook/instruction_units.py#derive_unit_selection` adds every unit scoped `reader.every`, so
   a `message.<key>` section rendered through it carries this repository's adopter rules. Decision: the `messages`
   scope selects only the owning kit's units scoped `message.<key>`, with no overlay and no `reader.every` unit. Read
   the two functions, name the smallest seam that renders that selection by `path#symbol`, and add the file it
   changes to Files touched. Composing the overlay is rejected: it bakes one repository's rules into the tables a
   kit ships, and it pushes the route context toward its cap.
2. The `[[target]]` row, S4. `tools/playbook/instruction_units.py#check_renderers` reds the render gate for a row
   whose path is not an instruction file or whose renderer is not in `RENDERERS`. Decision: S4 adds no
   `[[target]]` row, and the `messages.json` tables and the harness `PROMPTS` regions stay outside
   `INSTRUCTION_PATHSPECS`. Name the check that reds when a render is stale, from what the `messages` scope already
   offers, and drop `tools/playbook/renderers.toml` from Files touched if nothing else writes it. Widening
   `INSTRUCTION_PATHSPECS` and `RENDERERS` is rejected: it changes what every caller of the instruction-file list
   reads.
3. The harness keys, S1, S6 and AC6. Agent labels are built at run time and fall outside the tag grammar, and one
   `runWithRetries` serves several prompts. Decision: a harness key is `harness.<script>.<stage>`, where `<stage>`
   is a literal written at the call site and spelled in the tag grammar, never derived from a run-time label; a
   shared helper takes the key from its caller, so each prompt text has one key. List the keys in S1 from the
   sites §4 counts. Restate AC6 so it counts keys against prompt texts, with a pattern that the inline definition
   does not match.
4. S5 against §8 F4. Decision: S5 gives way to F4's option (a). One module, `tools/hooks/render-message.js`, is
   the only copy; gate-guard and stop-guard load it through `resolveKitDir`, as spawn-guard and spec-audit-optin
   do. Drop `tools/unattended/render-message.js` from Files touched and §4. In S3, set the unit field `level` that
   `tools/playbook/instruction_units.py#UNIT_REQUIRED` requires, and give the message units' tag form.
5. Write the four decisions into section 8 as RESOLVED forks, in the form spec 14's F5 uses, each naming its
   options, the pick and `principle.p18`. Re-derive Files touched and section 7's leg line from what changed:
   each leg whose guard a path in Files touched trips, and no other change on that line.
6. Bump `rev-4` to `rev-5` once, leave the status word `INPROGRESS`, and add one revision-log line in the log's
   form naming the sections moved, the run `wf_827b6697-008` and this brief by its file stem.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 21 reads rev-5. S4 names an expander that selects only `message.<key>` units, and adds no `[[target]]` row.
S1 lists fixed harness keys, and AC6 counts them without matching the definition. S5 ships one module, loaded
through `resolveKitDir`. S3's units carry `level`. Section 8 holds the four decisions as RESOLVED forks. Files
touched names every path the change writes and none it does not. Both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec, spec 31 included. No status word moved, no unit added, retired or superseded. No change to
the slot-line grammar, the refusal fields unit 31 owns, or the set of instruction files.

### Limitations

Write only spec 21. Commit nothing: the main loop commits, then dispatches unit 21 again.

### Reuse

Spec 21 rev-4's own F4, the form these decisions take; spec 14 rev-7's F5; the builder's hand-back in run
`wf_827b6697-008`, whose four points this brief restates.
