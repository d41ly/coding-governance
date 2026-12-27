# Build brief — TOOL-aProppedDoor-4

**Serves:** journal TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aProppedDoor/README.md`, and what holds for
every unit is in `memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`.

- Units 1, 2, 3 and 5 are built. Read `help/open-build.md`, the prompt path in `memory/guides/UNATTENDED-VERBS.md` and
  `tools/unattended/unattended.sh#run_open_build` as they stand, `--attended` included.
- Three size rows have no room: the unattended Skill, the unattended protocol and the kickoff engine. What you add there is paid for there, by
  cutting words that say nothing a reader needs. No row is raised.
- The engine in `skills/session-kickoff/` is live on this node through a junction to the primary tree, not to your worktree. Work in your worktree.
- AC4 starts a reader agent, which only the main loop may do. Leave it out of the ledger and name it as owed. Do write the two questions the
  reader is to be asked, with the opening's text, into `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-reader-trial.md`.
- The kickoff fact of section 4 is the owner's. File the ask with its command and never write `.governance/instructions.toml`. `BACKLOG.md`
  already holds `TOOL-aProppedDoor-9`; `python tools/memory-tree/gov_record.py new ask --build aProppedDoor --family TOOL` numbers the next.
- See each acceptance criterion red before the change and green after it, by a direct run in a scratch clone. Write both observations into the
  unit's acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aProppedDoor-4` line.
- Never run a self-test suite, a gate or the bar. Put each new arm in the suite the spec names and observe its assertion by hand.
- No new `$(printf …)` or `$(echo …)` in a shell file: the scan of forks spent on builtin work holds each file to its count.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such as
  "lines" or "files" carries `PINNED` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
