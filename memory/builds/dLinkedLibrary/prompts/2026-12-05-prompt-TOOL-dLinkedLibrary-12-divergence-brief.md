**Serves:** journal TOOL-dLinkedLibrary-12
**Caused-by:** TOOL-dLinkedLibrary-12

# Revision brief — TOOL-dLinkedLibrary-12 rev-8, the builder's divergence at its first pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md` (rev-7) so it can be
built as written. Its builder (Workflow run `wf_a40c6729-2d8`) returned a divergence over HEAD `f40580323`
and committed nothing. Re-verify the item below at HEAD before folding it. Settle the fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent).

### Items

- **D1 — how a `reader` under the tool root is spelled.** S1 says `reader` holds the tracked path that
  reads the word, and §4's registry row spells `reader = "tools/unattended/check-unattended.sh"`. That row
  lands in `tools/memory-tree/marker-words.toml`, a shipped engine file of the memory-tree kit. The pure
  ban `tools/check-install-prefix.sh` refuses a kit path spelled in any tracked file under the tool root,
  bare `<kit>/<file>` included. It drains only the tokens its `DRAINED` pattern names, `{prefix}/` and
  `<prefix>/` among them. So 34 rows (DERIVED from the draft registry) built as written turn `install-prefix (shipped surface)` red, the
  class unit 18's pass already went red on. Options the builder named:
  - (a) `reader` is `none`, a tracked repository path outside the tool root, or `{prefix}/<kit>/<file>`,
    resolved against the kit's own tool root (the parent of `tools/memory-tree/tree_lib.py#kit_rel`), with
    the tracked-path refusal applied to the resolved path;
  - (b) move the registry out of the kit, under `<MEMORY_ROOT>/project/`, as PLAY-dOrderedCharter-72 moved
    `positional-refs.txt`;
  - (c) a `{kit, file}` pair per row.
  The builder recommends (a), and its draft builds it: the patch
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-12-draft.patch` applies at `f40580323`
  and its probes held AC1 to AC9. Read it as evidence, not as the spec. State the spelling in S1, §4's
  registry row, §5's risks, AC4 (an untracked reader in either spelling), and the TOOL-dLinkedLibrary-48
  edge, which owns reader resolution for an adopter.
- **D2 — the helpers the draft adds.** The draft mints `read_tracked_paths` and `build_scratch_tree`
  beside S5's names; each answered OK from `python tools/lexicon/lexicon.py --suggest <name> --as
  py.function`. Add them to §4's Inventory if the revision keeps them, so the build carries no
  unstated name.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. The status stays `INPROGRESS`.

### Acceptance

- The spec is at rev-8 with a §9 line naming D1 and D2 and this brief, and every item either folded or
  answered in §8.
- Files touched and §7 match the revised scope; `python tools/check-spec-tokens.py` resolves the spec's
  names.

### Gates

Run no gate leg, no suite, no bar. Verify each fold by a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check
pinned-facts` over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Re-opening F1 to F6 beyond what D1 and D2 move.
