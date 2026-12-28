# Spec brief — TOOL-aHonedEdge-11: what judges a change is found by a rule and not by a list of names

**Serves:** research TOOL-aHonedEdge-11
**Caused-by:** TOOL-aHonedEdge-1

## What it is

The repair of items H1, H2, H3, H4, H5 and M3 of the closing review, round 1:
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`. Read the six items whole, with the
notes for the fold. In each of them the proof lets a commit through that weakened, or edited, what judges it.

## What it has to do

1. **H1.** An altered tree is a planted red for a gate file only under the four conditions of the item's fix: a finding
   and not a refusal, content changed and the file neither deleted nor halved, output other than the one with the file
   deleted, and every changed old line of the gate file run on that tree. Trees are tried inside the bound of today.
   Where none meets all four, the answer is `unproven`, with the reason.
2. **H2.** A touched file that is no code file judges, unless a short declared list says that it judges nothing. Today's
   pattern stays for code files. The list is in the module, with one reason for each row.
3. **H3.** A commit that changes a constant of a gate file, a number or a collection at module level, is refused, and the
   answer names the line.
4. **H4.** The set of gate files is a closure at the parent: what the present rule marks, each tracked script their text
   names and each tracked module they import. The answer prints the chain that made a file a gate. The legs that reach
   the file are among its commands. `measure.py` marks gate files by the same function.
5. **H5.** An unreached removed definition is excused only where the item's fix allows it. The limit that remains is named.
6. **M3.** One function reads the memory root, for the judging rule and for `measure.py`, with `memory` as the fallback.

## Limits

- `tools/improve/prove.py`, `tools/improve/measure.py`, `tools/improve/selftest.py`, the kit's README, `help/improve.md`
  and the generated map. `improve.py` only where a name it imports moves.
- The closure is computed once for a bench, and its cost is measured on this repository.
- A stricter answer is right and a looser one is not: no commit that reads `does-not-apply` or `unproven` for one of
  these six reasons today may read proven after it.
- The closed specs of this build stay as they are.

## Acceptance to spec

Each plant the six items suggest is a plant of `improve selftest`, seen to be let through by the code before and refused
by the code after. The rule of H2 is run over every tracked `.txt`, `.tsv` and `.toml` file of this repository, and the
spec states how many judge and which rows of the list do not. The rule of H4 is run over the real manifest, and the spec
states how many files it adds. An ordinary improvement of an ordinary script is still proven, and so is a compact
rewrite of a gate file whose rule is seen to fire on an altered tree.
