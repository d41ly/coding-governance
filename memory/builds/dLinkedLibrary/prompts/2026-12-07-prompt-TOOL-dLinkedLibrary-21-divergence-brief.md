**Serves:** journal TOOL-dLinkedLibrary-21
**Caused-by:** TOOL-dLinkedLibrary-21

# Divergence brief — TOOL-dLinkedLibrary-21, revised to rev-5 after its builder handed the spec back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-4) to rev-5 so its build pass
can build it as written. Its builder (workflow `wf_4c380721-008`, pass base `305dfeee9`) committed nothing and handed back
the two claims below, every other claim it probed holding. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

- **D1 — the selftest stub's version line.** S1 says the selftest's existing stub answers a first line starting
  `Universal Ctags`, so its landed arms keep passing; the stub in `tools/playbook/code_record.py#run_selftest` answers
  `Stub Ctags 9.9, a fixture`, as section 2's second paragraph itself says, and the landed arm `ctags pack` checks the
  record header for `Stub Ctags 9.9`. Once S1's check lands that stub is refused, and the arms `ctags pack` and
  `ctags list input` turn red. Restate S1 (or S6) so the pass changes the stub's version answer to a first line
  starting `Universal Ctags` and the `ctags pack` arm's expected header string with it, and make section 2's second
  paragraph agree.
- **D2 — the help page's usage anchor.** S8 has `help/code-languages.md` carry the usage anchor for
  `policy:memory.code-languages`; `help/reference/policy.md` already anchors that key under its `memory.code-languages`
  heading, and `tools/govkit/docs_leg.py#read_docs_state` refuses an anchor on two pages (TWICE). Restate S8 so the
  page carries no anchor of its own for the key and links that section of `help/reference/policy.md`; check AC6 still
  holds as written.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 21 is at rev-5 with D1 and D2 folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-21` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 21.
