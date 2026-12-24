**Serves:** log TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

# Acceptance ledger — TOOL-aBusyIdler-2, the policy reader keeps each successful read for the life of its process

Node `a`, 2026-12-24. The unit's base is `a5ec060d9d`, the merge that brought TOOL-aSharedAnswer-1 onto the branch.
The builder took every reading below in its pass, before the commit that carries this record.

**Evidences:** TOOL-aBusyIdler-2

- AC1 — `node tools/roles/spawn-guard.js` under `starts-trace.js` — a scratch worktree at `a5ec060d9d`, named by
  `CLAUDE_PROJECT_DIR`, held the reader of `c98353bda3` and the built one in turns. One admitted `Agent` payload, the
  builder's own handoff, was sent to each. All six runs exited 0. PINNED 2026-12-24:

  | Pair | Starts, old reader | Ending in `policy-shim.sh landed` | Guard | Starts, built reader | Ending in `policy-shim.sh landed` | Guard |
  |---|---|---|---|---|---|---|
  | 1 | 13 | 2 | 3.7 s | 8 | 1 | 1.6 s |
  | 2 | 13 | 2 | 3.3 s | 8 | 1 | 4.2 s |
  | 3 | 13 | 2 | 3.8 s | 8 | 1 | 2.0 s |

  The load moved the times, and in pair 2 the built reader was the slower. The counts did not move. An earlier payload
  whose handoff had gone stale was refused by rule 6 under both readers, at 8 starts each, and is not counted.
- AC2 — `read-once-probe.js` — `diff` of the stdout before the edit and after it printed nothing. After the edit stderr
  gave the checkout, landed, mirror and ids starts of the spec's table: fresh 2, 1, 1, 1 · stale 2, 1, 1, 1 · no
  checkout 3, 1, 1, 1 · shim refuses 2, 2, 1, 1 · no mirror 2, 1, 2, 2 · no ids 2, 1, 2, 2.
- AC3 — `python tools/policy/check_policy.py --fixture mirror-landed-once` — the case was written first. On the reader
  of `a5ec060d9d` its four new count lines alone were WRONG, at 3 `rev-parse` starts for the repository, 4 for the kit's
  directory and 3 of each `cat-file` form: 122 assertions, 4 wrong, exit 1. On the built reader they read 1, 1, 2 and
  2: 122 assertions, 0 wrong, exit 0. A copy of the built reader that also keeps a mirror read that is not `whole` read
  1 for each `cat-file` form: 2 wrong.
- AC4 — `grep -c` — "TOOL-aBusyIdler-2" counts 2 in `tools/policy/policy-mirror.js` and 2 in `tools/policy/README.md`.
  "Each read spawns git" and "const LANDED" each count 0 in the reader.
- AC5 — `git diff --name-only a5ec060d9d -- .claude tools/hooks tools/roles tools/runtime` — it printed nothing.

- seen-red — `policy fixtures` — red `c5816212eb` — green `c5816212eb` — `checkKept` of the mirror read answering true in `readPolicy`, so a failed id read is kept; `mirror-landed-once` then read 2 wrong of 122, the two `cat-file` counts, and 0 wrong restored; the one case run, the whole suite not

OWED until the owner types `slow suites:`: `policy fixtures` whole, both guard self-tests and `runtime selftest`, the slow
suites of the spec's section 6.
