# TOOL-dEarlyRed-12 — the suite grant admits only the kit's own tracked suite, on authority the driver records where an agent cannot write

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 79b244c0 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-12-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-12-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-12-deviation-18.md](../build/2026-12-14-build-TOOL-dEarlyRed-12-deviation-18.md) | deviation | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-deviation-19.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-deviation-19.md) | deviation | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-deviation-20.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-deviation-20.md) | deviation | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-deviation-21.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-deviation-21.md) | deviation | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-widen-12.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-widen-12.md) | widen | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-widen-13.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-widen-13.md) | widen | — |
| [2026-12-15-build-TOOL-dEarlyRed-12-widen-14.md](../build/2026-12-15-build-TOOL-dEarlyRed-12-widen-14.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-13 |
| [2026-12-19-build-TOOL-dEarlyRed-12-disposition-2.md](../build/2026-12-19-build-TOOL-dEarlyRed-12-disposition-2.md) | disposition | — |
| [2026-12-19-build-TOOL-dEarlyRed-12-widen-16.md](../build/2026-12-19-build-TOOL-dEarlyRed-12-widen-16.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-12-widen-17.md](../build/2026-12-19-build-TOOL-dEarlyRed-12-widen-17.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-12-widen-18.md](../build/2026-12-19-build-TOOL-dEarlyRed-12-widen-18.md) | widen | — |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief.md) | research | TOOL-dEarlyRed-13 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md) | log | TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-13 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md) | research | TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-13 |

<!-- /gen:spec-records -->

## 1. Goal

gate-guard's grant arm writes a suite grant for any file under a touched kit that holds the text
`check_suite_grant`, and it reads the run's branch, phase and base from `RUN.md`, a file any session
can write. So an untracked decoy named like another kit's suite, or a hand-written record, grants a
slow suite the owner never named. This unit grants only a file tracked at HEAD whose name no tracked
file outside its kit shares. It takes the grant's authority from a file the unattended driver writes
when it moves a run's phase, under the git common dir's `suite-grants/`, which scratch-guard already
refuses to agent writes. It closes round 1's M2, M3 and L3 of the closing review.

## 2. Scope (IN)

- **S1** — `writeTouchedSuiteGrants` grants a file only when `checkSuiteOwned` finds it tracked at
  HEAD and finds no other path at HEAD with the same name outside the file's kit directory, as §4
  "The ownership check" states. Observed by AC1, AC2 and AC3.
- **S2** — The driver writes `<common>/suite-grants/runs/<slug>` through `write_grant_authority`,
  holding the run's `run-branch`, `phase` and `base`, after each phase write of `verb_phase`,
  `verb_close` and `run_takeover`, as §4 "The authority file" states. Observed by AC6 and AC7.
- **S3** — The grant arm grants for a record only when `readGrantAuthority` reads that record's
  authority file, its three facts equal the record's own, its branch is the worktree's branch and its
  phase is VERIFYING or LANDING. The base it diffs from is the authority file's. Observed by AC1, AC4
  and AC5.
- **S4** — GR5 of `tools/unattended/gate-guard.test.sh` sends its payload twice and asserts two grant
  lines that both parse. Observed by AC8.
- **S5** — The grant fixture writes the authority file beside the record, and its grant-absence checks
  read "no `.tsv` file under `.git/suite-grants`" in place of "no directory", since the authority
  file now lives there. Observed by AC8.
- **S6** — Docs: `help/slow-suites.md`, `tools/unattended/README.md` and the grant arm's header comment
  in `tools/unattended/gate-guard.js` name the ownership check and the authority file, and say the
  grant's base is the one the authority file holds. Observed by AC9.
- **S7** — `memory/map/generated/symbols.json` is re-rendered for the new functions by the main loop,
  once the passes of units 12 and 13 land; the unit's pass does not write it. Observed by AC9.
- **S8** — The unit's pass writes neither the shell-role rows nor their widen records. Its return
  reports the measured counts, `tools/unattended/gate-guard.test.sh` 732,
  `tools/unattended/unattended.sh` 12429 and `tools/unattended/unattended.test.sh` 17901 (all PINNED,
  measured in the pass on 2026-12-15), and no spawn-idiom row moved. The main loop sets the three rows
  to their measured counts through `ratchet.py widen` once both passes land. The growth is named here,
  so it owes widen records. Observed by AC10.
