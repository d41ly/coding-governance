# TOOL-dWellOiledMachine-14 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-14
**Caused-by:** TOOL-dWellOiledMachine-14

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon excepted (`lexicon OK`,
and `--suggest` OK for each new function name). The criteria were observed on 2026-12-05 at base `2c49eaee2`
by the unit's own CLIs over the tree and over fixtures in the run's scratch and under `%TEMP%`: `harness.py`
over the shipped tables, a fixture table and two planted descriptor roots; `govkit.py plan --kits lexicon` over
four fixture repositories, one with no commit, each committing its `.governance/policy.toml` but that one; and
the lexicon adopter in a fixture repository holding a copy of the kit. The section 7 `New arm:` lines were
written, not run: `test_harness` in `tools/runtime/selftest.py` and `check_skill_home` in
`tools/govkit/selftest.py`; their RED-first observation and the legs section 7 lists are owed to the main loop
at the close. `--check-targets` was seen refusing all fifteen Skill literals of the five S7 kits before their
descriptors were re-pointed, and six after.

**Evidences:** TOOL-dWellOiledMachine-14
- AC1 — `harness.py --check` printed `harness: 2 table(s), 0 refusal(s)`, exit 0; over a fixture table of a
  `teleport` row, a measured `browser` row with no `binary-version` and two `permission-request` rows at
  `2.1.332`, it printed the three refusals `name is not one of CAPABILITY_NAMES`, `a measured row carries no
  binary-version` and `a second row for permission-request at version 2.1.332`, then `1 table(s), 3
  refusal(s)`, exit 1.
- AC2 — `harness.py capability claude-code permission-request` printed `yes · 2.1.332 · 2026-12-04`, exit 0;
  `capability codex preset-session-id` printed `unmeasured`, exit 1, as did claude-code's
  `subagent-stop-owner-stopped`, which carries the spike's date and version.
- AC3 — `grep -c 'point = "point.harness-adapters"' tools/runtime/points.toml` printed `2`, the file holds
  `name = "point.harness-adapters"`, and `check_adapter_grant` returned None for both rows and `check_points`
  no finding, read in process because `grants.py --check` and `points.py check` are gate legs.
- AC4 — `plan` into a fixture whose committed policy sets no `runtime.harnesses` printed
  `.claude/skills/lexicon/SKILL.md` and `.gitattributes:.claude/skills/lexicon/SKILL.md`, exit 0, and so did a
  fixture with no commit; with `GOV_HARNESS_TABLES` naming a directory whose claude-code table reads
  `skill = ".agents/skills"`, it printed `.agents/skills/lexicon/SKILL.md` and its `.gitattributes:` pin, and
  `target_context` resolved both outcome probes to `.agents/skills/lexicon/SKILL.md`.
- AC5 — `runtime.harnesses = ["codex"]`: `plan` exited 2 printing `install kind skill is declared by none of
  the harnesses codex`; `["claude-code", "gemini"]`: exit 2 printing `runtime.harnesses names gemini,
  unregistered at point.harness-adapters`; neither printed a row.
- AC6 — `harness.py --check-targets` over the tree printed six refusals, `tools/runlog/kit.toml:52`, `:87`,
  `:137` and `tools/unattended/kit.toml:78`, `:222`, `:496`, and `205 value(s) read, 6 refused`, exit 1; the
  tree's exit 0 is unit 68's AC1 (F5). A planted `to = ".claude/skills/fx/SKILL.md"` was refused at
  `tools/fx/kit.toml:3`, and the policy kit's generated `path` planted as `.claude/elsewhere.json` at
  `tools/policy/kit.toml:71`; a `to` spelled over a multi-line array was refused as a value the line scan did
  not read.
- AC7 — `GOV_SKILL_HOME=.agents/skills bash tools/lexicon/adopt-lexicon.sh --scaffold` in a fixture
  repository rendered `.agents/skills/lexicon/SKILL.md`, exit 0; `git status` showed it and `.lexicon.conf`
  alone, and no `.claude` directory existed.
- AC8 — `grep -n "runtime.harnesses" help/runtime.md` found line 58, the heading of the
  section S9 adds, and line 87, its paragraph on the key.
