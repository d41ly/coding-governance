# TOOL-aWarnedSuite-1 — the owner's typed phrase mints a one-session grant, and one shared refusal block refuses an agent-launched slow suite without it

**Status:** CLOSED · rev-1 · 2026-11-17 · node a · Tier-2 · base a13fb796 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-build-TOOL-aWarnedSuite-1-1-acceptance-ledger.md](../build/2026-11-17-build-TOOL-aWarnedSuite-1-1-acceptance-ledger.md) | journal | — |
| [2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-1.md](../build/2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-1.md) | red-fix | — |
| [2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-2.md](../build/2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-2.md) | red-fix | — |
| [2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-3.md](../build/2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-3.md) | red-fix | — |
| [2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-4.md](../build/2026-11-17-build-TOOL-aWarnedSuite-1-red-fix-4.md) | red-fix | — |
| [2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md) | research | TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3 |
| [2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md](../reviews/2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md) | diff-review | TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3 |

<!-- /gen:spec-records -->

## 1. Goal

Agents start slow self-test suites on their own, and the textual guards miss a launch wrapped in a
script (the build README, "The problem this build exists to solve"). This unit builds the two halves
every later unit rests on. The first half is a `UserPromptSubmit` branch of `scratch-guard.js` that
reads the prompt the owner typed and, on the phrase `slow suites: <name>[, <name>…]` or
`slow suites: all`, appends a grant to a file in the git common dir. The second half is one canonical
shell block, `check_suite_grant` in a new `tools/lib/suite-grant.sh`, that a suite runs first. Under
an agent (`CLAUDECODE` set) it lets the suite start only on a live grant for this suite and this
session. Otherwise it prints a `skipped` line, says what the suite covers and the phrase to type, and
exits with a status no runner reads as green. The owner's own terminal does not set `CLAUDECODE`, so
there the block lets the suite run. Owner rulings: the opt-in is the owner's chat words, and the
refusal is enforced inside each suite (the brief, "Drawn from the session").

## 2. Scope (IN)

- **S1** — A new file `tools/lib/suite-grant.sh` holds the canonical block between the marker lines
  `# >>> check_suite_grant` and `# <<< check_suite_grant`, in the shape `tools/lib/kit-rel.sh` uses
  for `derive_self_rel`. The block defines one function, `check_suite_grant <suite name> <what it
  covers>`, with the contract in §4. Observed by AC3, AC4, AC5, AC6 and AC7.
- **S2** — With `CLAUDECODE` unset or empty, `check_suite_grant` returns 0 at its first line. It runs
  no external command and no command substitution on that path. Observed by AC3.
- **S3** — With `CLAUDECODE` set, `check_suite_grant` returns 0 only when the grant file for
  `CLAUDE_CODE_SESSION_ID` under the suite's git common dir holds a live line naming this suite or
  `all`. Otherwise it prints the two refusal lines in §4 and exits 77. It forks no process on either
  path and reads the grant file once. Observed by AC4, AC5, AC6 and AC7.
- **S4** — `scratch-guard.js` answers a payload whose `hook_event_name` is `UserPromptSubmit`. A
  prompt holding a phrase line in the §4 grammar appends one grant line to
  `<git-common-dir>/suite-grants/<session id>.tsv`. Any other prompt writes nothing. The branch never
  blocks a prompt, prints nothing on stdout, and exits 0 even when it throws. Observed by AC1 and AC2.
- **S5** — The session-directory and common-dir lookup that `renderRouteContext` does inline becomes
  one function, `resolveSessionCommon`, which both `renderRouteContext` and the new grant writer call.
  The session-id shape test `readCard` holds inline becomes the constant `SESSION_ID_SHAPE`, which
  `readCard` and the grant writer both read. The subagent context does not change. Observed by AC10.
