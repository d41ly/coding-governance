# Revision — aHoistedArms: TOOL-aHoistedArms-1 rev-2, the Readers clause and the F1 mark

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> A: rule admits it (Recommended)

The owner's answer to TOOL-aHoistedArms-1's F1, asked at this session's spec pass. The pre-commit hook then refused the spec commit on hygiene check 25 over S8's Readers clause; the refusal is quoted in the Goal.

## The brief

### Goal
TOOL-aHoistedArms-1 rev-2 commits clean: hygiene check 25 refuses rev-1's S8 `**Readers:**` clause, because its by-name half lists `tools/unattended/unattended.test.sh@b17667af`, which no reader spells and no tracked path is or ends with; and §8 F1 carries the owner's answer.

### Items
1. In §2 S8's `**Readers:**` clause, write the by-name half with names a reader spells, the plain path `tools/unattended/unattended.test.sh` without a blob pin, keeping the line citations elsewhere in the spec as they are. Check 25's own refusal text is the grammar: `bash tools/memory-tree/check-memory-hygiene.sh --staged` prints it.
2. Under §8 F1, after its recommendation, add the line `RESOLVED (owner, 2026-11-17): A, the rule admits it; B does not join the build.` The owner answered A when asked at this session's spec pass.
3. Bump the status line to rev-2 and add a §9 line naming this record and both changes. Touch nothing else in the spec, and no other spec.
4. Before returning, stage the spec and clear `python tools/check-spec-tokens.py --spec` over it and `bash tools/memory-tree/check-memory-hygiene.sh --staged`. Do not commit.

### Acceptance
`bash tools/memory-tree/check-memory-hygiene.sh --staged`, with all three specs of this build staged, prints no check 25 line for TOOL-aHoistedArms-1, and the spec-token check exits 0 over it.

### Gates
Memory hygiene under `--staged` and the spec-token check, run directly.

### Non-goals
- Any design change to TOOL-aHoistedArms-1.
- Any edit to TOOL-aHoistedArms-2 or -3.
