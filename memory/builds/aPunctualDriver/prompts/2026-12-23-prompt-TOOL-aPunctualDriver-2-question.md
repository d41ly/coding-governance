# Question — the card written by dispatch, and deferred specs refused early

**Serves:** research TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-6
**Caused-by:** TOOL-aPunctualDriver-2

Read items 2 and 6 of `memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md`, and rows 4, 55 and 56 of
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.
Answer from the code, each claim with its function name and line.

A. The orientation card.
1. What an agent appends by hand today for each unit, with which command, and which texts order it: the Skill, the verbs guide,
   the build harness, `skills/session-kickoff/`.
2. What reads that section afterwards and refuses without it. Name the hook, its rule and the exact lines it needs: `## route`,
   the unit, its spec path, its brief path.
3. What `--dispatch` already knows of these, and what it lacks: the session id, the card's path, the brief of the unit.
4. Which caller of `--dispatch` has no card, such as a supervised act session or a scratch fixture, and what should happen there.
5. The smallest change with which a dispatched unit needs no separate append. A refused dispatch must leave the card as it was, and a
   card that cannot be written must not lose the dispatch. Say whether the kickoff check script or the driver should own the write, and
   what an adopter without the kickoff skill gets.

B. Forked and deferred specs.
1. What `--check-specs` prints and decides today, and the existing reader that knows a FORKED spec and a DEFERRED status.
2. Where in `--dispatch` the slow spec-token check runs, and the cheapest earlier place that can refuse a deferred spec.
3. Every caller that parses the output or the exit code of `--check-specs`, so that naming more does not break one.

Test each candidate in a scratch repository under `%TEMP%` with a short path. Read no live run.
