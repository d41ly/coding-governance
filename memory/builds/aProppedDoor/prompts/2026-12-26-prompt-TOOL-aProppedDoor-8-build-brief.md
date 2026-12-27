# Build brief — TOOL-aProppedDoor-8

**Serves:** journal TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-8

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aProppedDoor/README.md`, and what holds for
every unit is in `memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`.

- Every other unit is built. Read the files the spec names as they stand: units 5 and 4 changed `tools/unattended/PROTOCOL.template.md`, its
  render, `.unattended.conf` and `help/runtime.md` after the spec was written.
- The protocol's size row has a few bytes left and is not raised. The replacement text the spec names keeps the length.
- The stop guard is live on this node, from the trusted copy that the default branch gives and not from your worktree. Feed payloads to your
  own copy by hand, in a scratch repository, and never write to this repository's own `unattended` sidecars.
- See each acceptance criterion red before the change and green after it, by a direct run in a scratch clone. Write both observations into the
  unit's acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aProppedDoor-8` line.
- Never run a self-test suite, a gate or the bar. Put each new arm in the suite the spec names and observe its assertion by hand.
- No new `$(printf …)` or `$(echo …)` in a shell file: the scan of forks spent on builtin work holds each file to its count.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such as
  "lines" or "files" carries `PINNED` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