- **S9** — The suite arms of §7's `New arm:` lines, with `FLOOR_ASSERTIONS` of
  `tools/unattended/gate-guard.test.sh`, and the effective `FLOOR_ASSERTIONS` and the `FLOOR_SHARD_1`
  of `tools/unattended/unattended.test.sh`, raised by their static counts. Observed by AC11.

## 3. Non-goals (OUT)

- No edit to `tools/hooks/scratch-guard.js`. It is a sibling session's file, and its existing
  `checkGrantWrite` already refuses an agent's write to any path holding a `suite-grants/` segment, so
  the authority file needs no new deny and no ask.
- No grant for a kit whose suite shares its name with another kit's tracked suite, `selftest.py`
  among them. The block keys a grant by file name alone, so such a suite keeps needing the owner's
  `slow suites:` line. Moving the block to a path key is a change to every kit suite and out of scope.
- No authority write at `--landed`, `--abort`, `--hold` or the preflight. Each of those leaves the
  record terminal, HELD or RUNNING, where the grant arm grants nothing whatever the authority says.
- No check that the session is the lease's holder, the gap the arm's header already states.
- No left-shift of round 1's H3 class into the `harness arms (fail branches armed or pinned)` reading;
  that is another kit's leg.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **consumes-from** external — scratch-guard's `checkGrantWrite`, which refuses an agent's write-tool
  and shell writes into `suite-grants/`; this unit's authority holds only while it does.

## 4. Design

### What the code does today

`checkCommand` keys every record whose branch fact equals the worktree's branch through
`resolveRunPhase`, which reads `run-branch`, `phase` and `base` from `memory/builds/<slug>/RUN.md`
(`tools/unattended/gate-guard.js#resolveRunPhase`). Where no matched record is live and one is open,
it hands each suite word to `writeTouchedSuiteGrants` with that record
(`tools/unattended/gate-guard.js@4db07e3b:952`). That function grants a file that resolves inside the
root, is a regular file, holds `check_suite_grant`, has a `kit.toml` above it and sits in a kit
`checkKitTouched` finds in `<base>..HEAD`, and writes `path.basename(file)` as the grant
(`tools/unattended/gate-guard.js#writeTouchedSuiteGrants`). Nothing asks whether the file is tracked,
and the block reads only the name, so an untracked `tools/run-gates/adopt-roles.test.sh` grants the
roles kit's suite. `git ls-files -- ':(glob)**/selftest.py'` prints eight kits' `selftest.py` at
`79b244c0`, so one touched kit's `selftest.py` grants all eight.

No hook refuses a write to `RUN.md`. Scratch-guard refuses an agent's write to any target whose
comparable path holds a `suite-grants/` segment (`tools/hooks/scratch-guard.js#checkGrantWrite`). The
driver pins `base` and `run-branch` once at the preflight
(`tools/unattended/unattended.sh@2995a89a:11732` and `:11790`), and writes the phase in `verb_phase`
(`:10138`), in `verb_close` for LANDING (`:15416`) and in `run_takeover` for a released hold
(`:13209`). It writes nothing about a run's phase under the git common dir: what it keeps there is
the landed log and the process ledger, both under `<common>/unattended/` through
`resolve_landed_log` (`tools/unattended/unattended.sh#resolve_landed_log`).

### The ownership check

`checkSuiteOwned(root, rel, kitRel)` runs `git -C <root> ls-tree -r -z --name-only HEAD` under
`GRANT_GIT_TIMEOUT_MS`, in the environment `buildGrantGitEnv` builds, and `maxBuffer`
`GRANT_TREE_MAX_BYTES`, 64 MiB. `buildGrantGitEnv` returns this process's environment with every `GIT_`
variable dropped, and `checkKitTouched` calls it too, so the one build serves both git calls.
`checkSuiteOwned` returns true when the output holds `rel`, spelled with `/`, and no other path whose
last segment is `rel`'s last segment lies outside `kitRel` followed by `/`. A spawn failure, the bound, a non-zero exit or an overflow answers false. It reads HEAD and not
the index, because an agent can stage or unstage a path without a commit. `writeTouchedSuiteGrants`
calls it after `checkKitTouched` and before the grant is written. The tree at `79b244c0` lists 18236
paths in 1.5 MB, measured with `git ls-tree -r --name-only HEAD | wc -lc` at writing time (PINNED),
so one call costs one spawn of about 50 ms.