- **S6** — `scratch-guard.js` refuses a direct write to a grant file. On Bash or PowerShell, a write
  target that `scanWriteTargets` finds with a `suite-grants/` path segment is refused with exit 2. On
  Edit, Write, MultiEdit or NotebookEdit, the same test is made on the target path. The refusal is its
  own message, not the scratch-root one, and it is checked before the scratch verdict and the write
  gate. Observed by AC9.
- **S7** — A new fragment `tools/hooks/scratch-guard-prompt.fragment.json` wires the branch on event
  `UserPromptSubmit`, matcher `*` and marker `scratch-guard.js`. `tools/hooks/kit.toml` ships it with
  one `[[files]]` rule. Gov's own `.claude/settings.json` is wired by running `settings-merge.py`
  with that fragment, never by hand. Observed by AC11.
- **S8** — The header comment of `scratch-guard.js`, at row G3, and the header comment of
  `tools/unattended/gate-guard.js`, at row D6, each gain one sentence. The sentence names the refusal
  block in `tools/lib/suite-grant.sh` as the backstop for a launch the textual row cannot see. Both
  rows stay as they are. Observed by AC13.
- **S9** — A new page `help/slow-suites.md` documents the phrase, what a grant covers, how long it
  lives, the exemption for the owner's terminal, and how to read a refusal. It carries the docs-leg
  anchor for the new hook member `hook:scratch-guard-prompt`. `help/README.md` gains one index line for
  it. Observed by AC12.
- **S10** — `tools/hooks/scratch-guard.test.sh` gains the arm declared under §7, written and checked
  with `bash -n`, and its `FLOOR_ASSERTIONS` is raised by the arm's assertion count. The arm is owed
  to the owner's opted-in run and is not run by this pass. Observed by AC14.
- **S11** — The codebase map's symbols index is regenerated for the new functions and the new
  constant. NOT OBSERVED — the regeneration is a generated-file refresh whose own leg grades it at
  the close, and no criterion of this unit adds anything to observe beyond that leg.

## 3. Non-goals (OUT)

- No suite or runner carries the block in this unit, and no parity row is added for it. The parity
  table's non-empty-population arm reds a row with no inline copy
  (`tools/lib/resolve-python.test.sh@2f5c19ea:460`), and the first copy lands in TOOL-aWarnedSuite-2.
  The row lands there with it.
- No derivation of the slow set, no static gate, and no edit to `tools/gate-legs.json`. Those are
  TOOL-aWarnedSuite-2's. This unit does not read `DIRECT_CHECK_BOUND` at all.
- No runner reports exit 77 as `skipped` in this unit. Today `run-gates.sh` reads any non-zero exit
  as `fail` (`tools/run-gates/run-gates.sh@55bfad7a:4100`), which is non-green, so nothing reads a
  refusal as green before TOOL-aWarnedSuite-2 maps it.
- No edit to any instruction carrier that orders a suite run. Those are TOOL-aWarnedSuite-3's.
- No grant for a runner covering the suites it launches. The block offers no inheritance channel.
  Whether a runner passes its grant down is TOOL-aWarnedSuite-2's design.
- No containment. The block and the write refusal stop forgetting, not evasion, as
  `tools/policy/guard.py@a5d4f958:22` states of its own proof. §4 lists what passes them.
- No run of any real slow suite, the merge bar or a self-test suite by this pass.
- No kit version bump. The build bumps kit versions once, after its last move.
- No `additionalContext` on a minted grant. The agent reads the owner's prompt, and a grant that did
  not mint shows as a refusal the first time the suite starts.

### Edges

- **hands-off** `TOOL-aWarnedSuite-2` — the inline copy of `check_suite_grant` in every slow suite and runner, the `check_suite_grant` row of the parity table, the slow-set gate, the runners' `skipped` reading of exit 77, and the fixture-suite staged breaks
- **hands-off** `TOOL-aWarnedSuite-3` — the instruction carriers that say to warn and to run only on the owner's typed phrase, which this unit defines and `help/slow-suites.md` documents

## 4. Design

### What the code does today

