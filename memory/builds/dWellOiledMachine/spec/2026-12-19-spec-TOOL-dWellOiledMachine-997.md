# TOOL-dWellOiledMachine-997 — the closing review's four minors: the build branch's remote refusal, the live `_build` sweep, V10 over a released hold, and AC8's comment

**Status:** CLOSED · rev-3 · 2026-12-19 · node a · Tier-2 · base 710b9f0c0 · streams tooling · order 90 · closes TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-997-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-997-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-997-deviation-1598.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-997-deviation-1598.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-997-deviation-1634.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-997-deviation-1634.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-3-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-3-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-4-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-4-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-5-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-5-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-6-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-6-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-adopt-brief.md) | journal | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold-2.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold-2.md) | research | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold.md) | research | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md) | diff-review | TOOL-dWellOiledMachine-994 TOOL-dWellOiledMachine-995 TOOL-dWellOiledMachine-996 TOOL-dWellOiledMachine-998 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review's round 1
(`2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1`) confirmed two MEDIUM and two LOW
findings, and BUILD-METHOD M4's diff-exit rule batches them into this one unit. M1 makes the
workspace kit refuse where the remote ladder refuses or names no start, in place of starting the
build branch at whatever is checked out. L1 keeps the build's `_build` worktree out of the sweep
while the build lease is live. M2 closes the build's goal ask: this unit is last in build order, so
its header carries `closes TOOL-dWellOiledMachine-62`, and V10 grows to see a finished build's ask
whose only hold has released. L2 rewords the comment that reds spec 28's AC8 and records the class.

## 2. Scope (IN)

- **S1** — M1, `tools/runtime/workspace.py#resolve_build_branch`. Where this node has no build
  branch, it unpacks all four slots of `facts.resolve_remote(repo)` and decides the start in three
  steps. A non-empty refusal slot raises `WorkspaceRefused` with
  `workspace — refused · remote · <the ladder's line>`. With a remote, the starts are
  `refs/remotes/<remote>/<bb>`, then `refs/remotes/<remote>/<branch>` and `refs/heads/<branch>` when
  `branch` is non-empty, and none resolving raises
  `workspace — refused · build branch start · no <remote>/<bb>, and <why>`. Its `<why>` names
  `GOV_DEFAULT_BRANCH` when `branch` is `''`. With no remote, the start is `refs/heads/<branch>`
  when `branch` names a commit, else `HEAD`. The list is built in statements with no conditional
  expression, so the precedence the review read at line 205 cannot recur. Observed by AC1.
- **S2** — M1, `tools/runtime/workspace.py#integrate_unit`. It unpacks the same four slots before its
  fetch, and a non-empty refusal raises `integrate — refused · <unit> · remote · <the ladder's line>`.
  It reaches no fetch and no build branch first. Observed by AC2.
- **S3** — M1, the fixture. `tools/runtime/workspace.py` gains the plant `remote`, the function
  `run_plant_remote`, a row in `PLANTS`. It builds three repositories beside the fixture's remote,
  each on a branch with no configured remote, and reads each one's answer:
  - a clone with `origin/HEAD` unset by `git remote set-head origin -d`, checked out on `side`;
  - a clone with a second remote `other` and no `GOV_REMOTE`, checked out on `side`;
  - a repository with no remote and one commit.
  The first two are refused and hold no `gov/fx/_build` after the calls; the third starts it at
  `HEAD`. Observed by AC1 and AC2.
- **S4** — L1, `tools/runtime/workspace.py#check_sweep_entry`. For an entry named `BUILD_LEAF`, it
  first reads the build lease `refs/gov/leases/<build>/build` through the `read_lease` it is handed.
  Any verdict outside `FREE_VERDICTS` keeps the entry with
  `sweep — kept <path> · the build lease reads <verdict, or unread>`. A free verdict falls through to
  the checks that follow today. §8 F1 records the pick. Observed by AC3.
