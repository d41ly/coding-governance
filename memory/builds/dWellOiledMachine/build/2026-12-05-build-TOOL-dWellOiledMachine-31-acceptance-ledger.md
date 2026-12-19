# TOOL-dWellOiledMachine-31 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-31
**Caused-by:** TOOL-dWellOiledMachine-31

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-06 at base `738a8c649` with this pass's change applied, by the unit's own commands
over the tree, over scratch fragments under the run's scratchpad, and over fixture repositories under
`%TEMP%` (`C:/Temp/d31p`, `C:/Temp/cw31`). The section 7 `New arm:` lines were written, not run: their
RED-first observations, and the legs section 7 lists, are owed to the main loop at the close.

Two paths outside the spec's list followed from the change, each declared through `--dispatch --writes`.
`tools/unattended/adopt-unattended.sh`'s wiring arm took any `"key":[` as the event, so a pack row's
`"refusal":[` read as the event of the row after it; an awk probe over the tree's `.claude/settings.json`
and `.claude/hook-packs.json` read gate-guard and stop-guard UNWIRED under the old test and wired under
the capitalised-key test. `tools/unattended/stop-guard.test.sh`'s AC8 case asserted the reason ends at the
continuation sentence, and it now ends with `rule — run-open`; a bash probe of the new expansion, over the
reason as a Windows python prints it with CRLF, was green on that reason and red on the old one. The suite run of both is owed.

**Evidences:** TOOL-dWellOiledMachine-31
- AC1 — `python tools/settings-merge.py --resolve-pack` over five planted fragments exited 2 naming the
  file and the field: a `refuse` pack with no `refusal` (`field refusal`), actor `boss` (`field actor`), a
  remedy holding a newline (`field remedy`), a repeated rule (`field rule`) and a `warn` pack carrying one
  (`field refusal`); a sound one printed `refusal.scratch-root=self · write under the scratchpad`. A python
  probe importing `settings-merge.py` found `read_refusal_actors(tools/roles/role-schema.toml)` equal to
  `REFUSAL_ACTORS`, the `[return.refusal]` actors. Owed: `tools/check-wiring.test.sh` and the settings-merge
  selftest's arms 9b and 9c.
- AC2 — `node dispatch.js PreToolUse` over a scratch table whose refusing pack ends `rule — scratch-root`
  printed `BLOCKED by refuse: refused by refuse.js` then `refusal — refuse · rule scratch-root · actor self ·
  remedy write under the session scratchpad`, exit 2; with `rule — nope` it printed `BLOCKED by dispatch:
  pack refuse failed (its refusal names rule nope, which the pack does not declare) · hook-failure closed`,
  exit 2, and a `{"decision": "block"}` pack's `reason` ended with its refusal line. The base `dispatch.js`
  over the same fixture passed `rule — nope` through as the pack's own refusal: the arm's red. Owed:
  `tools/runtime/dispatch.test.sh`.
- AC3 — the python grade of `check_packs`, lifted from `check-wiring.sh` and run over this tree, printed
  `ok packs — 29 refusal rule(s) over 7 refusing pack(s)` with no UNWIRED line; the figure re-derived at
  the pass is 29, not §4's 28, because scratch-guard's leak-row refusal, written by `leak-rows.js` outside
  the seven sources, declares `process-leak`. Over a scratch repository a declared rule no source spells
  and a source line naming an undeclared rule each printed an `UNWIRED  packs` line naming the pack and the
  rule, a `*.test.*` file and prose `rule — the` were not read, and zero refusing packs printed `unarmed`.
  Owed: `tools/check-wiring.test.sh`.
- AC4 — `git grep -c "rule — "` over the seven sources counts scratch-guard.js 27 (25 sites, the
  `process-leak` emission and `extractRuleLine`'s needle), spawn-guard.js 6, gate-guard.js 2, stop-guard.js
  1 (its two rules on one line), spec-audit-optin.js 2, format-guard.js 1 and handoff.py 1: spawn-guard's rules 6, 7, 9 and the
  spec-audit pack check, gate-guard's ask arm and stop-guard spell each rule once where their sites' text is
  emitted, so the line stays last after the text composed onto it. Planted payloads fed to
  `scratch-guard.js` (`/tmp` redirect, a relative Write target, `tail -f`), `spawn-guard.js` (a cwd in no
  checkout) and `spec-audit-optin.js`, and `renderDeny`, `renderAskDeny`, `renderBlock` and
  `renderBlockReason` called in node, each kept its first line and ended `rule — <rule>`.
- AC5 — `grep -n "refusal —" runtime.md`, run in `help/` over the runtime kit's page, finds the line's shape `refusal — <pack> · rule <rule> ·
  actor <actor> · remedy <remedy>`, and the same section, "Hook packs: one dispatcher entry per event",
  names the five actors `self`, `producer`, `driver`, `owner` and `build:<slug>`.