`tools/hooks/scratch-guard.js` (blob `7c31933f`) is one script on two events. Its `main` dispatches a
`SubagentStart` payload to `renderRouteContext` (`tools/hooks/scratch-guard.js@7c31933f:1837`) and
every other payload to the PreToolUse checks. `renderRouteContext` takes `CLAUDE_PROJECT_DIR`, else the
payload `cwd`, walks it with `resolveToplevel`, and finds the common dir with `resolveCommonDir`.
`readCard` refuses to join a session id into a path unless it matches `^[A-Za-z0-9][A-Za-z0-9._-]*$`
(`tools/hooks/scratch-guard.js@7c31933f:694`). A subagent's payload carries the parent's
`session_id`, measured in the aRoutedQuill probe record and stated in the header of
`scratch-guard.js`. This session confirms it: this role agent's `CLAUDE_CODE_SESSION_ID` is the
parent session's id, which also names the scratchpad and the orientation card.

`tools/settings-merge.py#merge` writes a fragment's entry under `hooks.<event>` for any event key, in
a group carrying the fragment's matcher. `tools/settings-merge.py#load_fragment` requires a non-empty
`matcher`. `tools/check-wiring.sh#check_fragments` grades every `*.fragment.json` in the hooks kit's
directory against its own event, so a new fragment there is graded with no edit. Its reader expects
each group to open with a `matcher` key (`tools/check-wiring.sh@a6fb9b32:420`), which is why the new
fragment declares `*` even though Claude Code ignores a matcher on `UserPromptSubmit`.
`tools/govkit/govkit.py#run_fragment_merges` wires every landed `*.fragment.json` in an adopter, so
the `[[files]]` rule is the whole adopter change.

`tools/lib/kit-rel.sh` carries `derive_self_rel` between marker lines, and each shipped suite carries
the block inline because `<prefix>/lib/` ships to nobody. `tools/lib/resolve-python.test.sh` holds
each copy to its canonical through `PARITY_ROWS` (`tools/lib/resolve-python.test.sh@2f5c19ea:378`).
`$EPOCHSECONDS` is already this repo's no-fork clock
(`skills/session-kickoff/manifest-check.sh@9b07f9a2:662`).

### Data model

The grant file is `<git-common-dir>/suite-grants/<session id>.tsv`. The hook appends one line per
owner prompt that holds a phrase line:

```text
<epoch seconds> TAB <session id> TAB <names, single-space separated, or the word all>
```

A line is LIVE for a run when its epoch is a digit run, its session id equals
`CLAUDE_CODE_SESSION_ID`, and the run starts no earlier than the epoch and at most 43200 seconds <!-- PINNED -->
after it. 43200 seconds is 12 h, the brief's default. The block alone reads the lifetime, as the <!-- PINNED -->
constant `_csg_life` inside `check_suite_grant`, and the help page points at that constant. The file
only grows on an owner prompt, so it is never pruned.

### The phrase

```text
phrase = *blank "slow suites:" *blank list *blank        ; "slow suites:" matched ignoring case
list   = "all" | name *( *blank "," *blank name )
name   = [A-Za-z0-9] *[A-Za-z0-9._-]
```

The phrase is matched against each line of the prompt, with carriage returns removed. A line opening
with `slow suites:` whose list breaks the grammar mints nothing, so `slow suites: ../x` and
`slow suites: tools/a.test.sh` mint nothing. A list holding `all`, matched ignoring case, mints
`all`. Two phrase lines in one prompt mint one grant line holding the union of their names. A name is
a suite's file name, which is what the block compares and what the refusal prints. A quoted line
(`> slow suites: all`, or the phrase inside backticks) does not open with the phrase and mints
nothing.

### S4 and S5 — the hook branch

In `main`, ahead of the `SubagentStart` branch:

```js
if (data && data.hook_event_name === 'UserPromptSubmit') {
  try { writeSuiteGrant(data, process.env) } catch { /* never blocks a prompt */ }
  return
}
```

`writeSuiteGrant(data, env)` does this, in order:

