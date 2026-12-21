**Serves:** journal TOOL-dWellOiledMachine-64
**Caused-by:** TOOL-dWellOiledMachine-28

# Brief: spec 64 re-aligned to the tree unit 28 left, mail-notice's message unit moved with the other hooks'

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 28 landed at `997a8f44a` and moved five hooks into the runtime kit: `gate-guard.js`, `stop-guard.js`,
`stall-recorder.js`, `run-lease.js` and, at its rev-8 (§8 F6), `mail-notice.js`. Spec 64 rev-5 was aligned at
`0689e7fa`, before units 21 and 28, and its moves no longer match the tree.

Read at HEAD, before you write:
- the hooks render their messages through `tools/runtime/run-lease.js#loadMessages`, which loads the hooks kit's
  renderer `tools/hooks/render-message.js` through `resolveKitDir` (TOOL-dWellOiledMachine-21 S5), so no
  `tools/runtime/render-message.js` exists and S1's move may already be answered by that port;
- the units sit in `tools/unattended/instructions.toml` under tags `unit.hooks.gate-guard.*`,
  `unit.hooks.stop-guard.*` and `unit.hooks.mail-notice.*` (keys spelled `hooks.`, not `hook.`), there is no
  stall-recorder unit, and the table is `tools/unattended/messages.json`; neither `tools/runtime/instructions.toml`
  nor `tools/runtime/messages.json` exists;
- `tools/runtime/mail-notice.js` renders `hooks.mail-notice.unread`, which S2 as written leaves behind, so until
  unit 64 lands the moved hooks print the renderer's unavailable line in place of their message text, as unit 28's
  builder reported.

### Items

1. S2 moves every unit whose key is `hooks.gate-guard.*`, `hooks.stop-guard.*` or `hooks.mail-notice.*`, spelled as
   the tree spells them, and drops the stall-recorder pattern if no such unit exists.
2. S1, S3 and S4 are re-aligned to the renderer port and the render scope as they stand at HEAD: keep each item
   whose work is still owed, rewrite each whose seam moved, and drop one the tree already answers, saying which and
   why in §9. S4's load probe covers the five moved modules.
3. Every acceptance criterion's command runs against HEAD as written (AC2's grep spells the key as the table does),
   and an acceptance criterion observes that `tools/runtime/mail-notice.js` renders its unread line from the runtime
   table rather than the unavailable line.
4. §4 Files touched names every path the re-aligned items write, and every stale citation moves to `path#symbol` or
   a blob-pinned line.
5. Bump the rev to rev-6 and the date to 2026-12-16, move the base to `997a8f44a`, keep the status DEFERRED, and
   record the revision in §9 citing this brief. Any fork you meet is written in §8 with its options and a
   recommendation, and resolved under M3 in the mark grammar `RESOLVED (agent, 2026-12-16, delegated)`.

### Acceptance

The following checks pass over spec 64:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-64.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-64.md` exits 0.
- `grep -n "mail-notice" memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-64.md` prints S2, S4 and the new criterion.
- `grep -n "hook\.gate-guard" memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-64.md` prints nothing.

### Gates

The spec-token checker and hygiene check 12, over spec 64. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec: spec 28 and spec 21 are CLOSED and frozen.
- No change to what any hook says: only where its message units and table live.