- **S5** — L1, the fixture. `tools/runtime/workspace.py` gains the plant `build-sweep`, the function
  `run_plant_build_sweep`, a row in `PLANTS`. Under `per-unit` it integrates one closed unit, which
  makes `_build` with no workspace record. A sweep whose build lease reads `live` keeps `_build`,
  and a second sweep whose build lease reads `released` reaps it. Observed by AC3.
- **S6** — M2, the instance. This spec's header carries `closes TOOL-dWellOiledMachine-62`, so the
  goal ask derives from this unit's status and goes CLOSED with it. Observed by AC4.
- **S7** — M2, the class gate, `tools/memory-tree/backlog.py`. V10's block in `derive_verdicts`
  fires for an ask of a finished build that derives OPEN and carries no `KEEP` or `REOPEN` row
  anywhere. Today it fires only where the ask carries no status row at all, so a released hold
  hides it. The no-row message is unchanged. An ask holding a released hold gets
  `derives OPEN and its <verb> hold on <target> released when that target went terminal, with no
  KEEP row in any of the <n> file(s) read`, where `<target>` is the least of its BLOCKED or
  DEFERRED values. The arm `V10 — a finished build's ask whose only hold released` joins `run_arms`
  beside the two V10 arms, with one more for the same row read as `KEEP`. The `- \`V10\`` line of
  `tools/memory-tree/README.md`'s Backlog modes section says the same. Observed by AC5.
- **S8** — M2, the population. `memory/builds/dWellOiledMachine/BACKLOG.md` gains one `KEEP` row for
  each of the thirteen asks §4 lists, in this unit's pass commit, so the tree reads no V10 once
  S7 lands. Each row is `- KEEP · <ask> · carried open past its build's close: its DEFERRED hold on
  <target> released when that target went terminal, and no unit closes it (TOOL-dWellOiledMachine-997)`.
  §8 F2 records the pick. Observed by AC6.
- **S9** — L2, the comment. The ARM 11 header comment in `tools/unattended/adopt-unattended.test.sh`
  reads "the resume-schedule keys" where it spells the key family today, so spec 28's AC8 probe
  matches it no more. Observed by AC7.
- **S10** — L2, the class record. A new `kind: class` record under `memory/gotchas/`, named in §4,
  says a fix pass can bring back a name its unit's first pass took out of the tree. Its body anchors
  `tools/unattended/adopt-unattended.test.sh` and spec 28's path, and `INDEX.md` is rendered by
  `gotchas.py --write`. In the same commit, the record's file name joins the `gotcha-classes` list of
  `memory/map/features/unattended.md`, the claim §4 spells, since the codebase-map coverage check
  refuses a class no dossier claims. After that edit and S3's and S5's functions,
  `python tools/codebase-map/gen_map.py --write` re-renders the four map files §4 lists.
  Observed by AC8.
- **S11** — The page and the docstring. `help/runtime.md`'s Workspaces section and the module
  docstring of `tools/runtime/workspace.py` state S1, S2 and S4's refusals and the kept `_build`
  line, and the docstring's `--plant` list names the two new plants. Observed by AC9.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec (P19). Spec 973 and spec 126 keep `advances TOOL-dWellOiledMachine-62`;
  this unit's own header closes the ask.
- No change to `facts.resolve_remote`, a generated copy of the remote ladder (the
  `remote_ladder_py` region). The workspace kit reads the slot it already returns.
- No `_build` workspace record written by `integrate_unit`; §8 F1 records why.
- No new verdict code. V17 to V19 are the generator's, and a code past them would need its own
  code-tree branch in `gen_build_index.py`'s selftest for the same predicate.
- No status row for the thirteen asks in their own builds' files, and no CLOSED row for any of
  them. The two goal asks among them, `KICK-dKeptSession-29` and `TOOL-dPlacedRequest-22`, have the
  same shape as ask 62. Whether their goals are met is their builds' question, not this unit's
  (the brief admits no finding beyond its four).