1. `extractSuiteGrant(data.prompt)` returns the names, `['all']`, or null. Null returns.
2. A `session_id` that fails `SESSION_ID_SHAPE` returns.
3. `resolveSessionCommon(data, env)` returns `{ top, common }` or null. Null returns. This is
   `renderRouteContext`'s first four statements, lifted whole; `renderRouteContext` then calls it.
4. `fs.mkdirSync(path.join(common, SUITE_GRANT_DIR), { recursive: true })`, then one
   `fs.appendFileSync` of the line, its epoch `Math.floor(Date.now() / 1000)`.

`SUITE_GRANT_DIR` is `'suite-grants'`. The block spells the same segment, and the arm in §7 holds the
two to one answer by a round trip: the phrase the block prints, fed to the hook, mints a grant the
block admits. That round trip is the parity check between the writer and the reader.

### S1 to S3 — the block

The sketch below fixes the contract. A builder may restructure it while keeping every rule in this
section. Every local carries the `_csg_` prefix, as `derive_self_rel` prefixes its own with `_dsr_`.

```bash
# >>> check_suite_grant — canonical copy: suite-grant.sh in gov's lib dir (byte-identical; gated)
check_suite_grant() { # <suite name> <what it covers>
  [ -n "${CLAUDECODE:-}" ] || return 0
  local _csg_life=43200 _csg_sid=${CLAUDE_CODE_SESSION_ID:-} _csg_now=${EPOCHSECONDS:-}
  local _csg_here=$PWD _csg_d _csg_g _csg_c="" _csg_l="" _csg_at _csg_s _csg_n
  # 1. the session id must be id-shaped and the clock must read; otherwise refuse
  # 2. the suite's own directory, from $0, made absolute with the builtin cd and back
  # 3. walk up to the nearest .git; a FILE means a linked worktree: read its gitdir line,
  #    then the commondir file beside it; relative paths resolve against the file's directory
  # 4. one read of <common>/suite-grants/<sid>.tsv; a live line naming "$1" or all returns 0
  printf 'skipped — %s · owner opt-in absent\n' "$1"
  printf '  %s covers %s. To let an agent run it in this session, the owner types this line in chat: slow suites: %s\n' "$1" "$2" "$1"
  exit 77
}
# <<< check_suite_grant
```

A carrier calls it once, before any other work: `check_suite_grant "${0##*/}" "<what it covers>"`.

The rules the sketch must keep:

- No external command, no command substitution and no subshell anywhere in the block, so it forks
  nothing on any path. The clock is `$EPOCHSECONDS`, the directory change is the builtin `cd`
  without `-P` (the logical walk `derive_self_rel` records), and every file is read with the builtin
  `read`.
- The grant file is opened once, by one `while read` loop. The `.git` file and the `commondir` file
  are each read at most once, and only in a linked worktree.
- Safe under `set -euo pipefail`. Every expansion has a default and every test sits in a condition.
- A session id that is empty or fails the hook's shape, an empty `$EPOCHSECONDS` (bash before 5.0),
  a directory that cannot be entered, a walk that finds no `.git`, and an absent or unreadable grant
  file each refuse. A refusal is deny by default.
- The walk stops when stripping the last path component no longer changes the path, so a `C:` or
  `/` head ends it.
- The refusal goes to stdout. Its first line is the brief's line byte for byte, its em dash and middle
  dot UTF-8.
- Exit 77 is the refusal status. A runner reads it as not green today (§3) and as `skipped` once
  TOOL-aWarnedSuite-2 maps it.

### S6 — the write refusal

