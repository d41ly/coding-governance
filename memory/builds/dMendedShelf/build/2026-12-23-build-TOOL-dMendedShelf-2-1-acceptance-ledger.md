# TOOL-dMendedShelf-2 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-2
**Caused-by:** TOOL-dMendedShelf-2

Observed by the gov-builder pass on node d, 2026-12-23, over base `b138d21a04`, whose
`tools/hooks/scratch-guard.test.sh` and `tools/hooks/scratch-guard.js` are blobs 2a1ad30d and
13e16cb8, the spec's tip blobs. Each probe read the edited files and the BASE copies `git show
d4406ae1` wrote into the run's scratch. No gate, suite or bar ran in the pass: the scratch-guard
self-test whole, and the new arm's RED-first observation, are the main loop's at the close.

**Evidences:** TOOL-dMendedShelf-2
- AC1 — `node tools/hooks/scratch-guard.js` — `P` piped the four payloads under the suite's fixture environment: each stderr matched its tip pattern and none of the BASE patterns; with `lands at the filesystem root` cut from a scratch copy of `tools/hooks/messages.json`, the empty-var tip pattern no longer matched.
- AC2 — `tools/hooks/messages.json` — a `node -e` read: each tip needle is a substring of its key's text, and no BASE needle is a substring of any key's text; `grep -nF` prints each tip needle on lines 1518, 1714 and 1889 of the suite.
- AC3 — `node -p` — the tip expression printed `true` (spec-class return at 3708, first `readRedLane` at 4113) and the BASE expression `false`; with a `readRedLane` call planted at the top of `checkRouted` in a scratch copy, the tip expression printed `false`.
- AC4 — `hooks.scratch-guard-subagent.dispatched` — a `node -e` render of all twelve `hooks.scratch-guard-subagent.*` texts through `renderMessage`: the route-tail text carries `unit is buildable`, and `A dispatched unit is buildable` and `dispatch row` occur in the dispatched text alone; `grep -nF` prints `A dispatched unit is buildable` on the D-AC5 no-run-state line, 2278.
- AC5 — `sed -i 's/a/b/' a.py` — `P` in a scratch repository under `%TEMP%`: with the tip stub, `gov-builder` exited 2 naming `the shell-write arm threw` and `stub: existsSync throws`, and no `agent_type` exited 0 with an empty stderr; with the BASE stub the `gov-builder` stderr carried `render-message.js not loaded`; `grep -n 'throws on every path'` over the suite printed nothing.
- AC6 — `readCard` — a `node -e` call with a scratch common dir, session `sgtest-wb3` and a stub checker printing the legacy file returned `shown` ending `(legacy card)`; a stub printing a `gov/session-bindings/` path returned no label; the BASE copy returned the bare legacy path.
- AC7 — `grep -nE 'init -q'` — 10 lines (DERIVED from that grep over `tools/hooks/scratch-guard.test.sh` at 5c780306), each carrying `-b main`; under `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=init.defaultBranch GIT_CONFIG_VALUE_0=master` a main-loop `Read` from a linked worktree of the tip-init fixture exited 0 with an empty stderr, and from the BASE-init fixture exited 0 with `driver.reads unread` in its stderr.
- AC8 — `grep -cF '$(run_grant_hook'` — 0 over the edited suite, 2 over the BASE copy; the slice, lines `SGG="$TMP/sgg"` through the last SGR AC8 row run under `set -u`, printed no `unbound variable` line and 27 ok rows, among them SGG AC1 and all eight SGR AC8 phrases; the BASE slice aborted at `sgg_rc: unbound variable`; with the slice's hook a scratch script exiting 3 on every `UserPromptSubmit` payload, SGG AC1 and every SGR AC8 phrase row printed FAIL.
