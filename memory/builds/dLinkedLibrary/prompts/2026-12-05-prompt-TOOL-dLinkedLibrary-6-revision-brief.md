**Serves:** journal TOOL-dLinkedLibrary-6
**Caused-by:** TOOL-dLinkedLibrary-6

# Revision brief — TOOL-dLinkedLibrary-6, re-grounded on `research_returns.py` as TOOL-dLinkedLibrary-13 built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md` (rev-3, base
`5fede642`) so it can be built as written at HEAD. The unit it consumes from, TOOL-dLinkedLibrary-13, is
CLOSED at `b7ce86b3a`, so `tools/memory-tree/research_returns.py` now exists and this spec was written
before it. Fold each item below, and re-read every other claim the spec makes about code at HEAD. Settle
each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **K1 — the population as unit 13 built it.** Read `tools/memory-tree/research_returns.py`:
  `read_research_returns(root, tracked, conf)`, `read_question`, the `--population <rev>` verb AC7 names,
  and its fixture (`run_fixture`, `PLANTS`). Read how `tools/memory-tree/gen_build_index.py#cmd_check`
  already calls `research_returns.check_research_returns`, and how the generator's selftest runs unit 13's
  fixture cases as arms (the arms named `TOOL-dLinkedLibrary-13 — research_returns.py --fixture`). Restate
  S4, S7, AC1 and AC7 against those as built: the selector's real signature, the H1 the question is read
  from, and S7's fixture verb and arms in the shape unit 13's took. Say whether AC7's PINNED floor still
  matches the population `--population HEAD` prints.
- **K2 — every bare line citation.** S3, S5, S6, §4's evidence and §10 cite bare `:NNN` and
  `file:NNN` spans (`gen_build_index.py`'s `cmd_check`, `cmd_write`, `render_views`, `render_asbuilt_view`,
  check 3's sanctioned set and the map root's six names in `check-memory-hygiene.sh`, the `merge=ours`
  lines of `.gitattributes`, the ledger's orphan scan). Re-cite each as `path#symbol`, a check number, a
  quoted line or blob-pinned; every one has moved since base.
- **K3 — the kit version, the delegates list, the selftest's cost.** S8 and Files touched move
  `KIT_MEMORY_TREE_VERSION`: drop it, since the lander mints versions (`tools/push-main.sh` head comment,
  TOOL-aMendedFleet-65), and touch no `gov:kit` marker. `library_views.py` is a module
  `gen_build_index.py` newly imports, so it joins `DELEGATES` in `tools/memory-tree/check-verdict-epoch.sh`
  (TOOL-dLinkedLibrary-13's red-fix 7): add that file to Files touched and say so in scope. The new
  selftest arms lengthen the `build-index selftest` leg; state their cost against its manifest `ceiling` in
  §7, since unit 13's arms already owe a re-measure (class budget-row-not-remeasured-after-added-arms).
  Re-derive §7's leg line from the guards `tools/gate-legs.json` declares for Files touched, and re-read
  the edges to TOOL-dLinkedLibrary-5, -52 and -53.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-4 line.

### Acceptance

- The spec is at rev-4, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-6` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-5, -52 and -53 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
