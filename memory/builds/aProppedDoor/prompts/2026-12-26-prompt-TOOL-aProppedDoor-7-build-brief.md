# Build brief — TOOL-aProppedDoor-7

**Serves:** journal TOOL-aProppedDoor-7
**Caused-by:** TOOL-aProppedDoor-7

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aProppedDoor/README.md`, and what holds for
every unit is in `memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`.

- See each acceptance criterion red before the change and green after it, by a direct run in a scratch clone. Write both observations into the
  unit's acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aProppedDoor-7` line.
- Never run a self-test suite, a gate or the bar. Put each new arm in the suite the spec names and observe its assertion by hand.
- The node is loaded by other sessions. Bound every command and expect it to be slow; a timeout is no verdict.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such as
  "lines" or "files" carries `PINNED` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
- AC5 takes the live build lease, so the main loop runs it after the merge. Leave it out of the ledger and name it as owed.