A new function `checkGrantWrite(targets)` returns the first target whose comparable form
(`buildComparablePath`) holds the segment `suite-grants/` at the start or after a `/`, or null. On
Bash and PowerShell it reads `scanWriteTargets(cmd)` and runs first in `main`, before `checkCommand`.
It runs first because a fixture repository under the temp root is inside a sanctioned scratch root,
and the scratch verdict would admit a write there. On the four write tools it reads
`tool_input.file_path`, else `tool_input.notebook_path`, and runs before `checkRouted`. A hit writes
one message naming the target, saying that only the `UserPromptSubmit` hook writes a grant, and
naming `help/slow-suites.md`, then exits 2. A read such as `cat .git/suite-grants/<sid>.tsv` and an
`rm` are not write targets and pass.

### What escapes it, stated as the hook states its other rows

The block and the write refusal stop forgetting, not evasion. These pass them:

- A launch with `CLAUDECODE` cleared, as `env -u CLAUDECODE bash <suite>`.
- A grant written by an interpreter, a heredoc, or a path assembled at run time, none of which
  `scanWriteTargets` reads.
- A program that starts a session with the phrase line in its prompt, such as a `claude -p` launch
  whose prompt quotes the phrase unindented. Today the one `claude -p` launcher in the tree,
  `tools/unattended/resume-tick.sh`, sends a fixed payload that holds no phrase line.
- A suite that does not carry the block, which TOOL-aWarnedSuite-2's gate reds.
- A suite sourced with `.` rather than run, since `$0` then names the caller.

### What the design does not check

- Whether the owner meant the phrase. A phrase line in the owner's prompt mints a grant whatever
  surrounds it.
- Whether the grant file's lines were written by the hook. The block reads any well-formed line.
- Whether `CLAUDECODE` is set for every agent shell. It is set in this session's Bash tool, observed
  today. A harness that stops setting it turns every agent launch into an owner-terminal launch.
- Whether two suites sharing one file name are one suite. The grant names a file name, not a path.
- A clock moved backwards past a grant's epoch reads that grant as not live, which is the refusing
  side.

### Inventory

| Identifier | Kind | Naming cell |
|---|---|---|
| `check_suite_grant` | shell function and marker stem | `sh.function`, lexicon `--suggest` OK |
| `writeSuiteGrant` | JS function | `js.function`, lexicon `--suggest` OK |
| `extractSuiteGrant` | JS function | `js.function`, lexicon `--suggest` OK |
| `resolveSessionCommon` | JS function | `js.function`, lexicon `--suggest` OK |
| `checkGrantWrite` | JS function | `js.function`, lexicon `--suggest` OK |
| `SESSION_ID_SHAPE` | JS constant | no declared cell (`js.constant` is undeclared) |
| `SUITE_GRANT_DIR` | JS constant | no declared cell |
| `tools/lib/suite-grant.sh` | file | no declared cell (`sh.file` is undeclared) |
| `tools/hooks/scratch-guard-prompt.fragment.json` | file, docs member `hook:scratch-guard-prompt` | no declared cell |
| `help/slow-suites.md` | file | no declared cell |
| `slow suites:` | the owner's phrase | not a code name |

Each verdict above is `python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, run
2026-11-17. The lexicon declares only function and type cells, so constants and file names have no
cell to answer in.

### Files touched (estimate)

- `tools/lib/suite-grant.sh` (new)
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard-prompt.fragment.json` (new)
- `tools/hooks/kit.toml`
- `tools/hooks/scratch-guard.test.sh`
- `tools/unattended/gate-guard.js` (header comment only)
- `.claude/settings.json` (written by `settings-merge.py`)
- `help/slow-suites.md` (new)
- `help/README.md`
- `memory/map/generated/symbols.json` (regenerated)

### Alternatives rejected

- **A separate hook script for the grant.** It would need its own copy of `resolveToplevel` and
  `resolveCommonDir`, or a `require` of `scratch-guard.js`, plus a second engine rule. The hooks kit
  already runs one script on several events through several fragments, and the write refusal lives
  in the same file. Extending `main` is the seam.
- **The parity row in this unit.** The table's non-empty-population arm reds a row with no copy, and
  this unit adds no tracked copy. A fixture suite built from the canonical at test time is not tracked
  and so is not in the population.
