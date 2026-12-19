# TOOL-dWellOiledMachine-37 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-37
**Caused-by:** TOOL-dWellOiledMachine-37

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose
`--suggest` answered OK for each new name, and whose `--offenders` listed none in `preflight.py`. The criteria were
observed on 2026-12-13 at the pass's base `18890fbd2`, over the pass's working tree, by `python
tools/runtime/preflight.py --fixture --plant <case>`, each plant over one scratch fixture under the host temp
directory: a repository on `main` whose one commit sets `runtime.secret-home` to `env-injected` and whose project
settings wire the dispatcher's `PermissionRequest` entry, a planted home, and a stub `claude` first on PATH.

Folded by M3, none a design change:
- S2's environment clause and its argv clauses cannot trip through `launch_act`: it runs the preflight on the
  environment `derive_launch_env` built, which drops every `CLAUDE_*`, and its argv carries no skipping flag. AC1's
  flag and `CLAUDE_CODE_SIMPLE=1` cases therefore call `check_launch_preflight` directly on a clean launch's argv
  and environment with the case added, as AC2 does; a case that passed would start the stub. The settings-file cases
  launch through `launch_act`.
- The hook configuration S3 reads is the workspace's `.codex/hooks.json`, in the shape of Claude's `hooks` table,
  and a hook's file is the first argument of its command that names a file, the command itself where none does. The
  trusted set is every SHA-256 hex digest the store's file holds.
- The user settings and plugin files are read from the launch environment's home (`USERPROFILE` first on Windows),
  this process's home where it carries none; a plugin is enabled where any source enables it. The managed file is
  read at the documented per-platform paths.
- `run_with_credentials(start, classes=None, refs=None)`: `classes` None reads `runtime.act-auth`, and a class with
  no reference in `refs` reads the reference of its own name, which `--live` uses.
- `policy.py get` falls back to a valid earlier revision of the policy file, so AC4's api-key-first case reads a
  repository whose only revision is the refused one.
- `launch.py` imports `preflight.py` inside `launch_act`, so a copy of `launch.py` alone, as
  `selftest.py#build_next_repo` makes, still imports.
- `policy fixtures` gains no case here: the `--dispatch` that would have declared `tools/policy/check_policy.py`
  refused on a sibling spec's token check, so the §7 arm on that file is owed to the close.

**Evidences:** TOOL-dWellOiledMachine-37
- AC1: `--plant skip`: the clean launch started the stub; `--bare`, `--safe-mode`, `--dangerously-skip-permissions`,
  `--permission-mode bypassPermissions`, `--setting-sources user` and `CLAUDE_CODE_SIMPLE=1` each printed
  `launch — refused · skip · <flag or variable>`; the project file holding `disableAllHooks: true`, the local file
  allowing `Bash(git fetch *)` and the user file adding `python second.py` on `PermissionRequest` each printed
  `launch — refused · skip · <file> <key>`; the user file's hook started with `python second.py` in `admit_hooks`,
  and the same file with `disableAllHooks: true` was refused. With `check_launch_preflight` and the filter stubbed
  out, the skip, env and trust plants printed 14 FAIL lines (PINNED 2026-12-13).
- AC2: `--plant trust`: the shipped `codex.toml` holds `hook-trust-store` `unmeasured`, and a direct call refused,
  `launch — refused · untrusted-hook · the codex hook-trust-store row is unmeasured …`; a table planted under
  `GOV_HARNESS_TABLES` naming a store with both wired hooks' hashes raised nothing; `hook-a.py` with one byte
  appended was refused naming it.
- AC3: `--plant env`: a parent carrying `CLAUDE_CODE_MESSAGING_TOKEN`, `CLAUDE_CODE_ENTRYPOINT`,
  `CLAUDE_CODE_SESSION_ID` and `ANTHROPIC_API_KEY` launched a stub whose recorded environment held none of them and
  held `PATH`, and no parent name outside `LAUNCH_ENV_ALLOW` but `GOV_SESSION_KIND`, which `launch_act` adds.
- AC4: `--plant credentials`: `setup-token` absent, expired and rejected each printed its line and
  `credential — oauth-shared · started`; transient twice printed two `credential — setup-token · transient` lines
  and `credential — setup-token · started`, `RESUME_ATTEMPTS` reading `6` before and after, and the stub's
  `CLAUDE_CODE_OAUTH_TOKEN` hashing to the value planted in `GOV_SECRET_FX_SETUP_TOKEN`; a third transient failure
  moved on; no class left printed `launch — refused · no-credential`; a policy listing api-key first refused,
  `launch — refused · act-auth · … "api-key" must be last …`, before any class; `git grep -n ".credentials.json" --
  tools` exited 1 with no line. With `AUTH_TRANSIENT_ATTEMPTS` set to 0 the transient cases failed. The live arm
  was not run: it launches real sessions, and this node's store was not inspected.
- AC5: `python policy.py check` and `get runtime.act-auth`, in a scratch repository whose only commit sets
  `["api-key", "setup-token"]`, exited 2, `runtime.act-auth: "api-key" must be last`; `[]` exited 2, `[] is refused:
  this set is never empty`; `["setup-token", "api-key"]` exited 0 and `get` printed both.
- AC6: `--plant pointer`: a worktree added with `worktree.useRelativePaths=false` held an absolute `.git` pointer;
  after the launch it read `gitdir: ../r/.git/worktrees/w` and the stub started; with both pointers written absolute
  again and a `git` first on PATH that exits 129 on `--relative-paths`, the launch printed
  `launch — refused · worktree-pointer · <w>/.git holds an absolute path, and git worktree repair --relative-paths
  failed: …`; a workspace outside any repository was refused.
- AC7: `grep -n "env-injected\|LAUNCH_ENV_ALLOW\|untrusted-hook" runtime.md`, run in `help/`, names each: `env-injected`,
  `LAUNCH_ENV_ALLOW` and `untrusted-hook` in the new section on the launch preflight.
- Callers, by a scratch probe: a copy of `launch.py`, `preflight.py` and the baseline alone, as `test_launch` makes,
  builds its argv with an empty parent environment; `act.build_act_launch` in a scratch repository returns an
  environment holding `GOV_ACT` and `GOV_SESSION_KIND` and neither `ACT_STUB_PID` nor `CLAUDE_CODE_SESSION_ID`; the
  spike fixture repository is refused with no admission and passes with its capture hook admitted.
