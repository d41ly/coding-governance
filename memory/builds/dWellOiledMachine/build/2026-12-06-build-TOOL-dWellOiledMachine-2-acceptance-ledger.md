# TOOL-dWellOiledMachine-2 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-2
**Caused-by:** TOOL-dWellOiledMachine-2

The builder ran no merge bar, no self-test suite and no gate leg in this pass but the naming lexicon, which
answered OK for each new function name. The criteria were observed on 2026-12-07 at base `2271c5fe5`, over the
pass's working tree, by running `tools/runtime/next.py` and the commands each criterion names, and the check over
a scratch fixture under the session scratchpad: a repository holding copies of `next.py`, `launch.py` and the
runtime descriptor, the policy kit's `policy.py`, the memory-tree kit's baseline ledger factory and a kit `fx`
of three `[[command]]` rows. The arms written into `tools/runtime/selftest.py` and
`tools/check-microformats.test.sh` were written and not run.

Owed to the main loop at the close:
- the two section 7 `New arm:` lines' RED-first observations;
- AC3's `bash check-microformats.sh` over the template, which is a gate leg;
- the plain `next.py --check-commands` over this tree, the new leg's own command line, which the role's
  scratch-guard refuses.

**Evidences:** TOOL-dWellOiledMachine-2
- AC1 — from `tools/runtime/`, `--fixture --plant steps` exit 0, last line
  `next — item.build.base · unit TOOL-tPos-3 · actor command:build.base · key item.build.base@TOOL-tPos-3#caef6363`,
  the only line opening `next —`; `--plant terminal` exit 0, last line
  `next — none · terminal · the build's state landed is terminal`, the only one; `--plant bad-transition` exit 2,
  last line `next — none · invalid-input · the recorded move planning -> landed on item.plan.input at 36cc5b28 is
  held by no build row`, the only one. `next.py dWellOiledMachine --json` printed one object whose `next_line`
  equals the last line of `next.py dWellOiledMachine`, `next — none · stale-remote · the default branch's
  remote-tracking tip is unread or older than its bound`, the plain output's one `next —` line.
- AC2 — `next.py --tail` with `GOV_BUILD` unset printed `next — none · unbound · no build named` alone, exit 0;
  `--fixture --plant steps --tail` printed the act line alone, exit 0. Every plant of the engine's `PLANTS`,
  run as `--fixture --plant <case>`, ended with exactly one `next —` line; the composite plants that print no
  `position —` line, such as `plan-line`, `boundary` and the `mail-` plants, end
  `next — none · invalid-input · the engine printed no position line`, exit 2.
- AC3 — the template's fence carries the definition once (`grep -c "next — <item tag|none>"` 1, DERIVED), and
  `AGENTS.md` re-rendered by `render_playbook.py --render-scope charter` carries it; read against the gate's
  checks 2 to 10, it holds one joiner, its one pipe inside a placeholder and lowercase placeholders. The run of
  the gate is owed.
- AC4 — over the fixture, `--check-commands --derive` printed `command.fx.bare<TAB>1` alone; with the
  `[[command]]` rows stripped, `--check-commands` printed `0 command(s) · 0 terminal · 0 laggard(s)` and
  `unarmed`, exit 0.
- AC5 — over the fixture, `legacy_ledger.py seed --population next-laggards` armed the list with
  `command.fx.bare`, and `--check-commands` was green, exit 0; the bare row's run file calling the tail made it
  exit 1 naming `command.fx.bare: stale`; a new bare row `bare2` made it exit 1 naming `command.fx.bare2:
  derived, and the list lacks it`. Over this tree the seed armed one name, `command.memory-tree.seen-red`
  (DERIVED), and with that row's `terminal = true` `--check-commands --write` printed `drained 1:
  command.memory-tree.seen-red`; `grep -vc "^#"` over `memory/project/next-laggards.txt` is 0 (DERIVED).
- AC6 — `grep -n "next.py"` matches the build skill's template, the unattended skill's template and the run-open
  block's text in `tools/unattended/messages.json`; `grep -c "next: none - every tracked spec is terminal"` over
  the build skill's template is 0 (DERIVED).
- AC7 — `grep -n "next — none\|terminal = true\|--tail"` over `help/runtime.md` matches each.
