# Spec brief — dFreeFlow: the shared design every unit's spec is written against

**Serves:** research TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4
**Caused-by:** TOOL-dFreeFlow-1

Read first: the build README and the prompt record `2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md`. Its
D1 to D7 are the definition of done, its T1 to T7 the testing criteria, its Non-goals the cut-line;
every spec carries the criteria it owns, verbatim in meaning, and no criterion twice. Write ONLY the
unit your handoff names.

## The flaw, in one paragraph each

**The hand-back.** `tools/roles/agents/gov-builder.agent.md` tells a builder to return without a
commit on ANY disagreement with its spec, and `tools/workflows/unattended-unit.js` turns a `why`
opening `DIVERGENCE:` into a spec-writer rev and a re-dispatch. The purpose is sound: no code may
silently depart from its spec, and a builder may not rewrite its spec. The cost is a full round for a
typo or a count. dTrueNorth already landed the record that serves the same purpose without a stop:
the deviation record (`tools/memory-tree/deviation_join.py`, grammar `memory/HYGIENE.md` "Deviation
records"), with `Risk` and `Approver` fields. Its population covers dClosedLoop's chain builds only.

**The handoff.** `tools/roles/handoff.py` copies each `input:spec` and each `card:`/`task:` value into
the task as fenced content and keys it by sha; `tools/roles/spawn-guard.js` re-derives every
`record:` key at spawn and refuses a moved one. A builder is told to read its spec whole anyway, so
the copy is pure weight (793 of the 839 lines of `TOOL-aTetheredBrood-46`'s 5th render), and the DERIVED
session card moves whenever any unit flips, so the pin forces a re-render that changes nothing the
builder needs. The spawn guard's separate route rule already checks that the card routes the unit.

## The units, in order

Each spec's header tail carries `order <n>`, and each declares its `### Edges` to the others.

| Order | Unit | Writes (estimate; the spec owns the final list) |
|---|---|---|
| 1 | TOOL-dFreeFlow-1 | records-only: `memory/builds/dFreeFlow/build/` census instrument and its record |
| 2 | TOOL-dFreeFlow-2 | `tools/policy/catalogue.toml`, `tools/roles/agents/gov-builder.agent.md` and its render, `tools/workflows/unattended-unit.js`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/deviation_join.py`, their tests and READMEs, `help/` |
| 3 | TOOL-dFreeFlow-3 | `tools/unattended/` close and wrap-up, `tools/workflows/unattended-unit.js` fold dispatch, their tests, `help/` |
| 4 | TOOL-dFreeFlow-4 | `tools/roles/handoff.py`, `tools/roles/roles_lib.py`, `tools/roles/spawn-guard.js`, `tools/policy/catalogue.toml`, their tests and README, `help/` |

Units 2 and 4 both edit the policy catalogue, so they sequence (M6 clause 1).

## Unit 1 — the drag census (records-only; status line carries `records-only`)

A Python instrument under the build's `build/` folder, read-only over git history at a pinned sha it
prints, deterministic (T7), with its record beside it. Measure, per build since 2026-09-01:
builder hand-backs and their cause (spec defect by kind: path, symbol, count, line, missing
files-touched record; versus a hook refusal); divergence-driven spec revisions and re-dispatches;
builder handoff renders per unit, renders past the first, and each render's line mix (spec content,
card content, the rest); prompt-writer cycles per role spawn; spec-audit rounds per build; and the
elapsed time from a unit's spec commit to its first pass commit. Add the five drags this run's
opening met, from its README commit's `Decided:` trailers and the RUN.md: an item work order cannot
spawn before a build routes a unit; placement costs a prompt-writer cycle; the harness's hand-back
tool leaves no plain-text return for `handoff.py --framed-by` and `placement.py --agent`; a fenced
prompt copy trips unattended check 119; and every commit after the README-creating one is gated on a
kickoff that runs only after preflight. Rank drags by measured cost; each gets one disposition, a unit
of this build added through `--rescope add` when its fix is contained in a shipped kit and its
evidence is a count, else an ask filed with `gov_record.py new ask`. No drag is left unaccounted (D6).

## Unit 2 — `build.divergence`: record and keep building

A new policy key `build.divergence`, owner `dFreeFlow`, values `proceed-recorded` (default) and
`hand-back`, in `tools/policy/catalogue.toml`, separate from `deviation.approval` (owner ruling).
Under `proceed-recorded` the builder, meeting any mismatch between spec and code, builds what the
spec's goal and acceptance require, writes one deviation record per mismatch in its own build's
`build/` folder in dTrueNorth's grammar (the record's `Hand-off` spec→code, `Risk` classed by the
builder, `Approver` the author, `Follow-through` the spec fold of unit 3), commits it in the pass
commit, and returns `committed` with the records listed. Under `hand-back` it returns as today (T2).
The builder still never edits its spec beyond the status header. Changes: the role text and its
render; the unit harness's return contract and prompt; the scratch-guard role arm admitting the
builder's write of its own unit's deviation records; the pass-commit write-set grade admitting them;
and the deviation join's population extended from the chain to every build opened on or after a
dated cutoff key, so a spec revision after a unit's first pass with no record reds at the close (D3,
T3), while every build before the cutoff reads as today. Measure the join over the real tree before
and after: it must add no member for a build before the cutoff.

## Unit 3 — the close and the fold

At the close, list every deviation record of the build whose `Risk` is loosening or breaking, in the
wrap-up, and file one ask per record naming the unit, the record and a revert recipe; the close never
refuses for them (D4, T4). After a pass that committed deviation records, the main loop hands the
spec writer a fold: rev bump and a §9 line naming each record, as a records commit that blocks no
builder and runs beside the next unit (its write set is the spec alone). The fold's rev joins the
record under unit 2's population.

## Unit 4 — the handoff by reference

A path input (`input:spec`, `input:prompt`) is handed as its fact line, `record:<path>@<sha12>`, and
a one-line instruction to read the file, with no fenced copy, under a new policy key whose values are
`reference` (default) and `content`. The card is neither copied nor pinned: the task's route line is
derived from the build, unit and spec, not read from the card, and no `record:card/...` key is
written, so a card change moves no key. The spawn guard keeps refusing a moved spec blob and a card
that does not route the unit (D5, T5, T6). The work order's `### inputs` block must not repeat an
input already handed above it. Measure the largest historical render re-rendered against the base.

## Shared rules

- Every policy key added is listed in the catalogue with its reader, and `help/policy.md` states it.
- Every gate arm added is seen red first; a fixture that finds nothing proves nothing.
- Every figure a spec cites is pinned with `python tools/check-spec-tokens.py` and the pinned-facts arm.