- No gate that re-runs a unit's §6 absence probes at its last fix pass, the review's left-shift
  gate for L2. The record names it, and no unit builds it here.
- No change to the existing six plants, and the fixture's `remote set-head` in
  `build_workspace_fixture` stays.

### Edges

- **consumes-from** external — the closing review round 1, `2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1`, whose items M1, M2, L1 and L2 this unit carries
- **hands-off** external — the gate that re-runs a closing unit's §6 absence probes at its last fix pass, which the L2 class record names and no unit of this build builds
- **hands-off** external — whether the goal asks `KICK-dKeptSession-29` and `TOOL-dPlacedRequest-22` are met, which their builds decide; S8's KEEP rows keep them visible

## 4. Design

### Evidence

Read at base 710b9f0c0, 2026-12-19:

- `resolve_build_branch` reads `facts.resolve_remote(repo)[:2]`, and its fallback is
  `next(..., "HEAD")` (`tools/runtime/workspace.py@7ed7b2e2a2bd:205`). Line 205 parses as
  `starts += (A + B) if branch else []`, so with `branch` empty every start but `<remote>/<bb>` is
  gone.
- `integrate_unit` reads slot `[0]` only (`tools/runtime/workspace.py@7ed7b2e2a2bd:304`), and
  creates `_build` through `build_worktree` with no record (`:339`).
- `facts.resolve_remote` returns `(remote, branch, observed, refusal)`. A refusal empties the other
  three, and with no remote at all it returns `""` and no refusal, leaving the fallback to its
  caller (`tools/runtime/facts.py#resolve_remote`). A current branch with `branch.<cur>.remote`
  set picks that remote before the several-remotes refusal, which is why S3 checks out `side`.
- `check_sweep_entry` keeps an entry only on a held record lease
  (`tools/runtime/workspace.py@7ed7b2e2a2bd:417`). For a record-less `_build`, `trees[key]` is the
  build branch itself, so the ancestor test passes.
- `read_lease_row` already maps a `refs/gov/leases/<build>/build` ref to `--lease status build
  <build>` (`tools/runtime/workspace.py#read_lease_row`), and the sweep plant injects `read_lease`
  as a lambda (`tools/runtime/workspace.py#run_plant_sweep`).
- V10 fires only when `not drows.get(ask.id)` (`tools/memory-tree/backlog.py#derive_verdicts`). A
  DEFERRED hold whose target is terminal releases the ask to OPEN (`_check_live`), and that row then
  keeps V10 silent.
- V4 refuses two status rows for one target in one file (`tools/memory-tree/backlog.py#parse_file`'s
  V4 arm). A `KEEP` row in another build's file sits beside the old row with no V4.
- `gen_build_index.py` continues the verdict codes with 17, 18 and 19
  (`tools/memory-tree/gen_build_index.py@87eb88412add:2190`).

### M1: the start is decided, not fabricated

```python
remote, branch, _observed, refusal = facts.resolve_remote(repo)
if refusal:
    raise WorkspaceRefused(f"{SAY} — refused · remote · {refusal}")
starts = []
if remote:
    starts.append(f"refs/remotes/{remote}/{bb}")
    if branch:
        starts += [f"refs/remotes/{remote}/{branch}", f"refs/heads/{branch}"]
elif branch:
    starts.append(f"refs/heads/{branch}")
start = next((s for s in starts if check_git(repo, "rev-parse", "--verify", "-q", s)), "")
if not start and remote:
    raise WorkspaceRefused(...)   # S1's build-branch-start line
run_git(repo, "branch", bb, start or "HEAD")
```

The `<why>` of the start refusal is one of two:

| `branch` | `<why>` |
|---|---|
| `''` | `GOV_DEFAULT_BRANCH is unset and refs/remotes/<remote>/HEAD names no branch: git remote set-head <remote> -a, or export GOV_DEFAULT_BRANCH=<branch>` |
| `<b>` | `neither refs/remotes/<remote>/<b> nor refs/heads/<b> names a commit` |

