**Serves:** journal TOOL-dWellOiledMachine-968
**Caused-by:** TOOL-dWellOiledMachine-968

# Brief: unit 968's second hand-back — a sentence over the cap is cut at a clause boundary, measured over all six harness scripts

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 968's second pass (workflow run `wf_dbc57048-656`, 2026-12-18) handed back without a commit, against spec 968
rev-2. Rev-2's R4 cuts a fixed line over the cap only at a sentence boundary, and hands back on a sentence over the
cap. The synthesis prompt's RUN INTEGRITY counts line is one sentence, joined by `;` and `,`. It measures 708 bytes
with one-digit values, 790 bytes under `fixJudge: 'class'`, and about 894 bytes with `{name}` placeholders. Its fixed
run alone is over 600 bytes. §4 Evidence pins the longest sentence at 551 bytes, and this line was missed.

The builder's probes are saved in the scratchpad. `C:/Temp/claude/s/555623870651/scratchpad/trace.js` renders a
harness the way its suite does, `C:/Temp/claude/s/555623870651/scratchpad/sent.js` reports each sentence over the
cap, and `C:/Temp/claude/s/555623870651/scratchpad/base-trace.txt` is the trace at HEAD.

The main loop decided the fork by BUILD-METHOD M3 on 2026-12-18. A sentence over R4's cap is cut at its last clause
boundary, a `; ` outside a code span, that keeps each part within the cap. The cut puts a line break in that space's
place and changes no word. R7 and AC5 admit it beside the sentence-boundary cut, and §5 counts it. Rewording the line
is excluded by §3, and raising `#BUDGET_BYTES` needs the owner.

### Items

1. Revise R4 to the decision above. Where a sentence has no `; ` that brings each part within the cap, the next cut
   is the last `, ` outside a code span. Correct §4 Evidence's pinned longest-sentence figure, and name the RUN
   INTEGRITY line.
2. Measure before you return. Run the builder's probes, or your own probe built the same way, over every harness
   script specs 968 to 973 migrate. Report each fixed line over the cap and the cut the revised R4 gives it. A line
   the revised rule still cannot cut is named in §4 with its own rule. Pin each figure with its date.
3. Fold the three smaller findings of the hand-back:
   - **(a)** The spec's status stays as the main loop sets it.
   - **(b)** `tools/playbook/instruction_units.py#check_one_fact` reds two active units with identical text. R9's
     host-line copies, and parts R4 shares across branch sections, are one unit scoped to several sections, placed
     by `tools/playbook/instruction_units.py#derive_unit_selection`'s file order. State that rule.
   - **(c)** `tools/workflows/messages.json` takes no harness key, because the messages scope writes harness sections
     only into the script's region. Drop it from Files touched, and from every sibling spec that lists it for the
     same reason.
4. Align specs 969 to 973 where they restate R4, R7 or AC5's allowed changes, or list `messages.json` for a harness
   key. Each aligned spec gets one rev bump and one §9 line.

### Acceptance

- No fixed line in any script specs 968 to 973 migrate is left over the cap without a cut the rules give it, as
  your probe reports.
- Spec 968 holds no rule that contradicts another rule or a criterion.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`
  each exit 0 on every spec written.

### Gates

The spec-token checker and hygiene check 12 over every spec written. No code is written, and no suite runs.

### Non-goals

- No change to spec 21's renderer, to `#BUDGET_BYTES`, or to any CLOSED spec (P19).
- No edit to `tools/`.
- No prompt reworded. The cuts change line breaks only.

### Limitations

Write only specs 968 to 973 under `memory/builds/dWellOiledMachine/spec/`, and leave each status word as you find it.
Probes and their output go under `C:/Temp/claude/s/555623870651/scratchpad/`. Do not commit: the main loop commits the
specs with their records.

### Reuse

The builder's `trace.js` and `sent.js` probes. `tools/playbook/instruction_units.py#check_statement`,
`#BUDGET_BYTES`, `#check_one_fact` and `#derive_unit_selection` grade and place a unit.
