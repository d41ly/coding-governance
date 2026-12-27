# Regrade brief — TOOL-aHonedEdge-4: the kept commits of the trial are graded again by the repaired proof

**Serves:** research TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-1

## The rule, set before any verdict of the repaired proof exists

Written on 2026-12-28 at 00:15, node a, PINNED, before the specs of TOOL-aHonedEdge-10, -11 and -12.

The closing review found that `prove.py` can call a commit proven that it did not prove. So the verdicts of
`4-verdicts.json` that say "kept" rest on a proof that is weaker than stated.

1. When TOOL-aHonedEdge-10 and TOOL-aHonedEdge-11 have landed on this branch, each of the 24 kept commits, PINNED, of
   both looks is graded once more, alone, by the repaired command.
2. A commit that the first grading dropped stays dropped. The repairs only add reasons to refuse.
3. The losing condition is the one committed in `60be8319e1`, applied to the new count of kept commits and to the same
   token totals. If the aimed look loses by it, a unit makes the plain look the default, as the spec of TOOL-aHonedEdge-4
   says.
4. If neither look keeps anything, the trial decides nothing, and the record says so to the owner.
5. The first result stays as it is, and the new record names both counts and each commit whose verdict moved, with its
   reason.
