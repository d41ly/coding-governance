# TOOL-aWarnedSuite-1 — acceptance ledger

**Serves:** journal TOOL-aWarnedSuite-1
**Caused-by:** TOOL-aWarnedSuite-1

No merge bar, no self-test suite and no real slow suite ran in this pass. The criteria were observed
by one probe script under the session scratchpad. It built a fixture repository with `git init`
under the user temp directory, plus a linked worktree of it, and removed both at the end. The fixture
suite carried the block extracted from `tools/lib/suite-grant.sh` between its markers. The probe
passed 31 of 31 checks on the committed code. Its red sides were observed on direct checks. A copy
of the block with one command substitution ahead of it showed two `BASHPID` values under the trace.
A copy of the hook with `SUITE_GRANT_DIR` renamed minted a grant the block refused with 77, where
the real hook's grant let the suite run. The new arm in `scratch-guard.test.sh` is written and
`bash -n` clean. Running it, and its three staged reds, is owed to the owner's opted-in run.

**Evidences:** TOOL-aWarnedSuite-1
- AC1 — `UserPromptSubmit` — the payload with prompt `go` and the line
  `slow suites: alpha-suite.sh, beta-suite.sh` exited 0 with empty stdout. The fixture's
  `.git/suite-grants/<uuid>.tsv` held one line: an epoch within 5 s of the probe clock, the UUID, <!-- PINNED -->
  and `alpha-suite.sh beta-suite.sh`.
- AC2 — `slow suites: ../x` — that payload, a prompt with no phrase line, `> slow suites: all`, the
  session id `../escape` with a valid phrase, and a `cwd` outside any repository each exited 0. The
  grant file still held one line, and no other file appeared under or beside `suite-grants`.
- AC3 — `env -u CLAUDECODE bash fxsuite.sh` — under `SHELLOPTS=xtrace` with `${BASHPID}` in `PS4`
  it printed `BODY-RAN`, exited 0, and the trace held one distinct pid. The same trace over a copy
  with a command substitution ahead of the block held two.
- AC4 — `skipped — fxsuite.sh · owner opt-in absent` — with `CLAUDECODE=1` and no grant file, the
  wrapper launch, the `bash -c` launch and the direct launch by path each printed that first line
  and a second line ending `slow suites: fxsuite.sh`, never printed `BODY-RAN`, and exited 77.
- AC5 — `git worktree add` — the phrase taken from the refusal's second line and fed to the hook
  let all three launches print `BODY-RAN` and exit 0. From a linked worktree, the worktree payload
  wrote the grant under the main repository's `.git/suite-grants`, and the three launches were
  refused before it and ran after it. A hook copy with `SUITE_GRANT_DIR` renamed left the suite
  refused with 77.
- AC6 — `$EPOCHSECONDS - 43201` — a grant line with that epoch, a live line naming
  `other-suite.sh`, and a live line naming `fxsuite.sh` under another session id each exited 77
  with no `BODY-RAN`. A live `all` line ran. So did a line 43199 s old and a last line with no <!-- PINNED -->
  newline. A future epoch and a `../x` session id were refused.
- AC7 — `grep -c` — with a live grant, the traced run held one distinct `BASHPID`, in the main
  repository and in the linked worktree. Over the block's lines in the canonical file, `grep -c` for
  a redirect from the grant path counted exactly 1.
- AC8 — `bash -n "$CANON"` — exited 0 with no output. Sourcing the file under `set -euo pipefail`
  printed nothing, and `declare -F` named `check_suite_grant`.
- AC9 — `printf x >> .git/suite-grants/s` — the Bash payload and the Write payload under the
  fixture's `.git/suite-grants` each exited 2 with a message naming `suite-grants`. The
  `cat .git/suite-grants/s` payload exited 0.
- AC10 — `SubagentStart` — one payload with this repository as `cwd` and this session's id, fed to
  the new hook and to the `git show` copy at `a13fb796`, gave identical 886-byte stdout. That held
  with `CLAUDE_PROJECT_DIR` empty and with it set. With it set and the `cwd` pointing nowhere, the
  output was still 886 bytes, so `CLAUDE_PROJECT_DIR` still wins. <!-- PINNED -->
- AC11 — `UserPromptSubmit` — `settings-merge.py` wired the fragment. A second run with `--check`
  exited 0 and said `already wired`. `.claude/settings.json` holds one `UserPromptSubmit` group,
  matcher `*`, whose one command names `tools/hooks/scratch-guard.js`.
- AC12 — `hook:scratch-guard-prompt` — `docs_leg.py --list` printed that row naming
  `help/slow-suites.md:29`. The page holds `slow suites:`, `CLAUDECODE`, `_csg_life` and
  `skipped —`. `help/README.md` holds `slow-suites.md`.
- AC13 — `grep -n suite-grant.sh` — it printed line 134 of `scratch-guard.js`, inside row G3 of the
  header comment, and line 71 of `gate-guard.js`, inside row D6.
- AC14 — `FLOOR_ASSERTIONS` — `bash -n tools/hooks/scratch-guard.test.sh` exited 0. `grep` found
  the arm's `suite-grants` assertions and `FLOOR_ASSERTIONS=374`, which is 361 plus the arm's 13
  executed rows. A copy with a broken `if` appended failed `bash -n`.
