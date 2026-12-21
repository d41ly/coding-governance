# TOOL-dWellOiledMachine-1008 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1008

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `68954234e` with this pass's change applied, on node a. Each staged break was made
in the working tree or in process, observed, and undone from a copy.

**Evidences:** TOOL-dWellOiledMachine-1008
**Caused-by:** TOOL-dWellOiledMachine-1008
- AC1 — over a scratch target holding `[nodes.b]` `worktree_root = "D:/w"` and the stated root `E:/s`, the command
  printed `D:/w` for node b's user, `E:/s` for node a's user, and `E:/s` with no user. With no stated root, node a's
  user got the target's `/.claude/worktrees`. `--user nobody-here` and `--node zz` each exited 1 naming the registry.
  Over this repository `--user daily-agent` printed `C:/projects/coding-governance/.claude/worktrees`; at base it
  printed `null`. The new selftest arm's own code, run alone by a probe, passed. It failed with the base's read put back.
- AC2 — the command printed `PASS node-root` with the five answers of the spec's table. With `--user` and `--node`
  taken out of the call it printed `FAIL node-root`: node b got the stated root, and `zz` the default.
- AC3 — the command printed `PASS values`. With the fixture's `GOV_NODE` taken out and none in the environment it
  printed `FAIL values`, the registry refusing `nobody-here`.
- AC4 — the command printed `1 1 1`, and `1 0 0` over the base's file. `node-root` alone read 1.3 s, 1.3 s and 1.4 s
  (PINNED 2026-12-19), so the row is 64.6 + 1.4 = 66.0 s, x1.5 rounded up, 99 (DERIVED).
- AC5 — each `grep -c` printed 1.

**Owed to the close (M6):** the legs of the spec's section 7. Two arms owe their RED-first observation: the
`--answers worktree_root` arm inside the renderer's selftest, and the `node-root` plant as its leg runs it. The
reading of the leg 'runtime workspace fixtures' that replaces the budget row's estimate is owed too.

No deviation was found: each symbol and path the spec cites was read in the code and holds.
