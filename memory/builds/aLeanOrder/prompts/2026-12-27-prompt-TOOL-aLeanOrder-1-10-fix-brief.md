# TOOL-aLeanOrder-1 — the fix pass of closing review round 3

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

The review is `memory/builds/aLeanOrder/reviews/2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round3.md`, the last round the run allows. No blocker. This brief decides every
finding, and each is closed here. Where it and the review name different fixes, this brief wins.

## The owner fixture

`tools/runtime/owner_items.py` asks the question with `--build` alone, so it now gets the start of the run too. That is the wanted answer, and its code stays as it is.
`tools/runtime/owner_fixture.py` was staged for the old one: its world holds a live run of the asking session, and its owner's turn is older than that run's lease.

- `World.write_turns` stamps its turns after the lease of `RUN_STATE`, so the attended cases hold an owner turn inside the run.
- The case with no transcript, in `question-best-effort-recorded`, and the case with no policy kit test the answer outside a run. Their world's run record is put at `HELD` before the ask.
- One new check in `question-best-effort-recorded`: over the live run, an owner turn older than the lease, as the prompt that launched it is, raises nothing.
- Run `question-best-effort-recorded`, `question-no-policy` and one other `question-` case with `--case`, first red over today's fixture, then green. The whole fixture is not run.
- The docstring's sentence on what the planted turn means follows.

## The role texts

`tools/roles/agents/gov-builder.agent.md` and `tools/roles/agents/gov-spec-writer.agent.md` say `handoff.py owner-question --kind fork --build <slug>`. Each role's `budget` rises
by the bytes added, and `render_agents.py --write` renders both. Arm 79's `role` case also requires that every `owner-question` command in `tools/roles/agents/*.agent.md` names
`--build`, seen red with it cut from one.

## The arms

- Arm 41, `leased`: one row asks with `--session <sid>` while the environment names another session, and expects the run's window. `idle`: one row asks with `--session` naming another
  session that has a transcript of its own, and expects no window. Seen red with `a.session` dropped from the call of `read_run_start`.
- Arm 79, `asks`: the arguments of the printed command equal `owner-question --kind fork --build tFix`, besides the run it makes. Seen red with `--kind ratification`, and with the unit id in
  the place of the slug.

## The help strings of the verb

- `--build`: "the build whose attendance override is read, and whose live run gives the default of --since where the session asked about holds it; the policy value without it"
- `--session`: "the session whose turns are read, and that has to hold the run of --build, default this one"
- `--since`: "the run's start, YYYY-MM-DDTHH:MM:SSZ: only an owner turn after it attends; default the lease-utc of the live run of --build that the session holds"

The shell-role row of the suite and a fourth widen record follow where the suite grows. No suite and no bar is run.