The second row follows from the review's rule that `HEAD` is kept only where there is no remote. A
local build branch skips all of this, as it does today. `integrate_unit` reads the refusal before
its fetch and before `resolve_build_branch`, so a refused ladder never shows as "no branch here or
on the remote".

### L1: the build lease guards `_build`

`check_sweep_entry` already holds `build` and `read_lease`, so the guard is three lines at its head:
read `f"{LEASE_NS}{build}/build"`, and return the kept line where the verdict is not in
`FREE_VERDICTS`. A verdict of `none`, where the remote holds no build lease, keeps `_build`. That
matches the module's rule that a lease it cannot read keeps a workspace. The guard covers `shared`,
where `_build` carries unit records, as well as `per-unit`, where it carries none.

### M2: V10 sees a released hold

On an ask that derives OPEN, every status row is a `KEEP`, a `REOPEN`, or a BLOCKED or DEFERRED row
whose target is terminal. A CLOSED or WONTDO row would close the ask, and a live hold would hold it.
So "no `KEEP` or `REOPEN` row" is exactly "nobody dispositioned it past the close". It needs no new
hold resolution, and `REOPEN` keeps the KEEP standing V10's comment gives it.

The predicate was run over the real tree at 710b9f0c0 before this spec chose it, with a scratch
wrapper over `derive_verdicts` driven by `gen_build_index.py --asks --all --tsv`. It names 14 asks,
each with exactly one DEFERRED row and no other status row (PINNED 2026-12-19). It names no BLOCKED
one. Ask 62 is the fourteenth, and S6 links it, so it derives SPECCED or INPROGRESS while this unit
is open and CLOSED after. The other thirteen are S8's:

| Its DEFERRED row | Ask | `until` |
|---|---|---|
| `memory/builds/dBoundRoles/BACKLOG.md:59` | `TOOL-dBoundRoles-28` | `TOOL-dBoundRoles-17` |
| `memory/builds/dBoundRoles/BACKLOG.md:60` | `TOOL-dBoundRoles-29` | `TOOL-dBoundRoles-20` |
| `memory/builds/dBoundRoles/BACKLOG.md:61` | `TOOL-dBoundRoles-30` | `TOOL-dBoundRoles-15` |
| `memory/builds/dBoundRoles/BACKLOG.md:62` | `TOOL-dBoundRoles-31` | `TOOL-dBoundRoles-15` |
| `memory/builds/dBoundRoles/BACKLOG.md:63` | `TOOL-dBoundRoles-32` | `TOOL-dBoundRoles-22` |
| `memory/builds/dBoundRoles/BACKLOG.md:64` | `TOOL-dBoundRoles-33` | `TOOL-dBoundRoles-20` |
| `memory/builds/dBoundRoles/BACKLOG.md:65` | `TOOL-dBoundRoles-34` | `TOOL-dBoundRoles-26` |
| `memory/builds/dBoundRoles/BACKLOG.md:66` | `TOOL-dBoundRoles-35` | `TOOL-dBoundRoles-12` |
| `memory/builds/dBoundRoles/BACKLOG.md:67` | `TOOL-dBoundRoles-36` | `TOOL-dBoundRoles-2` |
| `memory/builds/dBoundRoles/BACKLOG.md:84` | `TOOL-dBoundRoles-75` | `TOOL-dWellOiledMachine-49` |
| `memory/builds/dGroundRules/BACKLOG.md:26` | `TOOL-dGroundRules-13` | `TOOL-dGroundRules-6` |
| `memory/builds/dKeptSession/BACKLOG.md:32` | `KICK-dKeptSession-29` | `KICK-dKeptSession-65` |
| `memory/builds/dPlacedRequest/BACKLOG.md:52` | `TOOL-dPlacedRequest-22` | `TOOL-dPlacedRequest-64` |

