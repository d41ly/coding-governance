# the fold of TOOL-dQuickFold-5's deviation records into its spec

**Serves:** research TOOL-dQuickFold-5
**Caused-by:** TOOL-dQuickFold-5

## The prompt

The gov-builder pass of TOOL-dQuickFold-5 minted deviation records 4 to 7 against its rev-1 spec, and `build_records.py fold`
refused each as a section rewrite. Fold them into the unit's spec and return.

## The brief

### Goal

FOLD: the gov-builder pass of TOOL-dQuickFold-5 minted four deviation records, `memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-deviation-4.md` (Risk stricter), `memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-deviation-5.md` (Risk stricter), `memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-deviation-6.md` (Risk editorial) and `memory/builds/dQuickFold/build/2026-12-14-build-TOOL-dQuickFold-5-deviation-7.md` (Risk editorial), each Hand-off spec-to-code, which `build_records.py fold` refused as section rewrites. Fold them into the spec of TOOL-dQuickFold-5: one rev bump to rev-2, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to its `After`; change no status and no criterion's label or number.

### Items

1. A deterministic verb, `build_records.py fold <record>`, performs an editorial or additive fold: the header rev bump and the section 9 line naming the record by its file stem, refusing when the record's `Departs from` section would need rewriting [planned TOOL-dQuickFold-1]
2. The unattended unit harness's fold order calls that verb first, and spawns the spec writer only for a fold the verb refuses [planned TOOL-dQuickFold-2]
3. `handoff.py --framed-by` reads the agent's return from its subagent transcript when the hand-back left no plain text: the `SubagentHandback` tool call's `message` is the return [planned TOOL-dQuickFold-3]
4. pinned-facts joins the spec writer's gates, in its role text and in the role-gate arm's allowlist that scratch-guard.js reads [planned TOOL-dQuickFold-4]

### Acceptance

Definition of done:
- D1 A fixture fold of dFreeFlow's editorial deviation record 15 against TOOL-dFreeFlow-3 at rev-4 commits with no agent spawned and leaves the spec identical to the spec writer's fold-3 output at `103e3e831`, the generated records region apart.
- D2 The verb refuses a record whose `Departs from` sections would need rewriting, naming the record and that the spec writer folds it; it never edits a section body.
- D3 The unit harness's fold order names the verb first, and the spec writer's render only for the verb's refusal.
- D4 A fixture prompt-writer transcript whose last assistant turn is a `SubagentHandback` call with no text renders under `handoff.py render --framed-by <id>`; the same fixture is refused on main.
- D5 The spec writer's gates name the leg pinned-facts runs in, its role text tells it to run pinned-facts over each spec it writes, and the role-gate arm admits that run for `gov-spec-writer`, refusing it on main; a fold leaving an unpinned figure is red under the spec writer's own gates.
- D6 Kit READMEs and `help/` pages for each changed surface are current.

Testing criteria: each of D1, D2, D4 and D5 observed red on main first, then green; the full bar green at the push boundary; landed through `tools/push-main.sh`.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

- The deviation record grammar, the deviation join, the spec audit and the closing review protocol.
- Removing the spec writer from section-rewriting folds.
- The roles kit's `adopt-roles.test.sh` and the role files the bar-and-suites session edits, and `tools/unattended/`.
- A new gate manifest row.
