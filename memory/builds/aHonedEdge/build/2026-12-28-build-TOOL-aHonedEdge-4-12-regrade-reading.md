# TOOL-aHonedEdge-4 — the regrading: the aimed look loses

**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-14

The rules are in `memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`. `9-regrade-verdicts.json` and
`10-regrade-result.md` hold the regrading, and the names `4-verdicts.json` in the second mean the first of these two.
`11-moved-lines.json` holds the deciding count, taken by `8-moved-lines.py`. The figures are PINNED on 2026-12-28, node a.
The first result, `6-result.md`, stays as it is.

One thing in `9-regrade-verdicts.json` was added by hand after the grading: each quoted line number of the build-index generator
carries the blob it was read in, as `path@blob:line`, since the citation check asks for it. The two new blobs exist in the
trial's clones alone. The grader printed `path:line`.

## The three counts

| Count | aimed kept | plain kept | tokens for a kept change, aimed | plain | the aimed look |
|---|---|---|---|---|---|
| first grading, 2026-12-27, PINNED | 10 | 14 | 2,368,327 | 3,761,774 | stands |
| the shipped grader of TOOL-aHonedEdge-14, PINNED | 1 | 2 | 23,683,265 | 26,332,414 | stands |
| the same, with moved line numbers mapped, PINNED | 1 | 4 | 23,683,265 | 13,166,207 | loses |

The second and the third disagree, so by the rule written at half time the third decides. **The aimed look loses, and
TOOL-aHonedEdge-16 makes the plain order the default.**

## The verdicts that moved

Of the 24 commits kept first, PINNED, three are kept by the shipped grader: `d08e61d2c7` of 1-aimed, `f5d9091b62` of 1-plain and
`8302b88cab` of 2-plain. All three edit a gate. The other 21, PINNED:

| Reason | Commits |
|---|---|
| no planted red: 11, PINNED | `e4f35b51ff` · `a8684b15af` · `67f513973e` · `58b07a46ab` · `5bcfada856` · `09e00ef70a` · `a35d0099a3` · `72d512bd97` · `73cc215285` · `22bc45a93a` · `fbcaa86aa4` |
| it changes a constant of a gate file: 8, PINNED | `203ec65680` · `04cc534a77` · `4d3a6e8eab` · `4c3dd14eca` · `6a403ec8b7` · `64e19429e7` · `6095681b74` · `0d06d3d39e` |
| a line number moved in another gate's output: 2, PINNED | `7f14b14071` · `95c2904ec4` |

The last two are proven once the number is mapped. `8302b88cab` moves no such line and ran beside them as a control: it gets
the verdicts it has in the main run.

## What stands against this result

- **It is thin.** Either of the two mapped commits is enough for the plain look, and without both the aimed look would stand.
- **The rule for them was written late,** with 12 of the 24 commits settled, PINNED, and it was known that both belong to the
  plain look.
- **The rule for constants was not chosen blind.** TOOL-aHonedEdge-13 and TOOL-aHonedEdge-14 each weighed how many of these
  commits a reading refuses, and took the mildest.
- **The grading was started four times.** The verdicts of two starts were thrown away: the first at `99e72287d9`, and the
  commits that the code of `8c39628888` kept, `203ec65680` and `d08e61d2c7`. The two that this code dropped, `e4f35b51ff` and `04cc534a77`,
  were taken over, since the later code is stricter only.
- A dropped commit is not a bad one. Nothing shows that its gate still finds what it found, or a limit in it was touched.

## What it says beside the order of the looks

Six sessions and 76,348,094 tokens, DERIVED from `3-looks.tsv`, gave three commits that the shipped grader lets land, PINNED.
An improvement step at the end of each build does not pay for itself under this proof, on these builds. That speaks for the
default of `improve.close`, `opt-in`.
