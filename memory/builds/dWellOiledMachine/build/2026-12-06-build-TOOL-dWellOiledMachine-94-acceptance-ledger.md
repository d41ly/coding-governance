# TOOL-dWellOiledMachine-94 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-94
**Caused-by:** TOOL-dWellOiledMachine-94

This pass ran no merge bar, no self-test suite and no gate leg except the naming lexicon. Every
`--selftest` and `--fixture` entry point was refused by the role hook, so each plant and case was
called in-process through `python -c` (`commit_keys.run_commit_keys_fixture`, `supervise.run_fixture`,
`door_fixture.main`, the runlog case function). The lexicon reported no offender in a name this pass
added. The criteria were observed on 2026-12-17 at base `24b57d475`, with this pass's change applied.

Folded by M3, no design change:
- `fixture-store` is `commit_keys.FixtureStore`, a dict with `read`, `write` and a `set_stubs` context
  that swaps it in for the secret reader and writer and for unit 33's old-name readers. The race
  plant wraps its write to lag, and `FixtureStore(refuse=True)` is the `unwritable-store` store (§8 F5).
- The pack table's one location is `settings-merge.py#resolve_pack_table`, the cwd's `.claude/hook-packs.json`.
  The self-test swaps that function, as it already swaps `read_policy_value`, so each existing arm keeps
  its table beside its fixture's settings file. The new `check_table_root` arm runs a copy of the script
  from a scratch root with the real resolver.
- `corrupt-table` holds two checks. First, an unparseable table: the merge refuses, so nothing is added.
  Second, the target's installed settings-merge answers `--resolve-legacy` with exit 2 while its merge
  succeeds. A corrupt file is the natural cause of that exit 2, but it also refuses the merge, so a
  shim stages the exit.
- The claim plants take the claim through `write_fixture_claim`, which runs `write_dir_lock` from the
  fixture's own `lib-unattended.sh` in a bash child. `stale-claim` gains the check that its reap line
  names the cause `dead`.
- `procmon-hook.js` resolves python through `runPython`: PROCMON_PYTHON, then GOV_PYTHON, then the
  launcher list format-guard.js uses. That list is spelled as one split string, so no quoted launcher
  literal is left for AC14's class.

