# The replay: what each design option admits and refuses over the real history

**Serves:** research TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-1

kind: research-return

Every figure is PINNED 2026-12-25 on node `a`, over `51480bfacc` in a scratch clone with every waiver blanked. The files
graded are byte-identical at `0639f35227`, this build's base. The scripts are in the record beside this one.

## The 42 waived commits

| Group | Count | What catches it now |
|---|---|---|
| Version mints with no unit | 16 | the `Gov-Mint:` trailer admits a mint |
| Records, docs and early bar fixes with no specced unit | 9 | the push bar alone |
| Red fixes over a limit | 15 | the commit hook and the push hook |
| `c55b333bd2`, whose trailer `leak shapes` names no leg | 1 | the commit hook |
| `9d651247e0`, whose subject cites the ask TOOL-dLinkedLibrary-109 | 1 | the push bar alone |

The two single rows are not at a size bound, as the request supposed: they change 4 and 12 product lines. The grader reads
the ask id of the second as a unit with no spec, and then never reads its valid trailer. The history holds no violation
that is not waived. The 42 came in through 21 landings.

## The red-fix limits, over 600 red-fix commits

| Rule | Refused |
|---|---|
| Today, 3 files and 69 lines (PINNED 2026-12-25) | 15 |
| Generated files left out | 11 |
| 6 files (PINNED 2026-12-25) | 9 |
| No file count | 9 |
| Generated files left out, 6 files (PINNED 2026-12-25) | 5 |
| Generated files left out, 7 files (PINNED 2026-12-25) | 4 |
| Generated files left out, no file count | 4 |
| The same, 100 lines (PINNED 2026-12-25) | 3 |

The four still refused under the chosen rule are `a1c58755fb` at 210 lines, `9ddbe4f73e` at 92 lines (PINNED 2026-12-25), and the two spec edits
`a36f7e939f` and `2257751bb1`. The widest fix inside 69 lines is `d1df0f2d9e`: 7 files and 47 lines (PINNED 2026-12-25) once
`tools/gate-legs.json` is left out.

## A generated file equals its fresh render

`f98add18f7`, `d6fd2e0922`, `e5b59e23f1`, `1dcad425d4` and `d1df0f2d9e` were checked out and each generated file's check run
there. All five are fresh. A line added by hand to `.claude/agents/gov-planner.md`, and a value changed by hand in
`.governance/policy.json`, each failed the check. The roles kit's rows declare no check, and its `[check]` argv gave
the same two answers.

## What the hooks let through today

Real messages were handed to `.githooks/commit-msg` with a product file staged.

| Message | Exit |
|---|---|
| names no unit | 0 |
| a red fix whose subject cites an ask | 0 |
| a red fix whose trailer names no leg | 1 |

## Cost

- The whole history is graded in 30 s (PINNED 2026-12-25) without the deviation join.
- With the join, in a cold clone, the leg was stopped unfinished after 17 minutes.
- Reading all 3500 specs (PINNED 2026-12-25) takes 4.7 s. Every unit's spec lies in its own build's folder, so a commit needs that folder alone.
- A checkout of one commit takes 13 s (PINNED 2026-12-25), and `render_agents.py --check` took 27 s to 185 s (PINNED 2026-12-25) under load.

## What this replay cannot see

A fix that was refused, or split before it was committed, leaves no commit. The counts are of survivors.
