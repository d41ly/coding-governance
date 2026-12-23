# The four designs: what the tree says today, and the candidate that won

**Serves:** research TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-1

kind: research-return

Two researchers read the tree at `2199c446a0`, on 2026-12-23. No product file changed and no suite or gate ran. A line number below is
where they read it, so probe it again before an edit.

## Unit 1: a fix pass needs no spec

These live texts contradict the ruling:

| Source | What it says today |
|---|---|
| `tools/playbook/practices.toml`, `[spec]` | only an inline red fix goes without a spec |
| `tools/memory-tree/BUILD-METHOD.template.md` M2, line 35 | a review's minors are batched into a unit |
| M4, lines 144 and 146 | every confirmed finding of the diff review becomes a unit, and a closed spec's correction is a new unit |
| M8, line 283 | fix the blockers in place and carry the rest to the exit, which is the ruling reversed |
| `tools/unattended/VERBS.template.md`, lines 374 to 417, 1577 to 1629 | the exit promotes every finding and counts the units |
| `help/spec-audit.md` line 225, `help/loop.md` line 1916, `tools/loop/loop.toml` line 570 | the same |
| `tools/roles/SKILL.template.md`, lines 67 and 171 | the fix pass itself, for a blocker alone |

`memory/DECISIONS.md` holds the ruling this one replaces, `TOOL-aBatchedMinors-5`, and is owed a row that supersedes it. The
unattended-build prompts dispose of spec-audit findings only, and stay as they are.

What refuses such a pass today:

- An attended build: nothing. aCountedHours ran sixteen repairs this way on 2026-12-23. Each was a review report and a fix brief
  under `prompts/`, the unit set back to INPROGRESS, a commit with that unit's `Pass:` trailer, and the unit closed again.
- An unattended build: `--review` demands `--disposition promote` for every high and minor it is told of, and check 2 then counts
  the units. But `--highs` counts the findings STANDING at the exit. A finding repaired before the round is recorded does not
  stand, so 0 and 0 need no disposition. This was read in the code and not run. It needs no edit to the driver.
- The commit gate admits a commit that names a unit whose spec exists at its first parent. The write gate wants that unit INPROGRESS.

The short record: a `deviation` where the repair departs from the spec, with the cause `review finding`. A `red-fix` serves a red leg
only. A repair that restores what the spec says departs from nothing, and the review report with the fix brief is its record.
No new record kind is needed.

**Picked.** The findings below a blocker are repaired in one fix pass from the review report, before the round is recorded. A blocker is
promoted to a unit. No text speaks of scope that lands on main during a build, and section 11 of the unattended protocol has one byte
free, so the rule belongs in the method and beside the adoption rule in the verbs guide.

## Unit 2: specs for the units that are due

- Two places order the whole roster specced first: M1 to M3 of the method, and the SPEC stage of
  `tools/workflows/unattended-build.template.js`, lines 1733 to 1755. The driver refuses only the unit it is asked for, and
  `build-complete` still refuses a close while a planned unit has no spec, so a unit held back cannot be forgotten.
- A fixture run under node, with stub hooks and three units of which the third had no spec, specced and handed out all three.
- A lower `order` releases a unit once that unit is dispatched or terminal. A `consumes-from` edge releases it only at CLOSED. "Built or
  being built" is the order rule. The edge lives in the spec, so an unspecced unit has only its order.
- The short scope has a home: the authored `roster:units` table of the build README, whose ids `roster_ids` reads.
  The README of aBatchedArm already carries such a row, marked UNSPECCED.

| Candidate | Result |
|---|---|
| The harness holds a later unit back, from the `order` and state it is passed | survives |
| The caller leaves later units out, in text alone | loses: handed the whole roster, the harness specced the third unit |
| The driver prints a new LATER state | loses: the word alone held nothing back, and it needs the first candidate as well as a driver edit |

**Picked.** The first. `later` holds each unit without a spec while a unit of a lower order is not started. Later units get no writer and
no roster row, and come back in a list. An optional `parents` list serves a unit that shares its parent's order.

Three traps. An empty `due` set is refused by name. A call in unattended mode over finished units hands them all out again,
because the DONE filter runs in attended mode only. `next:` names an unspecced unit before a ready one, so the text must say to
build what `start:` names first. An edge whose producer is already CLOSED lacks its `hands-off` end, so the short scope names the parents,
and the parent's writer writes that end.

## Unit 3: two commits a unit

The records commit stands between two passes. It closes unit N and opens unit N+1. The pass commit is the second.

| Records commit | Pass commit |
|---|---|
| the fold of N, N's status, the agent ledger lines, late records, N's prompt files | the code and its docs |
| N+1's status, its dispatch and brief rows, its prompt files, the indexes | its deviation, widen and acceptance records, the kickoff stamp |

- Ten late units of dWellOiledMachine already ran at twenty commits. Units 36 to 39 of aCountedHours took fourteen for four units.
- Two texts cause the extra ones. The `fold` order in `tools/workflows/unattended-unit.js`, lines 802 to 828, asks for a commit of its own.
  The builder prompt runs the bug-class checklist after the commit and then acts on it, which caused two second pass commits.
- `check_commit_message`, `pass_commit`, `deviation_join.py`, `check-pass-order.sh`, `check-brief-recorded.sh` and `routed_commits.py` were
  read, and none refuses the joined commit. Two landed commits, `5d16367ae0` and `341f2725da`, already mix such parts. A records
  commit that touches a product path must spell a whole unit id in its subject.

| Candidate | Result |
|---|---|
| One records commit between two passes | survives |
| Everything rides the pass commit | loses: a pass in its own worktree starts from a commit that must already hold its rows |
| Amend the pass commit | loses: the commit check refuses it, and the pass legs hold the old commit |

**Picked.** The first. A pass built in a worktree of its own also gets the merge commit `pass-tree.sh --merge` makes. That is a third
commit in the history for that unit. The tool writes it, no text orders another, and it stays: a fast-forward would skip the regeneration
the merge performs. The method says so in plain words.

## Unit 4: four texts

| Row | Still wrong | Smallest correction |
|---|---|---|
| 25 | yes | `roles_lib.py` renders the Return line for every role: `Return one JSON object with these fields, in order: …`. It is shorter than today's, and five roles have under 18 bytes free (PINNED 2026-12-23). Then `render_agents.py --write` |
| 26 | yes, outside the texts | every text names the charter's line. The second line comes from Claude Code's own default, so `.claude/settings.json` gains `attribution.commit` with the charter's value. Watch it in a fresh session |
| 27 | yes | the typed builder is told to set its spec to CLOSED, and the guard admits that only for a unit on the session's card. The builder leaves the status alone, and the main loop sets it in the records commit |
| 36, the comment | no | the template already says that at most two units build at once |
| 36, the note | yes | `memory/guides/SESSION-KICKOFF.md` line 228 sends a parallel pass to a clone that hands back a patch. The route is `passBase` and `pass-tree.sh --merge` |

The status change must be in the tree before the next `--dispatch` or `--plan`, because both read it. No gate was found that wants CLOSED
inside the pass commit, and the build is owed a replay of that.

## Not determined

- Whether `--review` takes 0 and 0 after fix passes in a live run.
- Whether the attribution setting changes what a new session is told.
- Whether every leg admits the joined records commit. It was read and not replayed.
