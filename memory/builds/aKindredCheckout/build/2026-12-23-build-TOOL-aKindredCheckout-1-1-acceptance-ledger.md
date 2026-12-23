**Serves:** log TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

# Acceptance ledger — TOOL-aKindredCheckout-1, the mirror's reader finds the kit's place across the worktrees of one repository

Node `a`, 2026-12-23. The pass started from `cbdab87c`, which is BASE `ff414327` plus this build's
records only. Every reading was taken on the working tree holding the unit's change, before its commit.
No merge bar, no held suite and no gate leg but the naming lexicon ran in this pass. The one fixture
case ran alone, three times: on the reader at BASE, on the built reader, and once more after a helper
inside the case was renamed for the lexicon.

**Evidences:** TOOL-aKindredCheckout-1

- AC1 — `check_policy.py --fixture mirror-linked-worktree` — on the reader at BASE the primary's reader
  over the worktree and the worktree's over the primary each printed `2` and were WRONG, both reasons
  holding `mirror stale at 685256f7`: 116 assertions, 2 wrong, exit 1. On the built reader both printed
  `2` with no `mirror stale at`: 116 assertions, 0 wrong, exit 0.
- AC2 — `check_policy.py --fixture mirror-linked-worktree` — after a landing of `presets.toml` alone, the
  primary's reader over the worktree printed `2` with `mirror stale at 47be9774`, the new landed revision.
- AC3 — `policy-mirror.js` — the separate clone's reader over the scratch repository printed `2` with
  `mirror stale at`, on the reader at BASE and on the built one.
- AC4 — `grep -c "common dir" tools/policy/policy-mirror.js tools/policy/README.md` — 2 and 1, where each
  printed 0 at BASE. The count of `mirror-linked-worktree` in the README is 1.
- AC5 — `node <reader>/tools/policy/policy-mirror.js get prompts.author` — with a scratch worktree at
  BASE as the reader, over this worktree, on a machine other sessions were loading:

  | Program | At BASE | With the built reader |
  |---|---|---|
  | the reader | 11.2 s, 9.1 s, both `mirror stale at de682d1f` | 4.7 s, 4.5 s, neither stale |
  | `tools/roles/spawn-guard.js` | 14.2 s, 15.4 s, 12.5 s, exit 0 | 12.2 s, 8.2 s, 4.2 s, exit 0 |

  The load moves the times, so the shim calls of each third guard run were counted too. At BASE there
  were six: `landed`, `get policy-file.on-invalid` and the key's own `get`, for `prompts.author` and
  again for `runtime.agents-in-flight`. With the built reader there were two, one `landed` per key. The
  guard's stdin was the `Agent` payload of the spec writer's handoff, the same in every run.
- seen-red — `policy fixtures` — red `ea90c633` — green `ea90c633` — the reader of ff414327 put back: both cross-worktree reads WRONG, 2 of 116
- seen-red — `policy fixtures` — red `202ac74e` — green `202ac74e` — the reader of ea90c633 put back: the read over a link WRONG with ENOENT, 1 of 117

The main loop watched each break above by running the one case in a scratch worktree, after each commit.
After the fix pass the case holds 117 assertions, and `policy-mirror.js` answers over the junction
`~/.claude/skills/session-kickoff`, where the reader of `ea90c633` threw. The main loop's own guard times,
taken in turns on one payload from the primary checkout and then from a checkout holding the fix, PINNED
2026-12-23 under load: 36.6 s and 19.6 s, 51.4 s and 31.8 s, 34.1 s and 16.0 s.

OWED at the landing: the `policy fixtures` leg whole, which is held.
