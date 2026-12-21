# TOOL-dEarlyRed-4 — gate-guard admits a touched kit's slow suite at VERIFYING by writing the session's grant for that suite alone

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 0ce348c9 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-4-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-4-deviation-1.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-deviation-1.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-4-deviation-2.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-deviation-2.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-4-deviation-3.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-deviation-3.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-4-deviation-4.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-deviation-4.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-4-widen-1.md](../build/2026-12-14-build-TOOL-dEarlyRed-4-widen-1.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 |
| [2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md) | diff-review | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |

<!-- /gen:spec-records -->

## 1. Goal

At VERIFYING the main loop owes the suite of every kit its build touched, and gate-guard already
admits a suite there. A slow suite still refuses itself under an agent unless the owner typed a
`slow suites:` line, so an unattended run reaches its close with those suites owed and unrun. This
unit lets a slow suite whose kit the run's diff from its pinned BASE touches run at VERIFYING or
LANDING with no typed line, by gate-guard writing a grant naming that one suite for that session.
Every other suite keeps needing the owner's line, and before VERIFYING gate-guard still refuses.

## 2. Scope (IN)

- **S1** — `resolveRunPhase` returns each matched record's `base:` fact beside its phase, and
  `resolveRepoRoot` returns the worktree's git dir beside its root. Both are additive fields.
  Observed by AC1.
- **S2** — The grant arm in `checkCommand`, as §4 "The grant arm" states: on a suite hit, one inside
  a `bash -c` body included, or a D6 leg, while every matched record's phase is in `PHASES_ALLOW` and
  outside `PHASES_TERMINAL`, each suite file that carries the grant block, whose name holds no
  whitespace and whose kit the record's `base..HEAD` diff touches gets one grant line, and the command
  is allowed as before. Observed by AC1, AC2, AC3 and AC4.
- **S3** — The grant line is the hooks kit's own grammar, written to the file `check_suite_grant`
  reads, as §4 "The grant" states. Observed by AC1 and AC5.
- **S4** — The docs: the header comment of `tools/unattended/gate-guard.js` gains the arm and what
  it does not check; `tools/unattended/README.md`'s gate-guard section; and a section of
  `help/slow-suites.md`, "A touched kit's suite at VERIFYING". Observed by AC6.
- **S5** — The codebase map's `memory/map/generated/symbols.json`, re-rendered with the new
  functions. Observed by AC6.
- **S6** — Arms in `tools/unattended/gate-guard.test.sh`, the `New arm:` lines of §7. NOT OBSERVED
  by a criterion of §6: suite arms, observed red and then green by the main loop at the close.

## 3. Non-goals (OUT)

- No edit of `tools/hooks/scratch-guard.js`, `tools/lib/suite-grant.sh`, `tools/lib/suite_grant.py`
  or any suite's inlined block: the grant is written in the grammar they already read.
- No grant for the self-test runner (row D2), the unattended kit's gate runner (row D3) or the
  flagged bar (row D1): each runs many kits' suites, and a touched kit does not cover the rest.
- No grant for a suite with no `kit.toml` above it inside the repository, such as a root-level
  `tools/<name>.test.sh` or a `.githooks/` suite: it still needs the owner's line.
- No grant before VERIFYING, and none for a session whose branch keys no run-state record.
- No change to the deny rows, their predicate, `PHASES_ALLOW` or the question arm.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### Where the block sits today

`checkCommand` scans hits and D6 candidates, reads the run-state records whose branch fact equals
the worktree's `HEAD` ref, keeps those whose phase is outside `PHASES_ALLOW`, and allows when none
is left (`tools/unattended/gate-guard.js#checkCommand`). `PHASES_ALLOW` holds VERIFYING, LANDING,
LANDED and ABORTED, and `PHASES_TERMINAL` the last two (`tools/unattended/gate-guard.js@dc9a5dc0:166`).
So at VERIFYING the hook allows the suite, and the suite's own block refuses it: under an agent,
`check_suite_grant` admits only a live grant line naming the suite or `all` in
`<common dir>/suite-grants/<session id>.tsv` (`tools/lib/suite-grant.sh@317a3a5d:30`). Only
scratch-guard's prompt branch writes that file today, from the owner's typed line.

### The grant arm

It runs inside `checkCommand` after the phase filter, only where `live` is empty and at least one
matched record's phase is in `PHASES_ALLOW` and not in `PHASES_TERMINAL`, which is VERIFYING or
LANDING, derived from the two lists and typed nowhere new. For each such record:

1. **The suites.** The token of every suite hit the scan returns, and each D6 leg's script word,
   resolved against the payload's `cwd` to an absolute path inside the repository root. The hits are
   selected by their suite kind and never by their row label, since `scanDenyHits` relabels a D4 hit
   inside a `bash -c` body as D5 (`tools/unattended/gate-guard.js#scanDenyHits`), and such a suite
   passes the same five checks after this step as a bare one. A path outside the root, or naming no
   file, is skipped. The manifest is read for D6 only when a candidate exists, as today.
2. **The block.** The file's text holds `check_suite_grant`. A suite without it needs no grant and
   gets none.
3. **The kit.** The nearest directory above the file, inside the root, holding `kit.toml`. None is
   a skip: S2's "every other suite".
4. **Touched.** The record's `base:` fact is 7 to 40 hex digits, and `git -C <root> diff
   --name-only <base> HEAD -- <kit dir>` exits 0 printing a line, spawned with `spawnSync` under a
   10-second timeout and with every `GIT_` variable dropped from its environment. Any failure is a
   skip.
5. **The session.** The payload's `session_id` matches `^[A-Za-z0-9][A-Za-z0-9._-]*$`, the block's
   own shape. Anything else is a skip.
6. **The name.** The file's basename holds no whitespace. The block splits a grant line at tabs and
   its names at spaces, so a tab or a newline in a file name would add a field or a whole line to the
   grant file. Any whitespace is a skip.

A suite that passes all six gets a grant. The arm never denies, never changes the exit code, and
every throw inside it is caught: the hook fails open, as `main` already says.

### The grant

One line, `<epoch seconds> TAB <session id> TAB <suite file name>`, appended to
`<common dir>/suite-grants/<session id>.tsv`, the directory created when absent. The common dir is
the git dir's `commondir` file resolved against the git dir, else the git dir itself, the walk the
block makes. The name is the file's basename, which is what the block compares (`$0`'s, or
`sys.argv[0]`'s in a Python suite). The grant lives the block's twelve hours, so a suite the main
loop re-runs in that session needs none again; a second hit appends a second line, which the block
reads as one more live line and nothing else.

After writing, the hook prints one stderr line, `gate-guard: granted <name> to session <id> — kit
<kit dir> touched since <base8> at <phase>`. Exit 0 with stderr shows the line in the transcript
and changes nothing else.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `readCommonDir` | function: the git dir's common dir | `tools/unattended/gate-guard.js` |
| `resolveSuiteKit` | function: step 3 | the hook |
| `checkKitTouched` | function: step 4 | the hook |
| `writeSuiteGrant` | function: the grant line | the hook |
| `writeTouchedSuiteGrants` | function: steps 1 to 6 over one record | the hook |
| `SUITE_GRANT_DIR` | constant `suite-grants` | the hook |
| `GRANT_GIT_TIMEOUT_MS` | constant 10000 | the hook |

`SUITE_GRANT_DIR` spells the directory scratch-guard spells (`tools/hooks/scratch-guard.js` names
`SUITE_GRANT_DIR`), a second spelling because a kit requires no sibling kit's module; the suite arm
pins the two equal.

### What it does not check

That the session the payload names is the one the suite will read, which the harness sets. That the
kit's diff is the unit's rather than a merge's. A suite launched through a path assembled at run
time, which no row sees. A suite run outside the payload's `cwd` tree. And it grants to any session
on the run's branch at VERIFYING, the lease's holder or not.

### Rollout

Units 4 and 7 both write under `tools/unattended/`; unit 7's module and this hook are different
files, and both write `tools/unattended/README.md`, so they sequence. `help/slow-suites.md` is the
hooks kit's page; a sibling's edit of it is reconciled additively at the merge.

### Files touched (estimate)

- `tools/unattended/gate-guard.js`
- `tools/unattended/gate-guard.test.sh`
- `tools/unattended/README.md`
- `help/slow-suites.md`
- `memory/map/generated/symbols.json`
- `memory/project/shell-role.txt`, the `tools/unattended/gate-guard.test.sh` row: the two arms take the
  suite to about 699 code lines against its row of 635, both PINNED at the pass. The raise is outside
  the pass's write set, so the main loop owes it at the close

### Alternatives rejected

- Rewriting the command through the hook's `updatedInput` to clear `CLAUDECODE`. That is a bypass
  the block's page lists as evasion, and it would free every suite the command starts, a nested
  runner's included.
- A grant for `all`. The narrowest grant is the one suite whose kit moved.
- A grant at BUILDING for a touched kit. The brief keeps every suite out of the passes.
- Editing `check_suite_grant` to read the run-state record. It is inlined byte-identically in every
  slow suite and owned by a sibling session.

## 5. Production-readiness checklist

- security — a new write path: one line appended to a file of the git common dir by a hook. It names
  one suite, the payload's session and the current second; the session id is shape-checked before it
  reaches a path, and the suite name is a basename holding no whitespace. It widens what an agent
  may run at VERIFYING by exactly the suites of the touched kits, the scope the brief prices.
- perf / scale — the arm spawns `git diff` once per kit per hit, only at VERIFYING or LANDING and
  only on a suite hit; every other call costs what it cost.
- error / empty / loading states — every failure is a skip, and the suite's block then refuses with
  its own phrase line, as before.
- observability — the stderr grant line, and the grant line in the file the owner can read.
- risks — a grant outlives the run by up to twelve hours in that session; a re-opened run in the same
  session at BUILDING still meets gate-guard's deny first.
- testing — the probes of §6 feed the hook payloads in a fixture tree; two arms in its suite.
- migration — none.
- user docs — `help/slow-suites.md` and the unattended README.

## 6. Acceptance criteria

The probes run in a fixture repository under `%TEMP%/er4`: a `.git` on branch `b`,
`.unattended.conf` naming `memory`, `memory/builds/x/RUN.md` with `run-branch: refs/heads/b`, a
`phase:` line and `base:` naming its first commit, and two kits, `tools/ka/` and `tools/kb/`, each a
`kit.toml` and a suite `ka.test.sh` or `kb.test.sh` that carries the block and prints `ran`. A
second commit edits `tools/ka/kit.toml` only. `H` feeds the hook a PreToolUse payload on stdin:
`node tools/unattended/gate-guard.js`, with `tool_name` `Bash`, `cwd` the fixture's root,
`session_id` `s1`, and the command `bash tools/ka/ka.test.sh` unless a criterion names another. `G`
is the fixture's `.git/suite-grants/s1.tsv`.

- **AC1** — When `H` runs at `phase: VERIFYING`, it exits 0, prints a `gate-guard: granted` line naming
  kit ka's suite on stderr, and `G` holds one line whose second field is `s1` and third that suite's
  file name; then kit ka's suite, run under `CLAUDECODE=1` and `CLAUDE_CODE_SESSION_ID=s1`, prints
  `ran`.
  Red when: the arm writes no grant, so the suite prints `skipped` and exits 77, as at BASE, where
  the same steps leave `G` absent, observed first.
- **AC2** — When `H` runs at `phase: VERIFYING` with the command that runs kit kb's suite, it exits
  0 and `G` holds no line naming kit kb's suite, so that suite under the same environment exits 77.
  Red when: an untouched kit's suite is granted.
- **AC3** — When `H` runs at `phase: BUILDING`, it exits 2 naming the record, and `G` is absent.
  Red when: the arm grants before VERIFYING, or the deny no longer fires.
- **AC4** — When `H` runs at `phase: VERIFYING` with the command that starts the self-test runner of
  the run-gates kit, and again with `session_id` `../x`, it exits 0 both times and writes no grant
  line.
  Red when: a many-kit runner or an unshaped session id reaches the grant file.
- **AC5** — When `python -c` reads each line of `G` after AC1 and checks it against the block's
  three-field grammar, epoch digits, the session and a name with no `/`, every line holds.
  Red when: the arm writes a fourth field or a path, which the block reads as no grant.
- **AC6** — When `git grep -n 'writeTouchedSuiteGrants' -- tools/unattended/gate-guard.js
  memory/map/generated/symbols.json` and `git grep -n 'touched' -- help/slow-suites.md
  tools/unattended/README.md` run, each file prints at least one line.
  Red when: a page omits the grant arm or the map lacks it.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `hook destinations (every declared hook path ships)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `adopt program selftest` · `adopt instructions selftest`

`unattended kit gate` is the kit's own leg, `check-unattended.sh`; the hook's suite is withheld from
the bar and run by the kit's gate runner. `hook destinations` grades
the wired hook path. `docs` grades the help page. `adopt program selftest` and `adopt instructions
selftest` are the legs whose guards name the hook. The close runs the unattended kit's suites
directly, as the brief's gates say, at VERIFYING, where this unit's own arm is what lets a touched
slow suite run.

New arm: tools/unattended/gate-guard.test.sh · covers AC1 AC2 AC3 · the fixture of §6 at VERIFYING granting `ka.test.sh` and not `kb.test.sh`, and at BUILDING denying; red with the grant arm's call removed from `checkCommand` · none
New arm: tools/unattended/gate-guard.test.sh · covers AC4 AC5 · the many-kit runner and an unshaped session id write nothing, every written line parses in the block's grammar, and the hook's `SUITE_GRANT_DIR` equals scratch-guard's; red with the session shape check removed · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief`, unit 4, grounded at `0ce348c9`.
- rev-2 · 2026-12-19 · §2 S2 · §4 · §5 · §6 AC6 · §7 · folds four deviation records:
  `2026-12-14-build-TOOL-dEarlyRed-4-deviation-1` (§4 Inventory, with AC6: the function is
  `writeTouchedSuiteGrants`), `2026-12-14-build-TOOL-dEarlyRed-4-deviation-2` (§4 Files touched: the
  suite's shell-role row), `2026-12-14-build-TOOL-dEarlyRed-4-deviation-3` (§4 "The grant arm", with
  S2 and §5: a name holding whitespace is skipped) and
  `2026-12-14-build-TOOL-dEarlyRed-4-deviation-4` (§4 "The grant arm", with S2: a suite inside a `bash
  -c` body is granted like a bare one). §7 names the two adopt selftests, whose guards the hook trips.
  No criterion's label or number moves.

## 10. Reuse audit

The seams: `tools/unattended/gate-guard.js#checkCommand`, `#resolveRunPhase` and `#resolveRepoRoot`,
extended in place; and the grant file and grammar `check_suite_grant` already reads, written in its
own shape so no reader changes. `python tools/codebase-map/reuse_lookup.py "admit a slow suite under
an agent without the owner typed grant"` ranked `owners_of`, `measure_typed_counts` and the process
monitor's owner names, none a grant writer; scratch-guard's grant writer is a sibling kit's and is
not required, so its directory constant is spelled again and pinned by an arm. The brief named
gate-guard as the seam and the two lib files as not this build's; the code agrees: the block reads a
file any process can append to.
Recall terms used: gate-guard suite grant VERIFYING slow suites opt-in check_suite_grant touched kit
session.
