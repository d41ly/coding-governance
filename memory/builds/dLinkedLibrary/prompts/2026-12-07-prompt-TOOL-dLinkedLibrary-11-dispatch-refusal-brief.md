**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Dispatch-refusal brief — TOOL-dLinkedLibrary-11, revised to rev-8 after its fourth dispatch was refused

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-7) to rev-8 so its fourth
build pass can be dispatched. No builder ran: `unattended.sh --dispatch` refused the declaration rev-7's Files touched
gives, the item below. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

- **D7 — the pass may not write `tools/memory-tree/gen_build_index.py`.** `bash tools/unattended/unattended.sh
  --dispatch dLinkedLibrary --pass TOOL-dLinkedLibrary-11` with rev-7's paths, `memory/LIVE.md` left out, exits 1 on
  check 49: `--dispatch declares a generated index together with its generator ... memory/LIVE.md with
  tools/memory-tree/gen_build_index.py`. The generator pairing reads the unit's own open rows as well as its
  siblings' (`sibpaths`, from `read_open_passes`, in `tools/unattended/unattended.sh#verb_dispatch`), and a pass's
  declared set is the union of every row its key carries, which no later row narrows
  (`tools/unattended/unattended.sh#check_pass_open`). Unit 11's earlier dispatch rows in
  `memory/builds/dLinkedLibrary/RUN.md` (items `f61d2239`, `fedfc3b3`, `518c96e7`, `db928d51`) each declare
  `memory/LIVE.md`, so for this run unit 11 cannot declare the generator of that index, whatever its new row says.
  A second fact moves with it: the derived `ids:` line of `memory/builds/dUnstalledConvoy/README.md` already lists
  both ids the seeded home cites, rewritten by the records commit `dbe5a8357` because this build's own records cite
  them (DERIVED at `dbe5a8357`), so a pass that regenerates the index leaves that README as it stands without
  touching `tools/memory-tree/gen_build_index.py`. Settle what S9 does about the `ids:` derivation: (a) S9 keeps its
  `tools/memory-tree/corpus_ids.py` half alone, and `tools/memory-tree/gen_build_index.py`, its sentence in S9, its
  Files touched entry, its `New arm:` line and whatever AC9 says of it leave the spec; (b) the derivation half moves
  to a new unit of this build, dispatched apart from unit 11; or (c) another shape. Say whether AC9's clause on the
  dUnstalledConvoy README still holds as written at the new base, and re-derive the section 7 leg line for the paths
  that remain.
- List the item and this brief in the section 9 rev-8 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 11 is at rev-8 with D7 folded; its section 9 rev-8 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 11.
- The unattended kit's dispatch rule; a defect in it is the closing report's, not this spec's.
