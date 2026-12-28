**Serves:** log TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-8

# Acceptance ledger — TOOL-aProppedDoor-8, the stop guard's refusals start again when the run makes a commit

Node `a`, 2026-12-26. The unit's builder made each observation by a direct run. No suite, gate or bar ran. "The probe" is a script of the pass's
own, kept in the scratchpad: it copies the hook beside a stub driver that prints `verdict: LIVE`, builds a scratch repository under `%TEMP%`
with a run record naming the session, and feeds the hook the payload of a stop. The assertions were written for it and then put into
`tools/runtime/stop-guard.test.sh` as they are. "Before" is the hook at `bafb40d4`, which the unit's base still held. "Broken" names a copy of the
new hook with one line of `measureBlocks` changed.

**Evidences:** TOOL-aProppedDoor-8

- AC1 — `node stop-guard.js` fed a stop — six stops at one commit were refused, `block 6/6` the last; after `git commit --allow-empty` the next was
  refused with `block 1/6`, and its log line held the new commit as `head`. Before, that stop was allowed with `blocks-exhausted`, and the line
  had no `head`. Broken so that the count ignores `head`, it was allowed too.
- AC2 — `node stop-guard.js` fed a stop — the seventh and the eighth stop at that commit exited 0 with nothing on stdout and
  `blocks-exhausted` in the log. Before, the same, since this is what the guard did already. Broken so that an allowed stop ends the count, the
  eighth was refused as `block 1/6`.
- AC3 — `node -e` over `measureBlocks` — 6, 0, 2, 6 and 0 for the five rows, and 8 for a sixth of the pass's own, six at A and two at B with a
  commit that cannot be read. Before, 6, 6, 8, 6, 7 and 8, and the same with the count that ignores `head`.
- AC4 — `node stop-guard.js` fed a stop — with a `.git` that holds no commit the sixth stop was refused with `head` empty, and the seventh was
  allowed with `blocks-exhausted`. Broken so that an empty `head` reads as a new commit, the seventh was refused as `block 1/6`.
- AC5 — `git grep -n 'per run and session' -- tools .unattended.conf memory/guides help` — nothing. The render is 68348 bytes (PINNED) against its row of
  68374 (PINNED). Before, the command printed the template, its render, the two confs and the hook's `NOTE`.

Beside the criteria:

- `readHead` over this pass's own worktree, whose `.git` is a file, gave the commit that `git rev-parse HEAD` gives.
- `head` stands before `session_crons` in the log line, because `read_stop_listing` in `tools/unattended/unattended.sh` takes everything after that key.
- Two older assertions of the suite follow the new key: the order of the keys, and the comparison of three captures, each of which has a
  fixture and so a commit of its own.

Owed to the close, because only a suite observes them: the new arm inside `tools/runtime/stop-guard.test.sh`, those two assertions, and the
suite's floor, raised by the arm's nine (DERIVED).
