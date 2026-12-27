# Spec brief — TOOL-aHonedEdge-4: the trial of the aimed look

**Serves:** research TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

## The question

The seams are in the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`: read it whole before the design.

Does showing the improver measurements, and letting them choose its files, make a kept change cheaper than the plain
closing look? aKeenWhetstone measured the two halves apart and never together.

## How it is tested

1. **Subjects.** Three landed builds whose ranges touched provable code, chosen by a rule that is written down before
   it is run, never by hand.
2. **Two looks at each**, with the shipped commands and nothing else. The aimed look takes the pick of `--order aimed`
   and is shown the measurements. The plain look takes the pick of `--order plain` and is shown none. Same agent type,
   same task text otherwise, same limits, each in a scratch clone at the build's landed tip.
3. **Grading** by the shipped `prove.py`, with nobody else's judgement in it.
4. **Measures.** For each look: kept changes, how many of them edit a gate, agent tokens and minutes, tokens and
   minutes for a kept change, and the reasons for the dropped ones.
5. **The losing condition, committed before the first look starts.** The aimed look loses when, over the three builds
   together, its tokens for a kept change are not lower than the plain look's. A look that keeps nothing has no cost
   for a kept change, and loses to one that keeps something. If neither keeps anything, the trial decides nothing and
   says so.

## What follows from it

- The aimed look stands: nothing changes, and the result is recorded.
- It loses: the plain order becomes the default and the measurements leave the improver's task, in a unit added to
  this build.
- It decides nothing: the default stays, and the record says on what evidence.

## Limits

- Six agent sessions in all. Nothing they write lands. A proven change is listed for the owner, by patch file.
- Three builds rank two looks. They estimate nothing about other builds, and the record says so.

## Acceptance to spec

The rule and the losing condition are in a commit older than the first session; one table holds both looks over the
same three builds, each figure with its source file; the grading run a second time over one look gives the same
verdicts for what does not rest on time.

## What unit 3 settled, added 2026-12-27

- `tools/improve/improve.py` stands at `74e3c5cb5d`. `render_task(clone, result)`, `build_clone`, `build_planted_commit`
  and `LIMITS` are the names the trial imports; the builder reads their signatures from the module.
- The rehearsal on a planted repository comes before the pass commit, and it never runs `subjects` on this repository.
