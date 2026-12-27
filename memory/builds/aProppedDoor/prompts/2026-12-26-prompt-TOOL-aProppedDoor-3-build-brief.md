# Build brief — TOOL-aProppedDoor-3

**Serves:** journal TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-3

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aProppedDoor/README.md`, and what holds for
every unit is in `memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`.

- Units 1 and 2 are built. Read `tools/unattended/unattended.sh#run_open_build` as it stands, and the deviation records of unit 2 under `build/`:
  its order of steps and what it gives back are facts this unit builds on.
- The driver stands at 352 of 352 refusal sites, its ceiling. A new `fail` site needs one merged away, or a raised ceiling with a decision row.
- An opening took three to eight minutes on this node. Set the bound of a run from that.
- Never write to the real `refs/gov/attendance`, and never run `attend` or `unattend` against this repository or its remote. Every record this
  unit makes goes to a scratch clone whose remote is a bare repository.
- See each acceptance criterion red before the change and green after it, by a direct run in a scratch clone. Write both observations into the
  unit's acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aProppedDoor-3` line.
- Never run a self-test suite, a gate or the bar. Put each new arm in the suite the spec names and observe its assertion by hand.
- No new `$(printf …)` or `$(echo …)` in a shell file: the scan of forks spent on builtin work holds each file to its count.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such as
  "lines" or "files" carries `PINNED` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