The rows land in the pass commit with S7. V10 reds hygiene check 9 through `gen_build_index.py
--check`, so S7 alone refuses its own commit, as unit 973's pass met at 7554681c2. A cross-file
`KEEP` row is a landed shape, for example `TOOL-aNimbleMend-22`'s in
`memory/builds/aClearedLedger/BACKLOG.md`.

The selftest arms plant one ask in a CLOSED build `aFoo` with a SEV row and
`DEFERRED · EXMP-aFoo-1 · until EXMP-aFoo-9`, and pass the spec `EXMP-aFoo-9` at CLOSED. The first
arm wants `[10]`. The second puts `KEEP` in place of the DEFERRED row and wants `[]`. The first
arm reads `[]` on base code: that is its red.

### L2: the comment and the class

The comment at `tools/unattended/adopt-unattended.test.sh@2ce9adc2c624:690` came in with unit 28's
fix pass 72aef58e3, after that unit's first pass had taken the key family out of the tree. Its new
wording names no key of the family. The class record is
`memory/gotchas/retired-name-reintroduced-by-a-fix-pass.md`, front matter `name`, `description` and
`kind: class`. Its sections are Symptom, Where it bit, Cause, The fix, How to see it before
shipping, and Detection, as `memory/gotchas/retirement-inventory-misses-readers-by-value.md`
has. It links that record as the neighbouring class: that one misses readers that do not spell a
name, and this one brings a spelled name back. Its Detection section says no gate re-runs a
unit's §6 absence probes after its last fix pass.

