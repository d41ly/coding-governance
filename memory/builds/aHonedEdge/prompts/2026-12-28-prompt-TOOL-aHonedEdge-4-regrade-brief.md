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

## Started, stopped and set again

Added on 2026-12-28 at 03:07, node a, PINNED. The regrading began at `99e72287d9` and was stopped after three commits of
look 1-aimed: `203ec65680` and `d08e61d2c7` were kept again, and `e4f35b51ff` was dropped for want of a planted red.
Round 2 of the closing review then found that the proof is still too loose in one place and too strict in two, and
TOOL-aHonedEdge-13 repairs that. So the regrading starts again from the first commit once that unit has landed on this
branch. Rules 1 to 5 stand, with TOOL-aHonedEdge-13 beside the two units rule 1 names. The three verdicts above are
thrown away and are written down here so that nobody can say they were not seen.

The regrading that counts started at `8c39628888`, on 2026-12-28 at 04:00, PINNED. One thing has to stand beside its
result: the rule for constants in TOOL-aHonedEdge-13 was not chosen blind. Its spec, F1, weighed two readings and gives
the number of trial commits each would refuse, 13 and 26 of 42, PINNED on 2026-12-28. It took the first, for the reason
it states.

The same holds for TOOL-aHonedEdge-14, which is specced while the regrading runs. Its F1 weighed three readings and gives what
each refuses, 21, 28 and 31 of 42 and 9, 14 and 16 of the 24 kept, PINNED on 2026-12-28. It took the mildest. Its rule is
stricter only, so a commit that the running grader drops stays dropped, and one it keeps counts as kept only if the code of
TOOL-aHonedEdge-14 keeps it too.
