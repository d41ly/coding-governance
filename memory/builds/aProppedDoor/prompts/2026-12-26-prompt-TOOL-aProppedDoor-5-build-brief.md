# Build brief — TOOL-aProppedDoor-5

**Serves:** journal TOOL-aProppedDoor-5
**Caused-by:** TOOL-aProppedDoor-5

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aProppedDoor/README.md`, and what holds for
every unit is in `memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`.

- Units 1, 2 and 3 are built. Read `tools/unattended/unattended.sh#check_opening_writes`, `#run_open_build` and `#check_commit_message` as they
  stand. An attended opening now makes three commits before any work: the opening, the run record and the held record. Each must pass the rule.
- The driver stands at 352 of 352 refusal sites, its ceiling. The new check needs one site merged away, or a raised ceiling with a decision row.
- Declare `RUN_RECORD_CUTOFF="2026-12-28"` in `.unattended.conf`. The close derives it again from the landing day.
- The hooks of this repository are live while you work. Test every hook change in a scratch clone, whose `core.hooksPath` is its own, before the
  pass commit, and never point this repository's hooks at the work tree.
- See each acceptance criterion red before the change and green after it, by a direct run in a scratch clone. Write both observations into the
  unit's acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aProppedDoor-5` line.
- Never run a self-test suite, a gate or the bar. Put each new arm in the suite the spec names and observe its assertion by hand.
- No new `$(printf …)` or `$(echo …)` in a shell file: the scan of forks spent on builtin work holds each file to its count.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such as
  "lines" or "files" carries `PINNED` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
