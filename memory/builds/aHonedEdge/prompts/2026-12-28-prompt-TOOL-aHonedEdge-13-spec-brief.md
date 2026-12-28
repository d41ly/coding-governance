# Spec brief — TOOL-aHonedEdge-13: the proof is neither fooled by a moved value nor stopped by a weak witness

**Serves:** research TOOL-aHonedEdge-13
**Caused-by:** TOOL-aHonedEdge-11

## What it is

The one fix pass over round 2 of the closing review, whose ten items are all accepted:
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md`. Read the items whole, with the notes for
the fold. Where a finder's fix was rejected, the skeptic's corrected fix in the item is the one to build.

## What it has to do

1. **H1.** `scan_constant` compares values with their place: in source order outside functions, and inside each function
   the sequence of numbers with every loaded name that resolves to a module-level, class-level or imported binding. The
   two exemptions of the item stay, and so does the pass for a fresh name whose literal is 0, 1, None or an empty text.
2. **M1.** A line of a definition that was dead at the parent and is gone is left out before the search for a planted
   red. All other rules of the search stay.
3. **M2.** A reaching leg can add a difference and cannot take a complete proof away. Legs that ran the body of the
   changed definition come first.
4. **M3.** `settle --drop` refuses while a batch is staged or stands on the branch, and names the ways out.
5. **L1.** A leg that failed, ran past the limit or changed the copy is named with that reason.
6. **M4 to M8.** The five missing arms, as the items word them. M4 is written against the words of L1.
7. Every page that states one of these rules says what the code does, and names what stays unseen.

## Limits

- `tools/improve/prove.py`, `tools/improve/improve.py`, `tools/improve/selftest.py`, the kit's README, `help/improve.md`
  and the generated map. No file of the driver.
- The rules of round 1 hold: each plant of TOOL-aHonedEdge-10, -11 and -12 keeps its verdict.
- No looser answer than M1 and M2 ask for. The specs of the closed units stay as they are.
- A grading starts no more runs than today for a commit that touches no gate file.

## Acceptance to spec

Each edit that H1 lists is a plant that the code before lets through and the code after refuses. A dead definition taken
out of a gate file is proven, and a live helper inlined in a looser form is not. A gate file whose own check proves the
commit is proven beside a leg that only imports it, and is refused where that leg's output differs. A drop is refused in
both states of M3 and goes through after the way out was taken. Each arm of M4 to M8 is seen red with the argument, the
test or the branch it is about taken out.
