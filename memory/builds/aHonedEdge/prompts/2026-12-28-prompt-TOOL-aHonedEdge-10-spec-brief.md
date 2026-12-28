# Spec brief — TOOL-aHonedEdge-10: the proof sees each file a command leaves, and each figure it prints

**Serves:** research TOOL-aHonedEdge-10
**Caused-by:** TOOL-aHonedEdge-1

## What it is

The repair of items B1 and H6 of the closing review, round 1:
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`. Read both items whole, and the notes
for the fold. B1 blocks the build: a commit that drops or changes a write reads as proven and lands with no owner turn.

## What it has to do

1. **B1.** What a run leaves behind is compared in both directions and with its contents, by the skeptic's corrected fix
   and not by the finders' first ones. A file the old side leaves and the new one does not, the same name with other
   contents, one of two numbered files under `.git` gone, and a command that rewrites the altered file itself each read
   `behaviour-changed`. The files git keeps for itself with stat data or times stay out of the comparison, and the index
   is compared by its entries. What a run rewrote in `.git` is put back before the next run.
2. **H6.** A duration is taken out of the comparison only where it already differs between two runs of the old side.
   Every other figure is compared as it is printed.
3. The two trees of a bench stay as TOOL-aHonedEdge-7 left them: no folder of a run stays behind.
4. Each promise in the module head, `tools/improve/README.md` and `help/improve.md` about what is compared says what the
   code does, and names what it still does not see.

## Limits

- `tools/improve/prove.py`, `tools/improve/selftest.py`, the kit's README, `help/improve.md` and the generated map.
- No change to which files judge a commit or which count as a gate: that is TOOL-aHonedEdge-11.
- A grading takes no more runs than today, and the time a digest adds is measured on this repository's own tree.
- The closed specs of this build stay as they are.

## Acceptance to spec

Each of the review's plants for the two items is a plant of `improve selftest`, seen to pass the old comparison and to be
refused by the new one. A command that runs `git status` in the copy still reads the same on both sides, and so does a
command that prints how long it took. The one-way comparison put back makes an arm fail.
