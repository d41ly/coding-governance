# TOOL-dWellOiledMachine-68 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-68
**Caused-by:** TOOL-dWellOiledMachine-68

No merge bar and no self-test suite ran in this pass, and no gate leg: the role hook refused the runlog adopter's
`--check`, the "runlog skill wiring" leg, so the adopters were observed by `--scaffold` alone. No new function
name was coined, so the naming lexicon had nothing to read. The criteria were observed on 2026-12-05 at base
`136fcc525` by the unit's own commands over the tree and over scratch git repositories under `%TEMP%`. The
section 7 `New arm:` line was written, not run: `test_harness` in `tools/runtime/selftest.py` now asserts the
tree's `--check-targets` exits 0 with nothing refused, its predicate probed GREEN over the tree by `python -c`;
its RED-first observation, one runlog row restored to `.claude/skills`, and the legs section 7 lists are owed
to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-68
- AC1 — `git grep -n '"\.claude/skills' -- '*kit.toml'` printed nothing; `python tools/runtime/harness.py
  --check-targets` printed `check-targets: 207 value(s) read, 0 refused`, exit 0, where at the base it printed
  `205 value(s) read, 6 refused`, exit 1 (the two new values are the adopters' `GOV_SKILL_HOME` defaults).
- AC2 — `GOV_SKILL_HOME=.agents/skills bash tools/runlog/adopt-runlog.sh --scaffold`, in a scratch repository
  holding the runlog kit, printed `rendered .agents/skills/runlog/SKILL.md`, exit 0, and with
  the variable unset `rendered .claude/skills/runlog/SKILL.md`; in two seeded repositories holding the
  unattended kit and a conf, `adopt-unattended.sh` rendered `.agents/skills/unattended/SKILL.md` with the
  variable set, its `.gitattributes` line naming `.agents/skills/unattended/SKILL.md`, and
  `.claude/skills/unattended/SKILL.md` with it unset, exit 0 each; no other `SKILL.md` landed in either.
- AC3 — `git grep -n 'to = ".claude/' -- '*kit.toml'` printed the settings row alone,
  `tools/govkit/entries/settings-merge.kit.toml@1bb2cc3c:24`, and `git grep -n 'to = "{skill_home}' -- '*kit.toml'`
  printed seven rows, §4's five and the runlog and unattended rows.