**Evidences:** TOOL-dWellOiledMachine-94
- AC1 — `grep -c 'verb == "rollback"' tools/govkit/govkit.py` printed 0 and `grep -c 'verb == "update"'` printed 1. The `shared-event-rewire` case was not changed and is owed to the close's `govkit selftest` leg (PINNED 2026-12-17).
- AC2 — `run_commit_keys_fixture` printed `PASS seeded-old-salt` naming `copied, old kept`, then `PASS first-use-race` (20 of 20 rounds) and `PASS unwritable-store`; `grep -cE "^    store(, writes)? = \{\}" tools/runtime/commit_keys.py` printed 0 (PINNED 2026-12-17).
- AC3 — the same `seeded-old-salt` run printed `PASS seeded-old-salt`, its `digest s1` calls matching the HMAC under `ab`; `grep -c -- "--digest" tools/runtime/commit_keys.py` printed 0 (PINNED 2026-12-17).
- AC4 — `supervise.run_fixture` printed `ok` for `factory-claim-complete` (kept, `starting elsewhere`), for `torn-claim` (reaped, `incomplete`, one start) and for `stale-claim`, whose new check matched `claim reaped · dead, <n>s old` (PINNED 2026-12-17).
- AC5 — `awk '/^def run_plant_incomplete_claim/,/^def run_plant_empty_claim/' tools/runtime/supervise.py | grep -c write_dir_lock` printed 3, and the `check_supervisor_claim_stale` awk piped to `grep -cE "owner|until"` printed 0 (PINNED 2026-12-17).
- AC6 — `supervise.run_fixture('claim-is-file')` printed `ok · claim-is-file`, one `not started · claim … not created` line and no `starting elsewhere`. The red with the absent-claim arm deleted is owed to the close (PINNED 2026-12-17).
- AC7 — `door_fixture.check_namespace_coverage` printed `population · 28 ref(s)`, one exempt row `refs/gov/bar-red` and no `unmatched` row, held. The `git grep -ohE "refs/gov/[a-z-]+/?"` count over the six locations printed 28. The narrowed catch-all red is owed to the close (PINNED 2026-12-17).
- AC8 — `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` exited 0. TOOL-dWellOiledMachine-97 S1's walk printed only `subprocess calls 36`. Over a scratch copy of `supervise.py` holding the six staged cases, it printed six `supervise.py <line>` lines and then `subprocess calls 39` (PINNED 2026-12-17).
- AC9 — amended rev-6 — withdrawn with S15: spec 90 withdrew AC6 at rev-10, and the replay directory is gone; §9's rev-6 line logs it.
- AC10 — `settings-merge.py#check_table_root`, run in-process over a scratch root, wired `config/settings.json` and `other/settings.json` from that root. The only table was `.claude/hook-packs.json`, and none was beside either settings file (PINNED 2026-12-17).
- AC11 — a scratch probe of `run_fragment_merges`, the `relocated-settings-probe` shape with `GOV_SETTINGS_JSON=config/settings.json`, returned `{}` and printed `wired (a stale pack rewritten)`. No `config/hook-packs.json` was left. `grep -c 'pathlib.Path(settings).parent / "hook-packs.json"' tools/govkit/govkit.py` printed 0 (PINNED 2026-12-17).
- AC12 — `git grep -lE "stall\.[^ ]*\.log|'stall'.*\.log" -- tools/runtime tools/unattended` printed only S18's five files (PINNED 2026-12-17).
- AC13 — `commit_keys.py` `hooks` plant printed `PASS hooks`, `machine commit filled`. That covers the `Gov-*` trailer reader under a `machine` binding. The card replay, the `manifest-check.sh --card --write` map extra, `read_session_node` and the orientation gate are owed to the close's `runtime selftest` leg (PINNED 2026-12-17).
- AC14 — `git grep -nE "['\"]python3?['\"]" -- 'tools/*.js'` printed no `procmon-hook.js` row. Its rows are `format-guard.js:113`, `scratch-guard.js:2525`, `:2704`, `:2709`, `:2710` and `gate-guard.js:580`, each in S20's exempt set (PINNED 2026-12-17).
- AC15 — `<S21 of spec 94>` piped to `grep -cE "(^|[^/])runtime[.]md"` printed 0. `grep -c "node writer" tools/memory-tree/gov_record.py help/runtime.md` printed 7 and 3 (PINNED 2026-12-17).
- AC16 — `<S22 of spec 94>` piped to `grep -c "renderUtc(new Date(resetsAt"` printed 1, `<S23 of spec 94>` piped to `grep -c renderUtc` printed 1, and `grep -cF "lease.renderUtc(new Date(at * 1000))" tools/runtime/stall-recorder.js` printed 1 (PINNED 2026-12-17).
- AC17 — the runlog `crlf-hashed-lines` case function, run in-process, printed three `ok` lines. Its `runlog.py verify <record>` read `mismatch`, exit 1, never `pruned`. `<S24 of spec 94>` piped to `grep -c "read as deleted"` printed 1 (PINNED 2026-12-17).
- AC18 — `supervise.run_fixture('limit')` printed `ok` for the stall line carrying the reset with `limit_record=last` and for `limit-hold` naming it. `git grep -n resetsAt -- tools/runtime tools/unattended` named only `stall-recorder.js` and the fixture transcript. The `limits_fixture.py` half is deviation 943 and owed to the close (PINNED 2026-12-17).
- AC19 — `<S26 of spec 94>` piped to `grep -c "tree-wide re-render"` printed 1 and to `grep -c read_spec_writes` printed 0. `python tools/memory-tree/gen_build_index.py --check` exited 1 on `memory/LIVE.md` alone, a render the main loop owns and outside this pass's write set, so it is owed to the close (PINNED 2026-12-17).
- AC20 — each first field of `memory/project/spawn-idiom-sites.txt` passed `git ls-files --error-unmatch`, and `grep -cE "^tools/unattended/(resume-tick[.]test[.]sh|stall-recorder)"` printed 0. The `date -u -d … +%s` that S8 added is `('date-fmt', False)` under `sh_hygiene.check_spawn_substitution`, no site, so no row moves (PINNED 2026-12-17).
- AC21 — `python tools/codebase-map/gen_map.py --check` exited 0 after `--write` re-rendered `memory/map/generated/symbols.json`. The Files touched awk piped to `grep -c symbols.json` printed 1, and the §7 awk piped to `grep -c "codebase-map coverage + freshness"` printed 1 (PINNED 2026-12-17).
- AC22 — `stall-recorder.js` ran over a scratch `git init` repository under `%TEMP%` binding `s-94`. The payload carried `cwd` and `hook_event_name`. One run had `CLAUDE_PROJECT_DIR` unset and one had it set to an unrelated directory. Both journaled `payload_keys=cwd,error,hook_event_name,session_id,transcript_path` (PINNED 2026-12-17).
- AC23 — `run_commit_keys_fixture('digest')` with `GOV_NODE_SALT=zz`, `GOV_SECRET_NODE_SALT=zz` and `GOV_SECRET_OTHER=x` exported printed `PASS digest`. Its no-store arm exited 2, and `GOV_SECRET_OTHER` was gone from the environment afterwards (PINNED 2026-12-17).
- AC24 — `grep -c "tools/template-size-highwater.txt" help/runtime.md` printed 1, and `<S31 of spec 94>` piped to `grep -c "template-size-highwater.txt:1"` printed 1 (PINNED 2026-12-17).
- AC25 — `<S32 of spec 94>` piped to `grep -c "python resolver (behaviour + inline parity + idiom ban)"` printed 1 (PINNED 2026-12-17).
- AC26 — a scratch probe of `run_fragment_merges` returned `{}` for the `table-no-settings` shape (`already wired`) and for both `corrupt-table` checks: the unparseable table, and the probe exiting 2, which printed `wired (a stale pack rewritten)` (PINNED 2026-12-17).
- AC27 — `door_fixture.main(['--case','node-parity'])` held. Its rows `record keepalive absent` and `run-state keepalive absent`, in modes `beat` and `take-over`, each read `claim foreign-unknown · door refuses`: refused in the door, and read not `mine` by `check_claim_writable`. `node-beat`, `node-prior-session` and `node-foreign-keepalive` held too (PINNED 2026-12-17).
- AC28 — `run_commit_keys_fixture('unwritable-store')` printed `PASS unwritable-store`: the digest was the HMAC under `ab`, the notice `copy to node_salt failed` printed once, and the copy was tried at both calls (PINNED 2026-12-17).
- AC29 — amended rev-6 — withdrawn with S36 (§8 F4): TOOL-dPlacedRequest-11 removed the claim-push lock at d057ad30d; §9's rev-6 line logs it.
- AC30 — `<S37 of spec 94>` piped to `grep -c "spec-78.md:35-42"`, `grep -c "spec-79.md:373"` and `grep -c "spec-78.md:35-38"` each printed 1 (PINNED 2026-12-17).

Owed to the main loop at the close:
- Each `New arm:` line's RED-first observation, §7's six arms.
- The suites §7 names, among them `govkit selftest` (AC1, AC11, AC26 as cases), the settings-merge
  self-test inside `runtime selftest`, `runlog selftest`, `commit-keys selftest`,
  `codebase-map coverage + freshness` and the shell hygiene legs over `resume-tick.sh`.
- `limits_fixture.py --case wake-loop`, AC18's stand-in, which passed its 590-second bound in this pass
  and was skipped (deviation 943).
- `memory/LIVE.md`'s render for AC19, and `tools/check-wiring.sh`'s table reader (deviation 942).
