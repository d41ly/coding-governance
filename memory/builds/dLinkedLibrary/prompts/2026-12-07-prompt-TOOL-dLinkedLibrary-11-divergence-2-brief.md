**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Divergence brief — TOOL-dLinkedLibrary-11, revised to rev-6 after its second builder handed the spec back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-5) to rev-6 so its build pass
can build it as written at the run branch's head. Its second builder (run `wf_eaf4a1dd-0b0`) returned a divergence at
`518c96e70` and wrote nothing; the item below is what it found. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

- **D4 — `compare_ledger_rows` fails the naming lexicon.** S4, the section 4 Inventory row and the rev-4 line's R12 name
  `compare_ledger_rows`, whose `py.function` cell the Inventory leaves "asked at the pass". `python
  tools/lexicon/lexicon.py --suggest compare_ledger_rows --as py.function` refuses it: `compare` is not in the `VERBS:`
  table of `.lexicon.conf`, so the name adds one verb offender over the equality pin `VERB_OFFENDER_PIN` in
  `.lexicon.conf`, and `.lexicon.conf` is outside the spec's Files touched. Its builder offered (a) a verb-led name,
  `check_ledger_rows`, which `python tools/lexicon/lexicon.py --suggest check_ledger_rows --as py.function` answers OK
  and which no tracked file defines, or (b) `.lexicon.conf` added to Files touched and the pin re-measured with a
  comment naming this unit. Settle it; the Inventory's lexicon cell for the minted functions then reads as answered.
- The builder found every other claim it probed true at `518c96e70`; re-verify only what this item moves.
- List the item and this brief in the section 9 rev-6 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 11 is at rev-6 with the item folded; its section 9 rev-6 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 11.