### The authority file

`<common>/suite-grants/runs/<slug>` holds three lines in the record's own grammar:
`run-branch: <ref>`, `phase: <phase>` and `base: <sha>`. `write_grant_authority <slug> <run-branch>
<phase> <base>` in `tools/unattended/unattended.sh` writes it. It refuses a slug that
`check_slug_shape` refuses, and any value that is empty or carries whitespace. It takes the common dir
from `resolve_landed_log`, the one common-dir derivation, by stripping the log's `/unattended/` tail,
and writes through a temp file in the same directory renamed into place. A write that fails prints one
`unattended: grant authority` line on stderr and the verb goes on, so the only cost is that the close
needs the owner's line. Its three callers pass the phase they just wrote and the record's
`run-branch`, else `branch-ref`, and `base`, each read with `fact`; each call sits after that
caller's last phase or witness write and before its `stage_or_fail`.

`readGrantAuthority(common, slug)` in `tools/unattended/gate-guard.js` reads that file when the slug
matches `GRANT_SESSION_SHAPE`, and returns `{ branch, phase, base }` with each value trimmed, else
null. In `checkCommand`'s grant branch, a record `r` reaches `writeTouchedSuiteGrants` only when its
authority is not null, the authority's branch equals `repo.headRef` and `r`'s branch, its phase equals
`r.phase` and is VERIFYING or LANDING, and its base equals `r.base`. The record handed on carries the
authority's base and phase. Requiring the record and the authority to agree is what lets three
writers suffice: a run the driver lands, aborts or holds leaves its record terminal or live, and an
authority left at LANDING then grants nothing.

The path sits under `suite-grants/` so scratch-guard's existing deny covers it, and under `runs/` so
no name in it can be a session's `<id>.tsv`, the only file `check_suite_grant` reads.

### What it does not check

A session that runs the driver itself can still move its own run to VERIFYING through `--phase`, and a
run's own session that rewrites its record's `base` before a driver phase move carries that base into
the authority; both are the driver's own preconditions and not this hook's. A forged directory moved
into place as `suite-grants` whole is a target with no `suite-grants/` segment, which
`checkGrantWrite` does not match; that hole already admits a forged grant file directly, so this unit
does not widen it. A decoy committed beside a committed deletion of the other kit's suite passes the
ownership check, and the deletion is in the diff the close reviews. A grant still lives the block's
twelve hours.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `checkSuiteOwned` | function: the ownership check | `tools/unattended/gate-guard.js` |
| `readGrantAuthority` | function: the authority file's reader | `tools/unattended/gate-guard.js` |
| `buildGrantGitEnv` | function: the `GIT_`-free environment both grant-arm git calls share | `tools/unattended/gate-guard.js` |
| `GRANT_TREE_MAX_BYTES` | constant: the tree listing's buffer | `tools/unattended/gate-guard.js` |
| `GRANT_AUTHORITY_DIR` | constant: `runs`, under `SUITE_GRANT_DIR` | `tools/unattended/gate-guard.js` |
| `write_grant_authority` | function: the authority file's writer | `tools/unattended/unattended.sh` |

### Rollout

A run preflighted before this unit lands has no authority file until its next `--phase` move, so
its suites need the owner's line until then. Units 12 and 13 write disjoint code files; both move rows
of `memory/project/shell-role.txt` and the symbols of `memory/map/generated/symbols.json`. Unit 13's
pass holds both files while the two build side by side, so the main loop widens this unit's rows and
re-renders the map over both once both passes land.

### Files touched (estimate)