- **The phrase only as the prompt's first line**, the shape `extract_prompt_marker` in
  `tools/roles/roles_lib.py` reads for an `Agent` prompt. It narrows a program-composed prompt
  minting a grant, but it refuses the owner's natural form ("Go. Then, on its own line, the phrase").
  A line of its own anywhere is the more useful form, and the quoted form still mints nothing.
- **Overwriting the grant file per phrase.** A later phrase would silently revoke an earlier grant
  for another suite. Appending keeps every grant live for its own 12 h, at the same one read.
- **Exit 1 or exit 2 for the refusal.** Exit 1 is a red and exit 2 is a refusal across this repo's
  tools, and a runner could not tell a refused suite from either. 77 is the automake convention for a
  skipped test, and no shell, Python or JS file in the tree exits with it today (`git grep` of
  `exit 77`, 2026-11-17).
- **A grant keyed by worktree.** The brief puts the grant in the git common dir, and a session's
  subagents and worktrees share that dir.

## 5. Production-readiness checklist

- security — the grant path joins a session id only after `SESSION_ID_SHAPE` admits it, in the hook
  and in the block, so `../` cannot reach a path. Names are held to a closed class and never
  interpolated into a pattern; the block compares with a `case` on literal words. The hook writes
  only under the common dir of the session's own repository. A direct agent write to a grant is
  refused by S6. The model is stated in §4 and in the hook header: it stops forgetting, not evasion.
