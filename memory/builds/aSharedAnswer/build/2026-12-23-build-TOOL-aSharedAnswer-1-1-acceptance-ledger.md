**Serves:** log TOOL-aSharedAnswer-1
**Caused-by:** TOOL-aSharedAnswer-1

# Acceptance ledger — TOOL-aSharedAnswer-1, the mirror's reader keeps the landed revision it found for the life of its process

Node `a`, 2026-12-23. BASE is `c98353bda3` and the built reader is `27d5d2f37c`. The builder ran the new case over
both readers in its pass. The main loop took every reading below again, in a scratch worktree that held the
reader named and nothing else changed.

**Evidences:** TOOL-aSharedAnswer-1

- AC1 — `check_policy.py --fixture mirror-landed-once` — on the reader at BASE the count line was WRONG at 3 starts for
  the repository: 117 assertions, 1 wrong, exit 1. On the built reader it read 1 start: 117 assertions, 0 wrong,
  exit 0.
- AC2 — `check_policy.py --fixture mirror-landed-once` — on both readers both reasons opened `mirror stale at` the
  repository's own landed revision, `94d2f80b` on the built one.
- AC3 — `check_policy.py --fixture mirror-landed-once` — the clone's reason opened `mirror absent at e9c62ada`, its own
  landed revision, in the process that had just kept `94d2f80b` for the repository.
- AC4 — `node <reader>/tools/runtime/dispatch.js PreToolUse` — one `Agent` payload, the builder's handoff, sent in turns
  to the two readers after one unrecorded run. Every run exited 0. PINNED 2026-12-23, on a loaded machine:

  | Pair | `landed` starts at BASE | Guard at BASE | `landed` starts built | Guard built |
  |---|---|---|---|---|
  | 1 | 2 (5.6 s, 4.7 s) | 18.2 s | 1 (6.5 s) | 14.4 s |
  | 2 | 2 (4.2 s, 4.9 s) | 14.7 s | 1 (3.5 s) | 9.2 s |
  | 3 | 2 (3.5 s, 4.1 s) | 12.5 s | 1 (5.1 s) | 9.9 s |
  | 4 | 2 (4.8 s, 6.4 s) | 18.0 s | 1 (8.4 s) | 16.0 s |

  The guard's mean is 15.8 s at BASE and 12.4 s built. The load moves the times, so the count is the steadier figure.
- AC5 — `check_policy.py --fixture mirror-landed-once` — the clone's planted first refusal was thrown as
  `policy: refused · planted`, and the next read started the shim again and answered 2: 2 starts for the clone.
- AC6 — `grep -c "TOOL-aSharedAnswer-1" tools/policy/policy-mirror.js tools/policy/README.md` — 2 and 2, where each
  printed 0 at BASE. `mirror-landed-once` counts 1 in the README, and the old header sentence counts 0.
- seen-red — `policy fixtures` — red `27d5d2f3` — green `27d5d2f3` — the reader of c98353bda3 put back: the count line WRONG, 1 of 117
- seen-red — `policy fixtures` — red `74490a2a` — green `74490a2a` — a reader keyed by the git common dir put in: the worktree line WRONG at 0 starts, 1 of 118

The fix pass `74490a2a3a` closed item L1 of the closing review and changed the case and its README line only. The
main loop ran both of its readings again after the commit. The write gate judged neither of that pass's product
writes, as deviation 1 of this unit records.

The other `mirror-*` cases of `check_policy.py`, one run each by `--fixture` on `27d5d2f37c`: 18 of 19 ended with 0 wrong.
`mirror-worktree-loosened` ended with 1 wrong of 116, `render-message.js not loaded`, and ends the same at BASE.

OWED at the landing: the `policy fixtures` leg whole, which is held, and which that older red will fail.
