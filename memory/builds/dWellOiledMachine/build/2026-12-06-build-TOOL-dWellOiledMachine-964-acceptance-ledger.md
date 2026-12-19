# TOOL-dWellOiledMachine-964 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-964
**Caused-by:** TOOL-dWellOiledMachine-964

The builder ran no merge bar, no self-test suite and no gate leg in this pass. The one exception is the naming lexicon (`lexicon OK`).
The criteria were observed on 2026-12-06 at base `5b27e607c`, over the pass's working tree, and re-observed at
base `a57431fa9` once the change was applied there. The evidence is
probes of `tools/hooks/scratch-guard.js` and the commands each criterion names. The three section 7 `New arm:` lines
were written, not run:
- the DW964 arm of `tools/hooks/scratch-guard.test.sh`
- the DW964 arm of `tools/hooks/format-guard.test.sh`
- the DW964 AC6 arm of `tools/lib/resolve-python.test.sh`

Owed to the main loop at the close:
- each arm's RED-first observation
- the suites' floors
- the legs section 7 lists

**Evidences:** TOOL-dWellOiledMachine-964
- AC1 — re-observed at base `a57431fa9` with spec rev-2's command: `{ sed '/^function loadMessages(/,/^}/d'
  tools/hooks/scratch-guard.js; cat tools/hooks/leak-rows.js tools/hooks/format-guard.js; } | grep -nE …`
  printed nothing (grep exit 1). Liveness: the same grep over `tools/hooks/scratch-guard.js` read whole counts 1
  line (PINNED 2026-12-06), the `BLOCKED by` fallback inside the `loadMessages` byte copy that the `sed` drops.
  The first pass's reading, one line at that fallback, is what rev-2 amended.
- AC2 — a `node -e` probe read 73 `renderRefusal('`/`renderMessage('` key literals from the three sources. Every
  one was a key of `tools/hooks/messages.json`, none was missing, and each of the sixteen rules of section 4 was spelled by at least
  one `renderRefusal` literal.
- AC3 — `python tools/playbook/render_playbook.py --check-render --scope messages` exited 0, and
  `python tools/playbook/instruction_units.py schema` printed `105 row(s) · 0 red` and exited 0.
- AC4 — a `node` probe fed `tools/hooks/scratch-guard.js` a Bash payload writing under `/tmp`. It exited 2, and its
  stderr opened `BLOCKED by scratch-guard:`, carried the target and ended `rule — scratch-root`. In a scratch fixture
  repository with a `.memory-tree.conf` that sets `MEMORY_ROOT` and `ROUTED_PATHS`, a `SubagentStart` payload with no `session_id` printed an
  `additionalContext` that named no unit and held no `rule — ` line.
- AC5 — the AC4 Bash probe ran against a scratch copy of the kit at `<fx>/hooks/`. With `messages.json` absent, it exited 2,
  naming `message hooks.scratch-guard.scratch-root.deny unavailable` and ending `rule — scratch-root`. With
  `render-message.js` absent, it exited 2, naming `render-message.js not loaded`.
- AC6 — the `diff <(sed -n '/^function loadMessages(/,/^}/p' …)` of `tools/unattended/run-lease.js` against
  `tools/hooks/scratch-guard.js` printed nothing (exit 0).
- AC7 — `grep -cE 'include = \["(messages\.json|instructions\.toml)"\]' tools/hooks/kit.toml` printed `2`.