- `tools/unattended/gate-guard.js`
- `tools/unattended/gate-guard.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/README.md`
- `help/slow-suites.md`
- `memory/map/generated/symbols.json`, by the main loop
- `memory/project/shell-role.txt`, three rows, through the widen door, by the main loop
- `memory/project/spawn-idiom-sites.txt`, only where the edit moves a row, by the main loop
- `memory/builds/dEarlyRed/build/` widen records, numbered build-wide, by the main loop (new)
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-12-1-acceptance-ledger.md` (new)
- `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-12.md`

### Alternatives rejected

- The authority beside the run lease, under `<common>/unattended/`, with a new ask for scratch-guard
  to deny it. The deny would wait on a sibling session's unit, and `suite-grants/` is denied today.
- An authority write at every one of the eight phase writers. Requiring the record to agree with the
  authority makes the five that leave a run terminal, HELD or RUNNING unable to grant anyway.
- The index for the ownership check, through `git ls-files`. An agent can stage a decoy or unstage
  the other kit's suite without a commit, and HEAD it cannot move without one the review reads.
- The skeptic's stronger form, that the kit's diff names the suite or its kit sources. That is
  `checkKitTouched` already, and it does not stop a name collision.

## 5. Production-readiness checklist

- security — narrows an automated grant: a suite must be tracked and uniquely named, and the run's
  authority comes from a path agents are refused. Adds one driver write under the common dir, inside
  a directory the hook already guards.
- perf / scale — one `ls-tree` spawn per granted suite word, about 50 ms, and one small file read per
  open record, only on a suite command at VERIFYING or LANDING.
- error / empty / loading states — a missing or malformed authority file, a failed spawn or an
  overflow grants nothing and denies nothing; a failed authority write is one stderr line.
- observability — the existing `gate-guard: granted` line; a refused grant stays silent, as today.
- risks — a suite sharing its name with another kit's, `selftest.py` among them, loses its automatic
  grant; a run preflighted before landing needs one `--phase` move first.
- testing — the hook probes of §6 in a fixture repository, the lifted writer, and the suite arms of §7.
- migration — none; a missing authority file reads as no grant.
- user docs — `help/slow-suites.md` and the unattended kit README.

## 6. Acceptance criteria

`F` is a fixture repository under `%TEMP%/er12`, built as the suite's grant fixture builds its own
(`tools/unattended/gate-guard.test.sh@e6b6182e:902`): branch `b`, `.unattended.conf` naming `memory`,
the kits `ka`, `kb` and the run-gates runner, `memory/builds/x/RUN.md` at `phase: VERIFYING` with
`run-branch: refs/heads/b` and `base:` naming the first commit, and `.git/suite-grants/runs/x`
holding the same three facts. `H <kit dir> <file>` feeds a PreToolUse payload on stdin to
`node tools/unattended/gate-guard.js`, with `tool_name` `Bash`, `cwd` F's root, `session_id` `s1`, and
a command that runs with bash the file named under the named kit directory of F's tools tree. `KA` is
the kit ka's own suite file and `KB` the kit kb's. `G` is F's `.git/suite-grants/s1.tsv`, removed
before each `H`.

- **AC1** — When `H ka KA` runs, it exits 0, stderr carries a `gate-guard: granted` line naming
  `KA` and `s1`, and `G` holds one line naming `KA`.
  Red when: the ownership check or the authority read refuses the kit's own tracked suite.
- **AC2** — When an untracked decoy named `KB`, carrying the block, is written under F's kit
  directory ka and `H ka KB` runs, it exits 0 and `G` holds no line naming `KB`. With the hook at
  `79b244c0` the same step writes that line, observed first.
  Red when: an untracked decoy under a touched kit grants another kit's suite, round 1's M2.
- **AC3** — When that decoy is committed in F and `H ka KB` runs, it exits 0 and `G` holds no line
  naming `KB`.
  Red when: a tracked file whose name another kit's tracked suite shares is granted.
- **AC4** — When `.git/suite-grants/runs/x` is removed from F and `H ka KA` runs, it exits 0 and `G`
  does not exist. With the hook at `79b244c0` the same step writes a line, observed first.
  Red when: a hand-written record with no driver authority grants, round 1's M3.
- **AC5** — When the authority file's `phase` is set to `BUILDING`, then, restored, its `base` to
  another commit's sha, then, restored, its `run-branch` to `refs/heads/c`, and `H ka KA` runs after
  each, it exits 0 and `G` does not exist each time.
  Red when: an authority that disagrees with the record still grants.
- **AC6** — When `write_grant_authority`, `check_slug_shape`, `resolve_landed_log` and
  `derive_temp_path` are lifted from `tools/unattended/unattended.sh` by name into a scratch git
  repository under `%TEMP%/er12w`, with `GIT` and `load_slug_class` stubbed and the slug grammar asked
  of `id_grammar.py`, and `write_grant_authority xRun refs/heads/b VERIFYING` with forty `a`s runs
  twice, the second with `LANDING`, `.git/suite-grants/runs/xRun` holds exactly the three lines of the
  second call; a call whose phase is `A B`, or whose slug is `x`, which the slug grammar refuses, or
  `../xRun`, returns non-zero and leaves the file as it was.
  Red when: the writer appends, accepts a value that forges a fact, or writes outside `runs/`.
- **AC7** — When `git grep -n 'write_grant_authority' -- tools/unattended/unattended.sh` runs, it
  prints the definition and one call inside each of `verb_phase`, `verb_close` and `run_takeover`,
  each after that function's line writing `phase` and before its `stage_or_fail`.
  Red when: a driver path into VERIFYING or LANDING writes no authority, so its close loses the grant.
- **AC8** — When `git grep -n -e 'GR5' -e '[.]tsv' -e 'suite-grants/runs' --
  tools/unattended/gate-guard.test.sh` runs, two `run_grant "GR5` lines print, a GR5 check reads
  two lines from `G`, the grant-absence checks read `.tsv` files, and the fixture writes
  `suite-grants/runs/x`.
  Red when: GR5 still sends its payload once, round 1's L3, or an absence check still tests the
  directory the authority file now creates.
