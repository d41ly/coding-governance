# improve — the dossier's prose, for memory/map/features/improve.md

**Serves:** research TOOL-aHonedEdge-1 TOOL-aHonedEdge-2
**Caused-by:** TOOL-aHonedEdge-1

The kit is the judge of build aKeenWhetstone turned into a command. The judge graded the arms of a trial; the command
grades any one commit against its parent and keeps nothing between runs. A second command, `measure.py`, ranks the code
files of a range by where to look for an improvement.

## Constraints & why

**It never writes the caller's repository.** Each git call there reads, carries `--no-optional-locks` and fetches
nothing, so a run cannot refresh an index another session is using. The commit's tree is put into a copy.

**Both copies answer `HEAD` with the parent.** A command that asks git for the revision would otherwise print two
answers for two sides, and the comparison would read them as changed behaviour.

**A gate owes a planted red.** A gate that never fails passes every comparison of its green output, so an edit that
disarms it would look like an improvement. One altered tree on which old and new fail alike is the evidence that the
check still checks.

**What judges a change is never provable.** A test, a fixture, a waiver, a limit, the leg manifest and the kit itself
settle `does-not-apply` from the paths alone, before anything runs.

**Every added statement owes a run.** The judge asked it of one line per added block and of none in a block that
replaced lines, so new code behind a branch no command takes could pass.

**A pick costs commands and no agent.** Git, the source and runs of a file's own commands say where to look. The base is
the range's own, so no baseline is stored and none can go stale.

**A figure that was not taken is null, with its reason.** A run that failed, a file new in the range and a spent budget
would each read as zero otherwise, and the file would rank as if it had been read and found clean.

**A file no command can prove a change to is never picked.** `prove.py` would refuse each change to it, so a look there
could land nothing.

## Shared seams

- `measure_commit` — the object `--json` prints, for a caller that acts on a verdict.
- `measure_range` — the ranked files of a range with their readings, for a caller that aims a look.
- `run_command` and `measure_command` — a Python command run in a copy with its starts, opens per path and lines counted.
- `run_bounded`, `run_tree_kill`, `remove_tree`, `test_held` and `resolve_prefix_token` — carried inline from their
  canonical copies and held to them by the parity table.

## Gaps

- Only Python lines are recorded, so a change to a shell or JavaScript file reads `unproven`.
- A child that is not Python is counted as a start and not followed. The output gives the least number of them.
- A command that moves `HEAD` inside its copy is not put back.
- A definition called only by a name composed at run time is listed as unused.
- A budget in time can cut two runs of one range at different files. The output says when it was reached.