- perf / scale — the block forks nothing (DERIVED from the rules in §4, observed by AC3 and AC7). With
  `CLAUDECODE` unset it costs one test. The hook adds one `node` start per owner prompt, which this
  node pays at 300 to 480 ms (PINNED, the brief's figure, 2026-11-17).
- error / empty / loading states — every failure of the block refuses. Every failure of the hook
  writes nothing and exits 0, so a prompt is never blocked; the owner learns of it from the next
  refusal line.
- observability — the refusal's two lines name the suite, what it covers and the exact phrase. The
  grant file is plain text one line per grant, readable with `cat`.
- risks — `CLAUDECODE` ceasing to be set would open every launch; the help page names the variable so
  the cause is findable. A phrase quoted unindented in a program-composed prompt mints a grant
  (§4).
- testing — the pass probes in §6 against fixture repositories, and the arm in §7, written and
  checked with `bash -n`, owed to the owner's opted-in run.
- migration — none. A repository with no grant file refuses under an agent and runs at a terminal.
  An adopter's `govkit update` wires the new fragment through `run_fragment_merges`.
- user docs — `help/slow-suites.md` and its index line.

## 6. Acceptance criteria

Every probe below is a script under the session scratchpad, run with `bash <probe>`. Each builds a
fixture repository with `git init` under `%TEMP%/<short name>` and removes it at the end. Three names
stand for the new files: `CANON` is `tools/lib/suite-grant.sh`, `FRAG` is
`tools/hooks/scratch-guard-prompt.fragment.json`, and `PAGE` is `help/slow-suites.md`. The fixture
suite is `fxsuite.sh` in the fixture repository. Its first lines are `set -euo pipefail`, the block
extracted from `CANON` with `sed` between its markers, and the call
`check_suite_grant "${0##*/}" "a fixture"`; its last line is `echo BODY-RAN`.

- **AC1** — When `node tools/hooks/scratch-guard.js` reads a `UserPromptSubmit` payload whose `cwd`
  is the fixture repository, whose `session_id` is a fixed UUID, and whose prompt is `go` followed by
  the line `slow suites: alpha-suite.sh, beta-suite.sh`, it exits 0 with empty stdout. The grant file
  for that UUID under the fixture's `.git/suite-grants` then holds exactly one line with three
  tab-separated fields: a digit run within 5 s of the probe's clock, the UUID, and <!-- PINNED -->
  `alpha-suite.sh beta-suite.sh`.
  Red when: the branch is absent and the file is never written, or the names are written comma-joined.
- **AC2** — When the same probe feeds `node tools/hooks/scratch-guard.js` five more payloads, no
  grant line is added and every exit is 0. The payloads are a prompt with no phrase line, the line
  `slow suites: ../x`, the line `> slow suites: all`, the `session_id` `../escape` with a valid
  phrase, and a `cwd` outside any repository.
  Red when: the grammar admits a path-shaped name or a quoted line, or the session-id shape check is
  skipped and a file appears outside `suite-grants`.
- **AC3** — When the fixture suite runs as `env -u CLAUDECODE bash fxsuite.sh` under
  `env SHELLOPTS=xtrace BASH_XTRACEFD=9` with a `PS4` carrying `${BASHPID}`, it prints `BODY-RAN` and
  exits 0, and the trace holds exactly one distinct `BASHPID` value. This is the counting method of
  `tools/gate-lint/fork-count.sh`.
  Red when: the block's first line is moved below a command substitution and a second pid appears.
- **AC4** — When `CLAUDECODE=1` and a valid `CLAUDE_CODE_SESSION_ID` are set and no grant file exists,
  the fixture suite is launched three ways: by a wrapper script run with `bash <wrapper>`, through
  `bash -c 'bash fxsuite.sh'`, and directly by its own path, with its execute bit set and no
  interpreter word. Each launch prints `skipped — fxsuite.sh · owner opt-in absent` as its first
  line, prints a second line ending `slow suites: fxsuite.sh`, does not print `BODY-RAN`, and exits
  77.
  Red when: the block returns 0 on a missing file, or any launch shape reaches the body.
- **AC5** — When the probe takes the phrase from the end of AC4's second line, feeds it as the prompt
  to `node tools/hooks/scratch-guard.js` with that session id and the fixture repository as `cwd`, and
  repeats AC4's three launches, each prints `BODY-RAN` and exits 0. The probe repeats this from a
  linked worktree of the fixture repository made with `git worktree add`, so the walk reads the
  `.git` file and `commondir`.
  Red when: `SUITE_GRANT_DIR` in the hook and the segment in the block differ, or the worktree walk
  resolves the worktree's own git dir instead of the common dir.
- **AC6** — When `CLAUDECODE=1` is set and the grant file holds only one of these lines, the fixture
  suite exits 77 without `BODY-RAN` each time: a live line naming `other-suite.sh`; a live line naming
  `fxsuite.sh` under a different session id, with the file named for the running session; a line
  naming `fxsuite.sh` whose epoch is `$EPOCHSECONDS - 43201`. A live line naming `all` lets it run.
  The probe script writes these lines itself.
  Red when: the session field is not compared, or the lifetime compare is off by its sign.
- **AC7** — When `CLAUDECODE=1` is set and a live grant admits the fixture suite under the AC3 trace,
  the trace holds exactly one distinct `BASHPID`. `grep -c` over the block in `CANON` finds exactly
  one line that redirects from the grant file.
  Red when: the block reads the grant with `$(<file)` or `cat`, which forks on this bash, or reads it
  twice.
- **AC8** — When `bash -n "$CANON"` runs, it exits 0, and sourcing `CANON` with `set -euo pipefail`
  in force defines `check_suite_grant` and prints nothing.
  Red when: the canonical file carries a call line or any statement outside the function.
- **AC9** — When `node tools/hooks/scratch-guard.js` reads three PreToolUse payloads, it exits 2 with
  a message naming `suite-grants` for the first two and 0 for the third. The first is the Bash command
  `printf x >> .git/suite-grants/s` with `cwd` in a temp fixture. The second is a Write whose
  `file_path` is under the fixture's `.git/suite-grants`. The third is the Bash command
  `cat .git/suite-grants/s`.
  Red when: `checkGrantWrite` runs after the scratch verdict and the temp-root target is admitted, or
  a read is refused.
- **AC10** — When the probe feeds one `SubagentStart` payload to the new `tools/hooks/scratch-guard.js`
  and to the copy `git show` prints of it at base `a13fb796`, with this repository as `cwd` and this
  session's id, the two stdout byte streams are identical.
  Red when: `resolveSessionCommon` changes the lookup order, so `CLAUDE_PROJECT_DIR` no longer wins
  over the payload `cwd`.
- **AC11** — When `python tools/settings-merge.py .claude/settings.json --fragment "$FRAG" --check`
  runs after the wiring step, it exits 0. `.claude/settings.json` then holds one `UserPromptSubmit`
  group with matcher `*` whose one command names `tools/hooks/scratch-guard.js`.
  Red when: the fragment omits its matcher and `load_fragment` refuses it, or the wiring is
  hand-written with a command `check_ours` does not join.
- **AC12** — When `python tools/govkit/docs_leg.py --list` runs, its `hook:scratch-guard-prompt` row
  names `PAGE` rather than `listed`. `grep` over `PAGE` finds `slow suites:`, `CLAUDECODE`,
  `_csg_life`, and `skipped —`. `grep` over `help/README.md` finds `slow-suites.md`.
  Red when: the page lacks the anchor and the member is reported undocumented.
- **AC13** — When `grep -n suite-grant.sh` runs over `tools/hooks/scratch-guard.js` and
  `tools/unattended/gate-guard.js`, each prints at least one line inside the file's header comment, at
  row G3 and row D6 respectively.
  Red when: either header is left without the backstop sentence.
- **AC14** — When `bash -n tools/hooks/scratch-guard.test.sh` runs, it exits 0, and `grep` finds the
  new arm's `suite-grants` assertions and a `FLOOR_ASSERTIONS` value above 361.
  Red when: the arm is written with a syntax error, or the floor is left at 361 and a lost arm would
  pass unseen.
  permission: the suite itself is a slow suite; running it is the owner's opted-in act, not this pass's.

## 7. Gates

`scratch-guard self-test` · `agent-cap self-test` · `format-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `check-wiring self-test` · `settings-merge selftest` · `hook destinations self-test` · `govkit selftest` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `docs` · `help page commands`

The suites in that list run once, after the build, and only on the owner's typed phrase.

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC5 AC9 · a phrase payload fed to the hook in a fixture repository mints a grant the canonical block admits, the five non-phrase payloads mint nothing, and the two grant writes are refused; staged red by renaming SUITE_GRANT_DIR in a copy of the hook, by dropping the phrase branch, and by moving checkGrantWrite after the scratch verdict · FLOOR_ASSERTIONS raised by the arm's assertion count

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-17 · initial draft.

## 10. Reuse audit

The seams this unit extends, found by `tools/codebase-map/reuse_lookup.py` and read in source:
`tools/hooks/scratch-guard.js#main` dispatches events, `#resolveToplevel` and `#resolveCommonDir`
find the common dir, `#scanWriteTargets` finds write targets, and `#readCard` holds the session-id
shape. Its own fragments and `tools/settings-merge.py#merge` are the wiring seam, and
`tools/lib/kit-rel.sh` with the `PARITY_ROWS` table of `tools/lib/resolve-python.test.sh` is the
canonical-and-inline-copy seam. The lookup also returned `common_git_dir` in `tools/lib/common_dir.py`,
which runs `git rev-parse` and so cannot serve a block that forks nothing, and `extract_prompt_marker`
in `tools/roles/roles_lib.py`, a first-line marker reader rejected in §4. No stale hit disagreed with
source.

Probes run: `python tools/codebase-map/reuse_lookup.py "owner typed prompt grants permission recorded under git common dir"`
and `python tools/codebase-map/reuse_lookup.py "inline byte-identical shell block refuses suite run without opt-in"`.

Recall terms used: `python tools/memory-recall/query.py "how does the owner opt in so an agent may run a slow self-test suite" --terms "owner opt-in grant slow suite self-test UserPromptSubmit hook scratch-guard gate-guard D6 DIRECT_CHECK_BOUND inline parity"`.