- **AC9** — When `git grep -n 'suite-grants/runs' -- help/slow-suites.md tools/unattended/README.md
  tools/unattended/gate-guard.js` and `git grep -n -e checkSuiteOwned -e readGrantAuthority -e
  write_grant_authority -- memory/map/generated/symbols.json` run, every file prints at least one
  line.
  Red when: the docs, the header or the map still describe the record's `base:` as the grant's source.
- **AC10** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/unattended/unattended.sh tools/unattended/gate-guard.test.sh tools/unattended/unattended.test.sh`
  runs once the main loop has widened the rows, after both passes land, each count it prints equals the
  second field of that file's row of `memory/project/shell-role.txt`, and each moved row names this
  unit's widen record in its last field.
  Red when: the growth lands and the main loop never raises the rows, so the next bar reds on it.
  figure: the counts DERIVED by the measure mode at the commit that widens the rows.
- **AC11** — When `git grep -n -e 'FLOOR_ASSERTIONS=' -e 'FLOOR_SHARD_1=' --
  tools/unattended/gate-guard.test.sh tools/unattended/unattended.test.sh` runs, each effective
  pin is above its value at `79b244c0` by the static count of the assertions this unit adds there:
  the hook's `FLOOR_ASSERTIONS` from 239 to 252, and the driver's `FLOOR_ASSERTIONS` from 4394 to
  4395 and `FLOOR_SHARD_1` from 738 to 739. A `RAISED` comment naming `TOOL-dEarlyRed-12` sits beside
  each. The grep also prints the driver's shadowed `FLOOR_ASSERTIONS=675`, which stays as it was: the
  effective pin overrides it, and its own comment says a bump there does nothing.
  Red when: an arm lands without its floor, so losing it reds nothing.
  figure: the values PINNED, read by the grep at the unit's commit and at `79b244c0`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `codebase-map coverage + freshness` · `adopt program selftest` · `adopt instructions selftest` · `recall floor` · `recall floor arms`

`lexicon naming predicates` grades the four new function names; the two constants sit in no declared
cell. The hook's suite and the driver's suite are
withheld from the bar, so the close runs the unattended kit's suites at VERIFYING, where
TOOL-dEarlyRed-4's arm grants a touched kit's suite. `tools/unattended/unattended.test.sh` is slow,
run only on the owner's typed opt-in, so its arm is observed red by a direct check.

New arm: tools/unattended/gate-guard.test.sh · covers AC2 AC3 · GR6, an untracked decoy under kit ka named like kit kb's suite and carrying the block, and GR7, the same decoy committed, each sent at VERIFYING and asserting no grant line naming kb's suite; red against the hook at `79b244c0` · FLOOR_ASSERTIONS raised by their assertions
New arm: tools/unattended/gate-guard.test.sh · covers AC4 AC5 · GR8, the authority file removed with the record at VERIFYING, then present with its phase, base and branch each disagreeing, each asserting no grant file; red against the hook at `79b244c0` · FLOOR_ASSERTIONS raised by their assertions
New arm: tools/unattended/gate-guard.test.sh · covers AC8 · GR5 sends the ka payload twice and asserts two parsing lines; red with the second send removed · FLOOR_ASSERTIONS raised by one
New arm: tools/unattended/unattended.test.sh · covers AC7 · the region-one close arm asserting `the landed run reached LANDING` also asserts the authority file under the fixture's common dir reads `phase: LANDING`; red with `verb_close`'s call removed as a staged break · FLOOR_ASSERTIONS and FLOOR_SHARD_1 each raised by one

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief`, unit 12, closing M2, M3 and L3 of
  `2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1`, grounded at `79b244c0`.
