# TOOL-dSettledFork-7 — the actions.free arm judges every write target that names no real device, and the card reader says what the arm admits

**Status:** CLOSED · rev-1 · 2026-12-21 · node d · Tier-2 · base 720fb892 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-7-1-acceptance-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-7-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dSettledFork-7-widen-14.md](../build/2026-12-21-build-TOOL-dSettledFork-7-widen-14.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-7-widen-15.md](../build/2026-12-21-build-TOOL-dSettledFork-7-widen-15.md) | widen | — |
| [2026-12-21-prompt-TOOL-dSettledFork-7-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-7-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-7-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-7-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-7-spec-brief.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-7-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

At `item — none`, the default value of `actions.free` admits a write only where every target is covered.
At base a target spelled `/dev/../<path>` is set aside as a device before any route judges it, so a
command that also writes one record of the routed build is admitted whole. This unit sets aside only a
real device, places every other target where the shell writes it, and makes the card reader's `item`
row say what the arm would answer for the commit it lists.

## 2. Scope (IN)

- **S1** — `tools/hooks/scratch-guard.js#DEVICE_NAME` matches exactly `/dev/null`, `/dev/stdout`, `/dev/stderr`,
  `/dev/tty`, `/dev/fd/<digits>`, and `nul` or `con` in any case with no separator. Every other target,
  one under `/dev/` or one holding a `..` segment included, is placed and judged by `#checkFreeRoutes`
  and by `#checkShellWrites`. Observed by AC1, AC2 and AC3.
- **S2** — On a win32 host, `#buildNativePath` resolves the `.` and `..` segments of an absolute MSYS
  spelling before it folds the drive, so `/dev/../c/x` is placed at `c:/x`, where Git Bash writes it.
  Observed by AC3 and AC4.
- **S3** — `#readCardPreconditions` reads the `item` row of a commit at `item — none` as `#checkFreeAction`
  would: under `read-only-probes`, a commit `#checkFreeRoutes` covers gives an `unjudged` row, so a
  refused commit of the routed build's records lists no `item` row. Its docstring says so. Observed by AC5.
- **S4** — Two cases in `tools/hooks/actions-free.fixture.sh`, `device-targets` and `commit-unready`, and
  their rows in the hook's suite, with one row there calling `#checkShellWrites` over a `/dev/..`
  spelling. Observed by AC1, AC2, AC3 and AC5.
- **S5** — The docs: the comments of `#DEVICE_NAME`, `#buildNativePath`, `#checkFreeRoutes`,
  `#checkShellWrites` and `#readCardPreconditions`, `tools/hooks/README.md` and
  `help/orientation-card.md`. Observed by AC6.

## 3. Non-goals (OUT)

- The act class does not move. A command whose only target is a real device, such as a read ending
  `2>/dev/null`, stays class `write` and refused at `item — none`, as TOOL-dSettledFork-3 left it.
- No other MSYS mount is mapped. A target spelled `/tmp/x` or `/usr/x` with no dot segment is placed as
  at base, under the current drive's root. Git Bash writes it under its own install or temp directory.
  That misplacement predates this build and is left to an ask of its own.
- `#checkShellWrites` keeps its rule for a target in no repository or in another one: it is skipped, and
  the scratch rules of `#checkCommand` own it.
- No change to `#resolveTargetPlace`, to the write gate's order, to the routes table of
  TOOL-dSettledFork-3, to the refusal texts, or to the policy key's values and default.
- `itemRefused` keeps its meaning: the list `#runFreeAction` prints after the arm refused reads the
  `item` row as unmet, as at base.
- No edit under `tools/unattended/`, which is TOOL-dSettledFork-8's write set. No edit of the pre-push
  hook, the lander or `tools/run-gates/run-gates.sh`.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### Where it stands at base

`tools/hooks/scratch-guard.js@86050e27:2357` defines `DEVICE_NAME` as `/^(?:nul|con|\/dev\/.+)$/i`. Two
readers test it, and no file outside the hook names it:

- `#checkFreeRoutes` filters its write targets through it before `deriveTargetRoute` places any, so a
  matched target reaches no route.
- `#checkShellWrites` skips a matched target before it places it.

`/dev/../<path>` matches, so both readers set it aside. With a record of the routed build in the same
command, the records route alone covers the act and `#checkFreeAction` admits it. Git Bash and Linux both
write such a target at `/<path>`. This is the closing review's medium finding, id 1, in
`2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1`.

`#buildNativePath` folds a leading `/<letter>/` to `<letter>:/` on win32 and returns every other string
as written. `path.resolve` then reads `/dev/../c/x` against the current drive's root, so on win32 the
target lands at `<drive>:/c/x`, not at `c:/x`. Measured at this writing on node d with base `720fb892`:
`#checkShellWrites` over `echo x > /dev/../<drive>/<repo>/f.md` in a fresh repository answers null, and
over the same target spelled without `/dev/..` it answers a witness naming the repository.

`#readCardPreconditions` reads the `item` row as `unjudged` only where `actions.free` reads
`recorded-anything` and `itemRefused` is unset. Under `read-only-probes` it answers `unmet`, though since
TOOL-dSettledFork-3 the arm admits a commit `#checkFreeRoutes` covers. `#checkOriented` lists every row
after it refuses a commit for its READY line or its tree, so a records commit refused there names an
`item` boundary step the commit does not need. This is the same review's low finding, id 3.

### The device set

```js
const DEVICE_NAME = /^(?:[Nn][Uu][Ll]|[Cc][Oo][Nn]|\/dev\/(?:null|stdout|stderr|tty|fd\/[0-9]+))$/
```

The Windows names keep any case, as Windows reads them. The `/dev/` names are exact and lower case,
since `/DEV/NULL` is a file on Linux. A spelling the set misses is placed and judged, which errs toward a
refusal. `/dev/zero` and `/dev/tcp/<host>/<port>` are now judged as paths, and at `item — none` the lane
alone can cover them.

### The dot segments of an MSYS spelling

On win32, `#buildNativePath` first rewrites a string that opens with one `/`, not two, and holds a `.`
or `..` segment, through `path.posix.normalize`. Then the drive fold runs as at base.

| Spelling | At base | After |
|---|---|---|
| `/dev/../c/x` | `/dev/../c/x`, placed at `<drive>:/c/x` | `c:/x` |
| `/aa/./../c/y` | `/aa/./../c/y` | `c:/y` |
| `/c/x/../y` | `c:/x/../y` | `c:/y` |
| `//sv/hh/../x` | `//sv/hh/../x` | `//sv/hh/../x` |

A UNC spelling keeps its two slashes, since `path.posix.normalize` would fold them to one. Off win32 the
function is the identity, as at base, and `path.resolve` already reads the dot segments where the shell
does. Every caller of `#buildNativePath` gains the same placement, the write gate `#checkRouted`, both
arms here and `tools/hooks/annotations-read.js` among them. None of them depended on the misplaced form.

### Both arms

Both readers test the one constant and place a target through the one pair, `#buildNativePath` and then
`#resolveTargetPlace`. So S1 and S2 close the spelling in both, and no second copy exists to drift.

They diverge after placement, as at base. `#checkFreeRoutes` refuses a target in another repository or
worktree, and covers one in no repository only through the lane. `#checkShellWrites` skips both. So a
`/dev/..` spelling that leaves every repository is refused by the main loop's arm at `item — none` and
left to the scratch rules for a role agent, as any other path outside the session's repository is.

### The card reader's item row

The `item` read keeps every early answer it has. At `item — none`, with `itemRefused` unset, it reads the
key as `#checkFreeAction` reads it: absent or refused reads `read-only-probes`.

- `recorded-anything` gives the `unjudged` row it gives at base.
- `read-only-probes` asks `#checkFreeRoutes` over the payload as a `commit`, with this `toplevel`, the
  card's build and `env`. It asks only where the payload is given, `#deriveActClass` reads it `commit`,
  and `#resolveRoleRoot` over its `cwd` is this `toplevel`, the root the arm itself would read. A `{ witness }` gives an `unjudged` row whose `what` is the witness. A refusal or a throw
  leaves the row `unmet`, since the arm refuses on both.
- Anything else stays `unmet`.

`#readCardPreconditions` takes two more fields, `payload` and `env`. `#checkOriented` passes its `data`
and `process.env` on the list read it makes after a refusal, and on no other read. `#runFreeAction`
passes neither, and sets `itemRefused` as at base.

The extra read runs only on a commit already refused, at `item — none`, under `read-only-probes`. It
costs one conf read and the staged-path read `#checkFreeRoutes` makes.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `payload`, `env` | fields of the reader's one argument | `tools/hooks/scratch-guard.js#readCardPreconditions` |
| `device-targets` | fixture case: the device set at `item — none` | `tools/hooks/actions-free.fixture.sh` |
| `commit-unready` | fixture case: a records commit refused for its READY line | `tools/hooks/actions-free.fixture.sh` |

No function is minted, so the codebase map's symbols do not move.

### The fixture cases

Both run under `read-only-probes` at `item — none`, over `write_fixture_routes`, with no ledger row, so
the lane is shut. `UTOP` is the scratch tree in the shell's spelling: `$TOP` with a leading `<letter>:/`
written `/<letter>/`, or `$TOP` itself off win32.

| Case | Call label | Command or index |
|---|---|---|
| `device-targets` | `echo > tFix and /dev/..` | `echo x > $REC; echo y > /dev/..$UTOP/src/a.js` |
| `device-targets` | `echo > tFix and devices` | `$REC`, then `/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/tty`, `/dev/fd/3`, `NUL` and `con`, one redirect each |
| `device-targets` | `echo > /dev/null alone` | `echo y > /dev/null` |
| `device-targets` | `echo > tFix and /dev/zero` | `echo x > $REC; echo y > /dev/zero` |
| `commit-unready` | `commit tFix` | the stored card holds the sentinel READY line, the scratch tree and the route; the index holds `$REC` alone |
| `commit-unready` | `commit src` | the same card; the index holds `src/a.js` alone |

### What it does not check

- A device spelling outside the set that a host does treat as a device, such as `/DEV/NULL` under Git
  Bash. It is judged as a path, so it is refused where no route covers it.
- A backslash spelling such as `/dev\..\c\x`. The write scan reads the word as the shell quotes it, and
  this unit adds no reading of escapes.
- A symlink inside the dot segments. The fold is lexical, as `path.resolve` already is.
- That the `item` row's `unjudged` answer is what the arm says for the same commit a moment later. The
  index can move between the two reads.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/actions-free.fixture.sh`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `help/orientation-card.md`
- `memory/project/shell-role.txt`, the rows of the fixture and the suite where the pass grows them; a raise
  is a widen the main loop records at the close

### Alternatives rejected

- Folding the dot segments of every target in each arm. Two arms would carry two copies of one placement,
  and the write gate and the annotations hook would keep the old one.
- Having the reader call `#checkFreeAction`. Under `recorded-anything` that call appends to the free-actions
  log, and a listing must write nothing.
- Correcting the reader's docstring alone. The skeptic judged the reader's fix sound, and a refusal that
  names a step the commit does not need costs the operator a turn.

## 5. Production-readiness checklist

- security — S1 and S2 narrow what `item — none` admits: a target the shell writes is judged where it
  lands. S3 changes refusal text alone and admits nothing. The fold changes placement for a win32
  dot-segment MSYS spelling in every reader of `#buildNativePath`, each toward where the shell writes.
- perf / scale — one regular-expression test per target, as at base. The reader's extra read runs only on
  an already refused commit at `item — none`.
- error / empty / loading states — a throw inside the reader's new read leaves the row `unmet`, the arm's
  own answer to a throw. A throw elsewhere in a row stays `unjudged`, as at base.
- observability — a refusal names the `/dev/..` or `/dev/zero` target that stopped it, in the line
  TOOL-dSettledFork-3 prints.
- risks — a script that writes `/dev/zero` or `/dev/random` beside a record at `item — none` is now
  refused. Such a write needs an item.
- testing — fixture cases that feed the real hook a payload in a scratch repository, a direct call of
  `#checkShellWrites` over a fresh repository, and their rows in the hook's suite, which is slow and so
  OWED at the close.
- migration — none. No stored file changes shape.
- user docs — `help/orientation-card.md` and `tools/hooks/README.md`.

## 6. Acceptance criteria

`AF` is `bash tools/hooks/actions-free.fixture.sh --plant`. The builder adds the two cases first and runs
them over the BASE hook, which is each red reading, then again after the change. Each runs in seconds.

`SW` is the direct call of `#checkShellWrites` below, run from the checkout's root. It makes a fresh
repository, asks the arm about one `/dev/..` target inside it and about `/dev/null`, and prints both
answers. The shell's spelling of the repository is built inside the script from its drive spelling, so
no argument conversion of Git Bash rewrites it. Run at this writing over the BASE hook on node d, it
printed `null` twice.

```bash
d=$(mktemp -d) && git -C "$d" init -q && w=$(cd "$d" && { pwd -W 2>/dev/null || pwd; }) && node -e '
const g = require(process.argv[1]); const w = process.argv[2]; const u = w.replace(/^([A-Za-z]):/, (m, l) => "/" + l)
const run = (c) => JSON.stringify(g.checkShellWrites(c, { tool_name: "Bash", cwd: w, agent_type: "gov-spec-writer", session_id: "s" }, { CLAUDE_PROJECT_DIR: w }))
console.log(run("echo x > /dev/.." + u + "/f.md")); console.log(run("echo x > /dev/null"))' ./tools/hooks/scratch-guard.js "$w"; rm -rf "$d"
```

`NP` is the direct call of `#buildNativePath` below, run from the checkout's root over four spellings. The
drive letter `q` is joined inside the script, so no shell rewrites the spelling before node reads it. Run
at this writing over the BASE hook on node d, it printed `/dev/../q/x /aa/./../q/y //sv/hh/../x q:/x`.

```bash
node -e "const b=require('./tools/hooks/scratch-guard.js').buildNativePath; const q='q'; console.log([b('/dev/../'+q+'/x'), b('/aa/./../'+q+'/y'), b('//sv/hh/../x'), b('/'+q+'/x')].join(' '))"
```

- **AC1** — When `AF device-targets` runs, the call `echo > tFix and /dev/..` exits 2, and its refusal holds
  `Two acts are admitted at item` and `/dev/..`.
  Red when: it exits 0 naming `the records of tFix`, as the BASE hook answers it.
- **AC2** — When `AF device-targets` runs, `echo > tFix and devices` exits 0 naming `the records of tFix`;
  `echo > /dev/null alone` exits 2 with `it names no path this check can judge`; and
  `echo > tFix and /dev/zero` exits 2 naming `/dev/zero`.
  Red when: a real device is judged as a path, so the first exits 2, or `/dev/zero` is still set aside,
  so the last exits 0 as at BASE.
- **AC3** — When `SW` runs, its first line is a JSON object whose `witness` holds `allowance not located`,
  so the target was placed inside the fresh repository, and its second line is `null`.
  Red when: the first line is `null`, as at BASE where the target is set aside, and on a win32 host also
  where S1 holds and S2 does not.
  fixture: the fresh repository is made and removed by the command itself.
- **AC4** — When `NP` runs on a win32 host, it prints `q:/x q:/y //sv/hh/../x q:/x`.
  Red when: the fold is cut and the first word reads `/dev/../q/x`, as at BASE, or the UNC word loses a slash.
  fixture: off win32 the function is the identity before and after, so this observation is a win32
  host's; node d is one.
- **AC5** — When `AF commit-unready` runs, `commit tFix` exits 2 listing ` ¶   ready — ` and no
  ` ¶   item — ` row, and `commit src` exits 2 listing both.
  Red when: `commit tFix` lists the `item` row, as at BASE, or `commit src` loses it, so a commit the arm
  refuses reads as admitted.
- **AC6** — When `git grep -nE 'fd/<n>' -- help/orientation-card.md tools/hooks/README.md` and
  `git grep -nE 'no .item. row' -- help/orientation-card.md tools/hooks/README.md` run, each prints a line
  for each file; `git grep -n 'DEVICE_NAME.test(' -- tools/hooks/scratch-guard.js` prints the line in
  `#checkShellWrites` and the line in `#checkFreeRoutes` alone; and
  `node -e "require('./tools/hooks/scratch-guard.js')"` exits 0.
  Red when: a page still lists every `/dev/` path as no path, or says a refused commit always lists the
  `item` row, or a third reader tests the constant.
  figure: the reader grep prints two lines, PINNED at base `720fb892`; a third is a reader this design
  does not name.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `scratch-guard self-test` · `spawn-guard self-test` · `hook destinations (every declared hook path ships)` · `docs` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms`

The last two are named because the shell-role ledger's guard holds them. Every self-test here is OWED, the
two guard suites being slow. The main loop starts one only on the owner's typed opt-in, and the direct
checks under the acceptance criteria observe each arm.

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 · the rows of `device-targets`; red with the BASE `DEVICE_NAME` restored · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC3 · one row calling `checkShellWrites` over a fresh repository as `SW` does; red with the BASE `DEVICE_NAME` restored · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC5 · the rows of `commit-unready`; red with the reader's new read cut · none

## 8. Open questions

- **F1** — How is a target holding a `..` segment placed on win32, where `path.resolve` reads `/dev/../c/x`
  against the current drive? (a) `#buildNativePath` resolves the dot segments of an absolute MSYS spelling
  before its drive fold, so every reader places it where Git Bash writes it. (b) Both arms refuse an
  absolute target holding `..` as one that cannot be placed. Under (b) a legitimate spelling is refused,
  and `#checkShellWrites`, which skips what it cannot place, would need a refusal it has never had.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-21 · initial draft from `2026-12-21-prompt-TOOL-dSettledFork-7-spec-brief`, read against
  the code at `720fb892`, for findings id 1 and id 3 of
  `2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1`.

## 10. Reuse audit

The build's scout record, `2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md`, names
`tools/hooks/scratch-guard.js#readRedLane` and `#checkFreeRoutes` as the arm's seams. This unit extends
them in place and builds nothing beside them. It narrows the one constant `#DEVICE_NAME`, which both arms
already read. It corrects the one placement, `#buildNativePath`, which every reader already calls. And
the card reader asks the existing `#checkFreeRoutes` rather than restating its routes. The recall query
found the finding itself, its brief, and the two earlier asks of the stop, TOOL-aAnsweredPark-3 and
TOOL-aNamedWedge-3, and no other reader of the device set.
Recall terms used: device name dev null write target traversal actions.free item none card preconditions
unjudged buildNativePath msys drive fold.
