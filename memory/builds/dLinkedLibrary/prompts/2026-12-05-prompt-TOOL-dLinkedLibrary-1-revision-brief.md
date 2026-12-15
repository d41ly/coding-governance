**Serves:** journal TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# Revision brief — TOOL-dLinkedLibrary-1, re-grounded on the units this run built since its base

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md` (rev-6, base
`5fede642`) so it can be built as written at HEAD. Since its base this run has CLOSED
TOOL-dLinkedLibrary-25, -18, -12, -43, -45, -22, -48, -55, -24, -62, -65, -13, -49, -6 and -61, each named on
its spec's status line. Fold each item below, and re-read every other claim the spec makes about code at
HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **K1 — S9 as F5 resolved it.** §8 F5 is RESOLVED (a), a row appended by hand, yet S9 still reads "How
  the row lands is §8 F5, open" and still spells a `record_kinds.py new` call that exits 2. Restate S9 as
  the hand-appended row in the registry's column order, `schema = { form = "rows", fields = [] }` as the
  registry's existing `rows` rows spell it, the `not-records` entry for `memory/DECISIONS.md` deleted in
  the same pass, and `python tools/memory-tree/record_kinds.py --write` re-rendering what it renders.
  Re-read AC9's command against `tools/memory-tree/record_kinds.py` as built.
- **K2 — the kit version.** S13 moves `KIT_MEMORY_TREE_VERSION`: drop it, since the lander mints versions
  (`tools/push-main.sh` head comment), and touch no `gov:kit` marker. Trim Files touched to match.
- **K3 — bare line citations.** §1, S2, S4, S5, S7, S9, S10 and S11 cite bare `:NNN` and `file:NNN`
  spans (layer-memory `:620-715` and `:703-708`, `gen_build_index.py` `:2865`, `row_grammar.py` `:598`,
  `catalogue.toml` `:340` and `:364`, `check-memory-hygiene.sh` `:850`, the template `:36`, `AGENTS.md`
  `:37`, `memory/DECISIONS.md:5-6`). Re-cite each as `path#symbol`, a check number, a quoted line or
  blob-pinned at its base; every one has moved since base.
- **K4 — what this run built.** `tools/memory-tree/library_views.py` (TOOL-dLinkedLibrary-6) and
  `tools/memory-tree/research_returns.py` (TOOL-dLinkedLibrary-13) now sit in `gen_build_index.py`'s
  `cmd_check` and `--selftest` beside where S2 and S12 land, and both joined `DELEGATES` in
  `tools/memory-tree/check-verdict-epoch.sh`: `reuse_entries.py` and `decision_rubric.py` are modules
  `gen_build_index.py` newly imports or runs, so say which join `DELEGATES` and add that file to Files
  touched (TOOL-dLinkedLibrary-13's red-fix 7 is the class). Re-read the consumes-from edge to
  TOOL-dLinkedLibrary-22 against the `decides=` segment as unit 22 built it. TOOL-dLinkedLibrary-4's §8 F8
  resolved that a `gov:feature` anchor carries the full tag `feature.<name>`
  (`tools/playbook/record_extract.py#FEATURE_RE`): make S1's `anchors` strings and every example follow
  it. Re-derive §1's and F4's live-row count of `memory/DECISIONS.md` at HEAD by
  `python tools/memory-tree/decision_rubric.py rows`'s own selector (`row_grammar.parse_row`), marked
  DERIVED.
- **K5 — the live routing, and the suite's cost.** S6 and S8 describe two raters routing the live log,
  but every criterion is a fixture. Say whether this pass routes the live log or lands the tooling with
  the live routing owed to a named later step, which roles the raters are under the no-gate pass rule, and
  what the pass commits either way; a choice the records do not settle is a fork. The new fixture cases
  run under `gen_build_index.py --selftest`, whose `build-index selftest` leg's manifest `ceiling`,
  350 s (DERIVED: that leg's row in `tools/gate-legs.json`), already owes the arms of TOOL-dLinkedLibrary-13
  and -6: state this unit's arms' cost against it, and the remedy if the sum passes it.
- Re-derive §7's leg line from the guards `tools/gate-legs.json` declares for Files touched. Check every
  new function name with `python tools/lexicon/lexicon.py --suggest <name> --as py.function`
  (TOOL-dLinkedLibrary-6's red-fix 8 is the class). Cite code as `path#symbol` or blob-pinned, never a
  bare `path:line`. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.
  List each folded item in the §9 rev-7 line.

### Acceptance

- The spec is at rev-7, with a §9 line naming K1 to K5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-1` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-4, -5 and -19 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K5 move.
