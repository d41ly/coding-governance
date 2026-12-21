# TOOL-dWellOiledMachine-64 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-64
**Caused-by:** TOOL-dWellOiledMachine-64

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, exit 0, verb offenders 1480 at the pin; the first draft's helper name
`probe_hooks_load` was the one arrival and was renamed `check_hooks_load`). The criteria were observed on
2026-12-16 at base `5f88f4ff9` with this pass's change applied.

Folded by M3, no design change:
- S4's arm is split into `check_hooks_load(<kit dir>)`, which answers the misses of one kit directory, and
  `test_hooks_load`, which runs it over this kit and over the two scratch copies §7's `New arm:` line names, so
  the arm carries its own red cases. The render half always loads the renderer through this kit's own
  `run-lease.js`, with the table read from the directory under check.

**Evidences:** TOOL-dWellOiledMachine-64
- AC1 — `git mv` of the manifest; the `diff` of the base blob `1844b66bbb78`'s unit rows against
  `tools/runtime/instructions.toml`'s printed nothing, and the tag count printed `14` (PINNED 2026-12-16). After
  staging, `git ls-files` names `tools/runtime/instructions.toml` and no unattended manifest.
- AC2 — `python tools/playbook/render_playbook.py --render-scope messages` printed `wrote 1 of 4 file(s)`,
  `wrote tools/runtime/messages.json` and `removed tools/unattended/messages.json` (PINNED 2026-12-16); the
  written table is byte-equal (`cmp`) to the base's `tools/unattended/messages.json`. The gate-guard key count
  printed `4`, and the key-literal loop printed no `MISS` line (PINNED 2026-12-16). The criterion's own
  `--check-render --scope messages` is the `instruction render` leg's command and is owed to the close.
- AC3 — the `node -e` loop printed five `loaded` lines: gate-guard.js, mail-notice.js, run-lease.js,
  stall-recorder.js, stop-guard.js (PINNED 2026-12-16). `check_hooks_load` over a scratch copy with
  `run-lease.js` removed named `stop-guard.js does not load: Error: Cannot find module '…\run-lease.js'`, and
  mail-notice.js and stall-recorder.js the same; over the copy with `hooks.mail-notice.unread` deleted from the
  table it named that key and `mail-notice.js`; over an empty directory it refused the empty population
  (PINNED 2026-12-16).
- AC4 — the `renderRefusal` call printed a first line beginning `BLOCKED by gate-guard: `, a last line
  `rule — run-lease`, and no `unavailable` line (PINNED 2026-12-16).
- AC5 — the planted stamp and card under `%TEMP%/u64a5` printed one `hookSpecificOutput` object whose
  `additionalContext` began `mail — ` and carried `0123456789ab`, with no `unavailable` (PINNED 2026-12-16).
- AC6 — both `git grep`s printed nothing, and `unattended_dissolve.py fixture stop-lease` over an empty
  `%TEMP%/u64a6` printed `fixture — stop-lease · …` and exited 0 (PINNED 2026-12-16).
- After the render, `node tools/runtime/mail-notice.js < /dev/null` exited 0 and the AC4 gate-guard render
  carried its text, so the live hooks loaded with the runtime table in place.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `tools/runtime/selftest.py#test_hooks_load` over its two scratch
  copies, run-lease.js removed and one hook key deleted from the table.
- AC2's `render_playbook.py --check-render --scope messages` (`instruction render`), and the legs §7 names,
  `runtime selftest`, `govkit selftest`, `govkit refusal join` and `recall floor arms` among them; the gate-guard
  and stop-guard suites' lease-deny and block arms, which S6 re-points to the runtime table. The unattended
  kit's self-test suites are waived for this landing.
