**Serves:** journal TOOL-dLinkedLibrary-114
**Caused-by:** TOOL-dLinkedLibrary-114

# Revision brief — TOOL-dLinkedLibrary-114, rev-2 on its builder's divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-114.md` (rev-1) to rev-2 at the run
branch's head `88f70604a`, so a builder can build it as written. Its builder handed the unit back from run
`wf_6bcf12ac-c03` with two defects and changed nothing. The status stays `INPROGRESS`: the unit is dispatched.

### Items

- **R1 — one RED rule.** Section 2 S1 calls a record RED when the ledger row is a red status with a head at or
  after its `Commit` and on `HEAD`'s history. The section 4 state table's third row reads "any other status, head
  descends from `Commit`", which drops the `HEAD`'s-history clause and is wider than a red status. Two inputs get
  different states: a `fail` row whose head descends from the fix but sits off `HEAD`'s history, and a row whose
  status is neither green nor red, such as `skip`. Read the statuses `tools/memory-tree/build_records.py#read_ledger_row`
  and the gate ledger it reads can hold, decide one rule, and state it the same way in S1 and the table. The choice is
  a fork in section 8.
- **R2 — an arm that can be seen red.** The section 7 `New arm:` line stages its failing case as
  `check_red_fix_seen` reading a ledger row's status without its head. In every ledger case S5 lists, the head
  follows the fix, so that break leaves the plant printing PASS and the arm can never be observed red. Add a case to
  S5 and AC1, or to AC2's exit-1 half, whose ledger row reads `ok` or `retried` at a head before its fix, or off
  `HEAD`'s history, and must read OWED. Restate the arm's failing case so that the plant reds under it.
- Verify every precondition of the section 2 table again at the head. The builder probed them at `4943e3f97` and
  found that each held.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1, R2 and this brief in the section 9 rev-2 line.

### Acceptance

- Unit 114 is at rev-2, and its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-114` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 114. Name any mirror the revision moves in the return.