`memory/map/features/unattended.md` claims `retired-name-reintroduced-by-a-fix-pass.md`, in its
`gotcha-classes` list. That dossier owns the surface because its globs hold `tools/unattended/*`,
which covers the adopt suite. The other dossiers with globs under that directory,
`unattended-mandate`, `unattended-stops` and `playbook-mode`, list narrower paths, and the adopt
suite is in none of them (each dossier's `[paths]` table, read 2026-12-19).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `run_plant_remote` | Python function, `tools/runtime/workspace.py` | `py.function`, OK |
| `run_plant_build_sweep` | Python function, `tools/runtime/workspace.py` | `py.function`, OK |
| `remote`, `build-sweep` | `PLANTS` keys, `--plant` values | none |
| `retired-name-reintroduced-by-a-fix-pass` | gotcha class name | none |

The verdicts are `python tools/lexicon/lexicon.py --suggest <name> --as py.function` at the base,
2026-12-19.

Against the coverage check's key kinds (`tools/codebase-map/map_extractors.py#EXTRACTORS`), the
class record is this unit's one new key, so S10's claim is the one dossier edit it owes. The two
functions enter the symbol tier, `symbols.json`, which the coverage check does not grade. The
`PLANTS` keys belong to no kind. The new arms sit in suites that already have their legs, and no
kit, hook, skill, guide, workflow script, backlog shard or lexicon verb is added.

### Files touched (estimate)

- S1 to S5, S11: `tools/runtime/workspace.py`
- S7: `tools/memory-tree/backlog.py`, `tools/memory-tree/README.md`
- S8: `memory/builds/dWellOiledMachine/BACKLOG.md`
- S9: `tools/unattended/adopt-unattended.test.sh`
- S10: `memory/gotchas/retired-name-reintroduced-by-a-fix-pass.md`, `memory/gotchas/INDEX.md`
- S10, the claim: `memory/map/features/unattended.md`, and its renders `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md` and `memory/map/generated/inventories.json`
- S3 and S5, the new functions' render: `memory/map/generated/symbols.json`
- S11: `help/runtime.md`

### Alternatives rejected

- **The finder's fix for M1**, judged UNSOUND by the skeptic: it refused only on the refusal slot.
  The missing `origin/HEAD` case still reaches `HEAD`, because that case returns no refusal.
- **A new verdict V20 for M2.** It is V10's question, whether anybody dispositioned a finished
  build's open ask, asked of one more row shape. A new code needs a number past the generator's
  three, a code-tree branch in `gen_build_index.py`'s selftest and its own README line, for one
  predicate.
- **A V10 widening that counts only DEFERRED.** On an OPEN ask a BLOCKED row is the same released
  hold, and the predicate reads no verb to tell them apart.

## 5. Production-readiness checklist

- security — M1 closes a path that builds a unit's base from an unrelated checked-out branch, which
  a later merge would carry into the default branch. Nothing new is read or written.
- perf / scale — S4 adds one `--lease status` call per `_build` entry per sweep, bounded by
  `cadence.VERB_BOUND`. S7 adds one pass over each finished build's status rows.
- error / empty / loading states — each refusal is one named line, and a lease that cannot be read
  keeps `_build`.
- observability — the refusal and kept lines name the ladder's line, the missing ref or the lease
  verdict.
- risks — a node whose only remote has no `origin/HEAD` and no `GOV_DEFAULT_BRANCH` now has its
  first allocation refused, where before it silently branched from HEAD. The refusal prints its
  remedy. A build whose lease ref is gone keeps `_build` until it is cleared by hand.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no stored data changes shape; S8 adds rows to one backlog file.
- user docs — S11, `help/runtime.md`'s Workspaces section, and S7's line in
  `tools/memory-tree/README.md`.

## 6. Acceptance criteria

- **AC1** — When `python tools/runtime/workspace.py --fixture --plant remote` runs, it prints a line
  opening `PASS remote`. Its detail shows the no-`origin/HEAD` clone refused with a
  `workspace — refused · build branch start` line naming `GOV_DEFAULT_BRANCH`, and the two-remote
  clone refused with a `workspace — refused · remote` line naming `GOV_REMOTE`. Neither clone holds
  `refs/heads/gov/fx/_build` afterwards, and the no-remote repository's `gov/fx/_build` is its `HEAD`.
  Red when: the HEAD start is reached with a remote, so the plant prints `FAIL remote` and a build
  branch made at `side`.
- **AC2** — When the same `--plant remote` run calls `integrate_unit` in the two-remote clone, its
  detail shows `integrate — refused · TOOL-fx-1 · remote` naming `GOV_REMOTE`, and no
  `no branch gov/fx/TOOL-fx-1` line.
  Red when: `integrate_unit` reads slot `[0]` only, skips the fetch and refuses on the missing unit
  branch.
- **AC3** — When `python tools/runtime/workspace.py --fixture --plant build-sweep` runs, it prints a
  line opening `PASS build-sweep`. Its detail shows `_build` kept with
  `the build lease reads live` on the first sweep and reaped on the second, where the lease reads
  `released`.
  Red when: `check_sweep_entry` takes the no-record arm for `_build`, so the first sweep reaps it
  with `no record names it`.
- **AC4** — When `git grep -l "closes TOOL-dWellOiledMachine-62" -- memory/builds/dWellOiledMachine/spec`
  runs, it prints this spec's path and no other. When
  `python tools/memory-tree/gen_build_index.py --asks TOOL-dWellOiledMachine-62 --tsv` runs, its
  `ask` row's third field reads SPECCED, INPROGRESS or CLOSED, following this spec, and its
  fourth reads `TOOL-dWellOiledMachine-997`.
  Red when: no spec links the ask, so the row reads `OPEN` with `-` decided-by, as at base.
- **AC5** — When `cd tools/memory-tree && python backlog.py --selftest` runs, it prints
  `PASS — backlog: all arms held`. With S7's predicate set back to `not drows.get(ask.id)` in the
  working tree, the same run prints `arm FAIL  backlog: V10 — a finished build's ask whose only hold
  released`, and `git checkout -- tools/memory-tree/backlog.py` puts S7 back. Also,
  `grep -n "KEEP" tools/memory-tree/README.md` prints the `- \`V10\`` line.
  Red when: V10 still counts a released DEFERRED row as a disposition.
- **AC6** — When `python tools/memory-tree/gen_build_index.py --check` runs over the tree after the
  pass, it prints no line opening `    V10 `. The same run with S7 in place and S8's rows not yet
  written prints thirteen, one for each ask in §4's table. And
  `grep -c "released when that target went terminal, and no unit closes it" memory/builds/dWellOiledMachine/BACKLOG.md`
  prints 13.
  Red when: a row is missing or names another ask, so its ask reads V10 and check 9 refuses the
  commit.
  cost: two generator runs over the tree.
  figure: 13 is PINNED, measured at 710b9f0c0 on 2026-12-19 by the predicate run §4 names.
- **AC7** — When `git grep -n RESUME_SCHEDULE -- tools/unattended/adopt-unattended.test.sh` runs, it
  prints nothing. When spec 28's AC8 probe,
  `git grep -lE 'RESUME_SCHEDULE' -- tools .claude memory/guides .unattended.conf`, runs, it lists
  only AC8's four homes: govkit.py, unattended_dissolve.py, the unattended kit.toml and the
  unattended-build suite.
  Red when: the comment still spells the key family, so the probe lists the adopt suite as a fifth
  file.
- **AC8** — When `python tools/memory-tree/gotchas.py --for-paths tools/unattended/adopt-unattended.test.sh`
  runs, it lists `retired-name-reintroduced-by-a-fix-pass`. And
  `grep -c "retired-name-reintroduced-by-a-fix-pass" memory/gotchas/INDEX.md` prints a count above 0.
  And `grep -n "retired-name-reintroduced-by-a-fix-pass.md" memory/map/features/unattended.md memory/map/generated/MAP.md`
  prints the claim in the dossier's `gotcha-classes` list and the `MAP.md` row naming `unattended`.
  Red when: the record anchors no path the review cites, or `INDEX.md` was not rendered, or the
  dossier carries no claim, so the last grep prints no line from it.
- **AC9** — When `grep -c "the build lease reads" help/runtime.md` runs, it prints 1, and
  `grep -c "build branch start" help/runtime.md` prints 1. When
  `grep -c "the build lease reads\|build branch start" tools/runtime/workspace.py` runs, it prints
  at least 4: two lines in the docstring and two in the code.
  Red when: the page or the docstring still says the build branch starts at the default tip in
  every case, or says nothing of the kept `_build`.

## 7. Gates

`runtime workspace fixtures` · `runtime session-binding fixtures` · `commit-keys selftest` · `runtime selftest` · `runtime points registry` · `build-index selftest` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `gotchas selftest` · `docs` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/runtime/workspace.py · covers AC1 AC2 · the `remote` plant: a clone with no `origin/HEAD` on `side` and a clone with two remotes, red while line 205's HEAD start is reached with a remote · none
New arm: tools/runtime/workspace.py · covers AC3 · the `build-sweep` plant: `integrate_unit` under `per-unit`, then a sweep under a live build lease, red while a record-less `_build` reads as unheld · none
New arm: tools/memory-tree/backlog.py · covers AC5 · the arm planting a DEFERRED row on a CLOSED target in a CLOSED build, red while V10 counts any status row as a disposition · none

What these gates do not check: the `runtime session-binding fixtures` and `commit-keys selftest` legs
guard `workspace.py` because their suites import it through other modules. Neither suite names it, so
a green there says nothing of S1 to S5, whose plants the `runtime workspace fixtures` leg runs.
`unit_holder.py`'s fixture also calls `integrate_unit` and sets `origin/HEAD` with
`remote set-head origin -a`, so S1 does not refuse it; no arm here proves that. AC6 reads the tree
at one revision: a later backlog can hold a released hold again, and V10 then reds it, which is
the class gate working. Nothing grades that a fix pass leaves a unit's absence probes green, which
S10's record says.

## 8. Open questions

- **F1 — How does the sweep learn that `_build` is live?** (a) `check_sweep_entry` reads the build
  lease for an entry named `BUILD_LEAF` and keeps it while the verdict is not free (S4). (b)
  `integrate_unit` writes a `_build` workspace record carrying the build lease, so the record arm
  holds it. (a) covers `shared` and `per-unit` alike and reuses the injected `read_lease`. (b)
  covers only the `per-unit` creation in `integrate_unit`. Under `shared` the `_build` records are
  unit leases, which release before the build ends. (b) also needs `check_segment` to admit a
  segment opening `_`, which `SEGMENT_RE` refuses today. Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), the option that guards `_build` in every
  `build.worktree` value with one read and no record format change. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Where do the thirteen released holds §4 lists get their disposition?** (a) Thirteen `KEEP`
  rows in this build's own `BACKLOG.md`, in the pass commit, the shape commit 7554681c2 wrote for
  twelve asks and `memory/builds/aClearedLedger/BACKLOG.md` writes across builds. (b) Each DEFERRED
  row rewritten as `KEEP` in place in its own build's file, four files of CLOSED builds. (a) reaches
  the same fold and the same green check while editing one file, and it leaves the other builds'
  records as they landed. A CLOSED row for either goal ask is not admitted, since this unit does not
  judge another build's acceptance (§3). Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), one file edited, no landed record of another build
  rewritten, and every ask still visible as carried open. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-997-adopt-brief,
  from the review 2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1: M1 as S1 to S3, L1
  as S4 and S5, M2 as S6 to S8, L2 as S9 and S10, and the page as S11, each read at base 710b9f0c0.
