# TOOL-dWellOiledMachine-49 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-49
**Caused-by:** TOOL-dWellOiledMachine-49

No merge bar and no self-test suite ran in this pass. AC1 to AC5 were observed through `tools/runtime/breaker.py
fixture`, the unit's own fixture, over scratch clones under `%TEMP%` (`brk*`), each holding copies of the runtime
and policy kits, a planted pack `fx-guard` and the pack table with the `breaker` pack first. AC6 was observed by a
scratch target under `%TEMP%` (`r49*`) holding copies of `settings-merge.py` and `dispatch.js`, and over this
repository's tracked packs. AC7 by `grep` over the page. On node a (win32), base `116b56c2`, 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1 cites `runtime.refusal-repeats` at `tools/policy/catalogue.toml@e2b2532a:456-461`; the row is at line 498. <!-- PINNED 2026-12-15 -->
- S3 cites `.githooks/pre-commit:17-22` (a `worktree` refusal) and a `codebase-map` leg. At this base the hook's
  work-tree refusal exits before any kit or python resolves, so it is not journaled; its legs are the branch
  guard, the straggler guard, the policy guard, the memory hygiene leg, the red-fix join and the derived legs. Each
  refusing leg names itself: a gate by its file's base name (`guard`, `check-memory-hygiene`, `build_records`,
  `run-gates`), an inline guard by `branch-guard`, `straggler-guard` or `policy-guard`. `.githooks/commit-msg`
  refuses at three exits now, not one: `check-commit`, `commit-keys` (TOOL-dWellOiledMachine-33) and
  `transition-audit`, and each is journaled.
- S7 against S5: S7 requires `remedy-call` on every `self` row and refuses it "on any other", while S5 declares
  the breaker's own `driver` row with `remedy-call` `none`. Both hold under one reading, built here: a call object
  is refused on a row of any other actor, and `none`, a declared absence, is admitted on any row.
- S8 counts the 18 rules TOOL-dWellOiledMachine-31 S5 declares. At this base the `self` rows also stand in
  `tools/runtime/act-binding-early.fragment.json` and `act-binding.fragment.json` (TOOL-dWellOiledMachine-7, the four
  §3 Edges names), `tools/runtime/returns.fragment.json`, `tools/roles/spawn-guard.fragment.json` and
  `tools/roles/return-check.fragment.json`, which §4's Files touched does not list; S7 refuses each of them at its
  next render and `check-wiring.sh`'s `--resolve-pack` read without it, so each gained `remedy-call`. The tracked
  table's `self` rows are 18, and the probe prints `2 probed · 16 none`. <!-- DERIVED -->
- S8, the declared calls: `orientation-card` is the `Skill` call `session-kickoff`, and `role-poll` a `Bash` call
  with `run_in_background` true, its command `git status` a stand-in for "the command". Every other `self` remedy
  names no one tool call (a path that varies per session, a return, a refrain), so it is `none`.
- S5 "registered first on PreToolUse": TOOL-dWellOiledMachine-71's table orders each event's packs by fragment path,
  so the runtime kit's fragment sorts after the hooks and roles kits'. No ordering field was added: a call an
  earlier pack refuses in an ended act is refused all the same, and journaled. The help page says so. The fixture
  writes the table with the breaker first.
- S2: the dispatcher prints what `breaker.py` says ahead of the reason on stderr, so the reason's first line and its
  closing `refusal —` line stay where TOOL-dWellOiledMachine-31 and TOOL-dWellOiledMachine-7 read them.
- S4: the limit is read at every breaker call under an act, so a non-`self` rule's line names the limit in force
  (`1 of 3`); an act whose return already exists keeps it, so the act's return names its first rule.
- The breaker pack is not wired into this repository's tracked settings, as the act-binding packs are not.

Found, and not this unit's to change:

