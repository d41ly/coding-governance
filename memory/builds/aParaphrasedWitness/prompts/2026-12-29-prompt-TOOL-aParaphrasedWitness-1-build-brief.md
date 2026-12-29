# Build brief — TOOL-aParaphrasedWitness-1

**Serves:** journal TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aParaphrasedWitness/README.md`.

- See each acceptance criterion red before the change and green after it, by a direct run. Write both observations into the unit's
  acceptance ledger, with the command that made each. Give the ledger a `**Serves:** log TOOL-aParaphrasedWitness-1` line.
- Observe the new arm red under each of the four breaks its `New arm:` line names, by calling `check_kickoff_facts_moved` directly over a
  scratch directory. Never run the self-test suite, a gate or the bar.
- The owner's edit of `repo.kickoff.f08` reaches the tree after this pass. Fetch its commit into the scratch clone only.
- The node is loaded by other sessions. Bound every command and expect it to be slow; a timeout is no verdict.
- A record cites code as `path#symbol`, or by a line pinned with `python tools/playbook/positional.py pin <file>`. A count beside a word such
  as "lines" or "files", and any duration, carries `PINNED <date>` or `DERIVED` on its line.
- Every script or output kept in the build's folder opens with a `# **Serves:**` line.