- rev-2 · 2026-12-19 · S10 · §4 · AC8 · by the fold record
  2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold: S10 gains the `unattended` dossier's claim on the
  new gotcha class, AC8 observes it, and §4 lists the dossier, the four map renders and the key-kind
  check, which finds no other dossier owed.
- rev-3 · 2026-12-19 · §7 · by the fold record
  2026-12-19-prompt-TOOL-dWellOiledMachine-997-fold-2: unit 996 widened the guards at f65af94e3, so the
  leg line gains `runtime session-binding fixtures` and `commit-keys selftest`. The sentence that read
  the `runtime workspace fixtures` guard as five files without `facts.py` goes, since that guard now
  names `facts.py`, and what the two added legs leave unchecked takes its place.

## 10. Reuse audit

The seams extended: `facts.resolve_remote`'s refusal slot, which every other caller of the remote
ladder already reads. `check_sweep_entry`'s injected `read_lease`, `LEASE_NS`, `FREE_VERDICTS` and
`read_lease_row`'s `build` tail, which already resolve a build lease. V10's block and its two arms
in `tools/memory-tree/backlog.py`, extended in place rather than adding a code. The cross-file `KEEP`
row shape of the backlog grammar. The gotcha catalogue and its rendered `INDEX.md`. The probe
`python tools/codebase-map/reuse_lookup.py "refuse a build branch start when the remote ladder refuses or names no default branch"`
ranked `resolve_remote` as a SEAM across fifteen files, the slot S1 and S2 read. Its two siblings,
"keep the build worktree while the build lease is live in the workspace sweep" and "backlog verdict
for a finished build whose ask hold released on a terminal target", ranked name-stem hits only
(`build`, `live`, `build_records`, `build_grammar`), so no seam beyond those above fits. The
reuse-scout records `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a`, `-c` and `-d` name the
workspace kit's own allocation and sweep, which this unit extends in place.

Recall terms used: `python tools/memory-recall/query.py "build branch start remote refusal sweep build lease released hold V10 retired name fix pass" --terms "resolve_remote refusal GOV_DEFAULT_BRANCH resolve_build_branch check_sweep_entry build lease _build V10 KEEP DEFERRED until released hold fix pass retired name"`