- AC4 and §8 F5: `tools/roles/roles_lib.py#check_refusal_arm` admits the fixture's return, `breaker` and `count` <!-- PINNED 2026-12-15 -->
  ignored (observed `[]`). `check_return` still reads both as fields the template does not name; the arm admitting
  them is owed to TOOL-dBoundRoles-113.
- `tools/unattended/adopt-unattended.test.sh` plants a refusing fixture fragment whose `self` row carries no
  `remedy-call`, so its merger arm now exits 2. The file is outside this unit's declared paths; the fix is
  `"remedy-call": "none"` on that row.

Observed. Every case's process runs under the fixture's CALL_BOUND_S 120, and the whole fixture took 17 s. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-49
- AC1 `--case journal`: under `GOV_ACT` one `class=refusal` line carrying `act=act-0123456789ab`,
  `rule=fx-guard/locked-file` and `actor=self`; with `GOV_ACT` unset, `session=s-own` and no `act`.
- AC2 `--case git-hook`: a copy of this tree's `.githooks/pre-commit`, the hygiene gate planted through the install
  receipt as `fx/fx-gate.sh` exiting 1, refused the commit under `GOV_ACT` and journaled one
  `rule=git:pre-commit/fx-gate` line; with neither `GOV_ACT` nor `CLAUDE_CODE_SESSION_ID` it refused and wrote none.
  A scratch repository under `%TEMP%` (`h49*`) observed the other two hooks: a stub `commit_keys.py` refusing in
  `commit-msg` journaled `rule=git:commit-msg/commit-keys`, and `pre-rebase` with a planted straggler library
  journaled `rule=git:pre-rebase/straggler-rebase`; at a terminal both refused and wrote nothing.
- AC3 `--case trip`: a `Write` of one content, a `Write` of another and an `Edit`; the third printed <!-- PINNED 2026-12-15 -->
  `breaker — open · act-0123456789ab · rule fx-guard/locked-file · 3 of 3 · actor self` and the return existed;
  the first two printed no `breaker —` line.
- AC4 `--case trip`: the act's `Bash` call was refused `BLOCKED by breaker: act act-0123456789ab ended by rule <!-- PINNED 2026-12-15 -->
  fx-guard/locked-file`, its reason carrying `{"outcome": "refused", ..., "actor": "self", "breaker": "open",
  "count": 3}` and closing `refusal — breaker · rule breaker-open · actor driver · remedy ...`; the log gained one
  `rule=breaker/breaker-open` line and the `fx-guard/locked-file` lines stayed 3. <!-- PINNED 2026-12-15 -->
- AC5 `--case actor`: `owner-file`, actor `owner`, refusing once printed `· 1 of 3 · actor owner` and opened; with <!-- PINNED 2026-12-15 -->
  `preset = "strict"` committed, a second act's breaker printed `2 of 2` at its second refusal and nothing at its <!-- PINNED 2026-12-15 -->
  first.
- AC6: the planted pair exited 2 printing `remedy — refused · fx-a/a-file remedy refused by fx-b/b-file` and its
  reverse, and `remedy probe — 3 probed · 0 none · 2 refused`; both renders compared byte-equal to the copies taken
  before; a `self` row without the field exited 2 naming `field remedy-call`. Over the tracked packs, `python
  tools/settings-merge.py --fragment ...` with each tracked row's fragment printed `remedy probe — 2 probed · 16 none
  · 0 refused` in 3 s, and its render changed only the refusal rows of `.claude/hook-packs.json`. <!-- PINNED 2026-12-15 -->
- AC7: `grep -n "refusal-repeats" help/runtime.md` finds the section "The refusal breaker", which names the key, the
  at-once route for another actor, the typed return and `remedy-call`.

Owed at the close, by the main loop: the two `New arm:` lines. `breaker.py fixture --case trip` under `--plant
input-key` and under `--plant no-marker`, each read RED through `tools/runtime/selftest.py#test_breaker`, and the
`DW49 AC6` cases of `tools/runtime/dispatch.test.sh` against a render that skips `--probe-remedies`. Neither plant
was run in this pass.