- rev-2 · 2026-12-19 · §2 S7, S8, S9 · §4 The ownership check, Inventory, Rollout, Files touched · §6
  AC6, AC10, AC11 · §7 · §10 · folded `2026-12-14-build-TOOL-dEarlyRed-12-deviation-18` (AC6's probe),
  `2026-12-15-build-TOOL-dEarlyRed-12-deviation-19` (the rows, widen records and map are the main
  loop's), `2026-12-15-build-TOOL-dEarlyRed-12-deviation-20` (`buildGrantGitEnv`) and
  `2026-12-15-build-TOOL-dEarlyRed-12-deviation-21` (the shadowed pin stays). §7 also names the two
  adopt self-test legs, whose guards read the kit.

## 10. Reuse audit

The seams this unit extends: `tools/unattended/gate-guard.js#writeTouchedSuiteGrants`, where the
ownership check is one call after `checkKitTouched` and shares its spawn shape and bound;
`tools/unattended/gate-guard.js#checkCommand`'s grant branch, where the authority is one filter on
the records `resolveRunPhase` already keys; `tools/unattended/unattended.sh#resolve_landed_log`, the
driver's one common-dir derivation, gaining a third consumer; and scratch-guard's existing
`suite-grants/` deny, which the authority's location reuses instead of a new hook rule. `python
tools/codebase-map/reuse_lookup.py "driver records the run phase where an agent cannot write it"`
ranked generic names (`run`, `write`, `records`, `phases` in `tools/unattended/unattended.sh`) and no
writer of run state under the common dir, and `"check a file is tracked at HEAD and its basename is
unique"` ranked `tracked` in `tools/govkit/govkit.py` and generic `check` helpers, none in a JS hook
a copy-installed kit could require, so `checkSuiteOwned`, `readGrantAuthority` and
`write_grant_authority` are minted. `buildGrantGitEnv` is extracted from `checkKitTouched`, whose
environment build `checkSuiteOwned` would otherwise copy. The brief's estimate named the dEarlyRed
backlog's ask for a scratch-guard deny; the source disagrees, since `checkGrantWrite` already refuses the path this design
uses, and no ask is filed. Every line cited in §4 was read at `79b244c0`, where both code files are
the blobs the round-1 review pinned at `4fb28718`.
The recall query over the terms below ran under a 90-second bound and printed nothing, so no decision
record is cited, and M7's regrounding runs it from that line.
Recall terms used: gate-guard suite-grants grant arm RUN.md run-branch phase base driver common dir
lease scratch-guard.
