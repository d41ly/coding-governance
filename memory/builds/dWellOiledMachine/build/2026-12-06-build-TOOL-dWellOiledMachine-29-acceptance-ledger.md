# TOOL-dWellOiledMachine-29 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-29

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, `lexicon OK`, no offender in a path this pass touched). One gate-leg
command did run, early, as a probe of the new row: `python points.py check` printed `26 point(s), 14 adapter(s), 0
finding(s)`; it is the `runtime points registry` leg, still owed to the close (PINNED 2026-12-16). The criteria were
observed on 2026-12-16 at base `db5ff0c88` with this pass's change applied; each fixture repository lived under
`%TEMP%` and was removed, and no `chrome-headless-shell` or debugging Edge process was left behind (PINNED 2026-12-16).

The node: node a, node `v24.22.3`, browser `HeadlessChrome/148.0.7778.96`, the Playwright headless shell that
`resolve_browser` found through the row's `browsers` globs (PINNED 2026-12-16). Edge is installed there too, but
its machine policy refuses DevTools (`DevTools remote debugging is disallowed by the system admin.`), and
Playwright's full `chrome.exe` is refused execution; Chrome is not installed (PINNED 2026-12-16).
`VISUAL_BOUND_SECONDS` stays PINNED at 60: every navigation of the live plants loaded inside it, none timed; the
4 MB atlas page was not measured here, so the spec's under-ten figure stays UNVERIFIED (PINNED 2026-12-16).

Folded by M3, no design change:
- S5's row is `name = "visual-capture"` with `commands = ["visual.capture"]`: points.py requires an adapter name
  to be one tag segment, and `check_command_adapter_row` refuses a row with no `commands` list.
- Its run line is `run = ["{python}", "{tool}", "run"]` with `kit = "runtime"` and `anchor = "visual_capture.py"`,
  the record-door row's pattern: `render_adapter_argv` substitutes only `{python}`, `{prefix}` and `{tool}`.
- `tools/runtime/kit.toml` names every new file under `fixtures/visual/` and `fixtures/conformance/`, since the
  self-test asserts that list equals the files there.
- The `browsers` globs put Chrome, Chromium and the Playwright headless shell before Edge, because a managed Edge
  can refuse remote debugging by policy; the driver fails at once with exit 2 naming that refusal instead of
  waiting out its bound.
- A capture whose scan hits also has its console text redacted in the printed result, so the token the
  screenshot was withheld for is not printed beside it.
- The live `browser` case could not be measured inside an act session on this node: the probe launched claude
  2.1.332 through `run_browser_probe`, and the nested session refused with `Failed to authenticate: OAuth session
  expired and could not be refreshed`, its case deriving `no · served` (PINNED 2026-12-16). So the claude-code
  record's `browser` case is composed, as that synthetic record's `main` is: its Bash result is the live output of
  `bash visual-capture.sh` on node a, its `source` says so, and `harnesses/claude-code.toml`'s `browser` row stays
  `unmeasured`, since nothing synthetic is written into a table. The measured row is owed to a
  `conformance.py run --live --write` on a node whose nested claude authenticates.

**Evidences:** TOOL-dWellOiledMachine-29
- AC1 — `python visual_capture.py --fixture --plant page --live` (run as part of `--fixture --live`) printed
  `visual — plant page · held · exit 0 · HeadlessChrome/148.0.7778.96 · screenshots
  ['814554ae…', '008e5177…']`: two distinct hashes at `1440x900` and `375x812`, each file under the fixture
  repository's `.git/gov/captures/`, `gov-visual marker-2` in the console at both and `fits` `true` at both
  (PINNED 2026-12-16).
- AC2 — `python visual_capture.py --fixture --plant token` printed `visual — plant token · held · exit 0 ·
  screenshot None · scan hit github-token`, with no file added under `captures/` and the console text redacted
  (PINNED 2026-12-16).
- AC3 — `python visual_capture.py --fixture --plant no-browser` printed `visual — plant no-browser · held · exit
  3, the command exit 3 printing 'visual — unrunnable · no browser'` (PINNED 2026-12-16).
- AC4 — `python supervise.py --check-adapters` printed `supervisor: 4 command adapter row(s), 0 refused`, exit 0,
  the `visual-capture` row's class `idempotent`; the `adapter` plant's copy with that row's `class` removed exited 1
  naming `point.command-adapters/visual-capture · no class` (PINNED 2026-12-16).
- AC5 — `python conformance.py run --replay <dir>` over `fixtures/conformance/claude-code-2.1.332` printed
  `browser · yes`, exit 0; over a scratch copy whose browser case's Bash result was a permission refusal,
  `browser · no · served`; over a copy with no browser case, `browser · unmeasured` (PINNED 2026-12-16). The
  conformance arm of the runtime self-test carries no browser case: `selftest.py` is outside this unit's files.
- AC6 — `python visual_capture.py --fixture --plant pinned --live` printed `held · exit 0 · the probe first reads
  True` while the working tree held the second commit; `--plant cache --live` printed `held · first run exit 0,
  second exit 0 · the probe second reads True`, both runs in one browser profile on one port (PINNED 2026-12-16).
- AC7 — `grep -n "visual.capture\|browser" runtime.md` over `help/runtime.md` printed 17 lines, the section
  `## Visual capture: the visual.capture command and the browser row` naming the command and the row
  (PINNED 2026-12-16).

Owed to the close: the `New arm:` line's RED-first observation of `python visual_capture.py --fixture` (a scan
that finds nothing, a `resolve_browser` that returns a missing path as found), and the gates spec 29's section 7
lists: spec tokens, memory hygiene, runtime selftest and runtime points registry.
