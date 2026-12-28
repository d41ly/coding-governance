# Build brief — TOOL-aGoodNeighbour-1

**Serves:** journal TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1

Build the unit as its spec says, and nothing beside it. The build's rules are in `memory/builds/aGoodNeighbour/README.md`.

- Write the plant first. Run it against the unchanged `tools/playbook/tag_index.py` and see every step fail. Then make the
  change and see every step hold. Then stage the two other breaks the spec's `New arm:` line names, see the step each one
  fails, and restore the file. Keep the printed lines of each run.
- See each acceptance criterion hold, AC5 to AC9 by direct commands. Write the observations, with the command that made each,
  into the acceptance ledger `memory/builds/aGoodNeighbour/build/2026-12-27-build-TOOL-aGoodNeighbour-1-1-acceptance-ledger.md`,
  in the grammar of `memory/HYGIENE.md`, "Acceptance ledger". Give it a `**Serves:** journal TOOL-aGoodNeighbour-1` line.
- Run one fixture plant at a time. Never run a self-test suite, `tag_bundle.py --selftest` among them, a gate or the bar.
- The live index `.git/gov/index-s4.db` is shared by every session on the node. AC9's two commands read and build it as any
  session does. Never delete, reset, collect or vacuum it.
- Never write in another worktree, `ecstatic-merkle-4777b5` above all.
- The node is loaded by other sessions. Bound every command and expect it to be slow; a timeout is no verdict.
- A record cites code as `path#symbol`. A count beside a word such as "lines" or "files" carries `PINNED` or `DERIVED` on its
  line.
- One pass commit, its subject carrying the unit id. Its trailers stand in one block at the end of the message, in this order:
  `Pass: TOOL-aGoodNeighbour-1`, then `Gov-Session: 121e7c99-2624-469b-be1b-e7439b362410`, then the `Co-Authored-By:` line of
  the charter.
