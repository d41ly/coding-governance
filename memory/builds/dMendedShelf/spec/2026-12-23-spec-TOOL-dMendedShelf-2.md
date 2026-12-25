# TOOL-dMendedShelf-2 — the scratch-guard self-test's red arms re-grounded on the hook as it stands, and its unbound `sgg_rc` fixed

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 2 · closes TOOL-aCarriedStop-7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-2-widen-4.md](../build/2026-12-23-build-TOOL-dMendedShelf-2-widen-4.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-2-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-2-revision.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The scratch-guard self-test is red on the daily held job at `dcfa9270` (run 51049694464). Twelve arms
print FAIL, and the suite then aborts under `set -u` on an unbound `sgg_rc`, so every arm after it
goes unread. This unit makes each of those twelve arms read the hook as the recorded units meant it
to behave. One arm is red because of a real defect, and the hook is fixed for it. It also removes the
abort, so the suite reaches its floor check again.

## 2. Scope (IN)

Each item names the held arm by its label, and §4 "The reds, classed" gives its cause and the record
behind it.

- **S1** — The four scratch-root text arms re-grounded on the texts TOOL-dWellOiledMachine-964 moved
  into `tools/hooks/messages.json`: the empty-var arm, the `${TEMP}` arm, the tmp arm and the
  posix-root arm. Each keeps the facts it asserted, in the order the new text prints them. Observed
  by AC1.
- **S2** — Three needles re-pointed to the table's spelling, as 964 did for their siblings: L-AC3's
  role-arm refusal, BR8-AC2 and BR7-AC5. Observed by AC2.
- **S3** — L-AC3's structural probe reads `readRedLane`, where TOOL-dSettledFork-3 S1 moved the lane's
  reading out of `checkRouted`. It still asserts that the lane is asked only after the spec class has
  returned. Observed by AC3.
- **S4** — D-AC5's no-run-state arm stops matching the route-tail sentence. Its negative test reads
  the dispatched text's own sentence instead of `unit is buildable`. Observed by AC4.
- **S5** — BR7-AC7's throw stub is scoped to the arm's own target, as the BR92-AC4 stub
  (`sgdrthrow.js`) already is, so the message loader resolves and the refusal names the arm. The two
  comments that describe the old stub are rewritten. Observed by AC5.
- **S6** — The hook fix. `tools/hooks/scratch-guard.js#readCard` labels the card `(legacy card)`
  wherever the card it reads is the legacy home, including when the kickoff checker's
  `--card --path` printed that path. WOM38 AC6 then passes unchanged. Observed by AC6.
- **S7** — Every fixture repository the suite creates names its branch with `-b main`, so no arm
  depends on the node's `init.defaultBranch`. The W-AC4 Read near-miss then reads an empty stderr.
  Observed by AC7.
- **S8** — `run_grant_hook` sets `sgg_out` and `sgg_rc` in its caller's shell. Its two
  command-substitution callers, SGG AC1 and the SGR AC8 loop, call it bare, so neither reads an
  unbound or stale status. Observed by AC8.

## 3. Non-goals (OUT)

- Any change to an arm's verdict on a behaviour that no recorded unit changed on purpose. The one
  arm in that class, WOM38 AC6, keeps its assertion and the hook moves (S6).
- New arms, a moved `FLOOR_ASSERTIONS`, or a change to any rule, class or admission of the hook. Each
  re-grounded arm keeps its assertion count.
- The arms after the abort that this unit does not touch: the TOOL-dWellOiledMachine-964 section and
  the floor check. The held log has never printed them since the abort, and the owed full run is
  their first reading (see Edges).
- The shell-write scan, which is TOOL-dMendedShelf-1's (README "Build-level rules"). The two units
  share these files, and this unit goes second.
- TOOL-dMendedShelf-1's SW94 rows and the `scan_walk_spellings` block of
  tools/hooks/scratch-guard.test.sh that holds them, and `#readCommandWalk` of
  tools/hooks/scratch-guard.js. That unit is CLOSED, so this unit changes none of them and no
  criterion here reads them. §4 "The fixture branch" and "The status" say where S7's and S8's edits
  sit beside the block.
- `tools/hooks/README.md` and `help/` pages. Neither quotes a text this unit moves: a grep of `help/`
  and of the hooks README for `legacy card` found nothing on 2026-12-23.
- A kit version constant. The lander mints the hooks kit's bump, as for TOOL-dSettledFork-3.

### Edges

- **hands-off** external — the full suite run, owed to the owner's typed `slow suites:` and then to
  the daily held job, whose green at the default branch's tip is the accept line of
  TOOL-aCarriedStop-7. A red that run prints in an arm this unit does not touch is filed as an ask
  against the suite, and this unit's ask stays open until that run is green.

## 4. Design

### The reds, classed

The held log (run 51049694464, extracted 2026-12-23 to the session scratchpad and not tracked)
prints 12 `FAIL` rows and then `line 3214: sgg_rc: unbound variable`. That figure is PINNED, read from
that log on 2026-12-23. `tools/hooks/` is byte-identical at `dcfa9270` and at BASE `e0f261ed`, so
every red stands at BASE. Each red is classed from the log and the source together, before any fix,
as the README requires.

Each class was read again at the build tip `d4406ae1` on 2026-12-23, after TOOL-dMendedShelf-1 closed
at rev-3 (pass commit `6a242d2483`). That unit moved the suite and the hook (blob ids below). Its
suite change is 59 inserted lines and nothing else, so every arm line above `@2a1ad30d:2053` keeps
its number and every one below moves down 59. Its hook change is confined to the command scan and
the file's header comment: `#readCommandWalk`, `#readHeredocBodies`, `#buildCommandView`,
`#scanWriteTargets` and `#scanCommandHeads`. Every row
below still fails at the tip for the cause it gives. Unit 1 turned none, and the last column names
the reading. The table's text and the kickoff checker did not move.

| # | Read at the tip |
|---|---|
| 1 to 4 | `P` at the tip: each stderr matches its tip pattern in "The text arms" and no BASE pattern, so each arm's BASE `case` still reds |
| 5 | AC6's `readCard` call at the tip returned the bare legacy path with no label |
| 6 | AC7's Read probe under `init.defaultBranch=master`: the BASE init line's fixture printed `driver.reads unread`, and the `-b main` fixture an empty stderr |
| 7, 9, 10 | AC2's reading: each BASE needle is in no text of the table, and the suite line still carries it. Row 10's deny runs through the scan unit 1 rewrote, and that deny was not re-run here; only its needle was read |
| 8 | the BASE expression of "The lane probe" prints `false` at the tip, and the tip expression `true` |
| 11 | AC5's probe with the BASE stub: the `gov-builder` stderr carries `render-message.js not loaded` |
| 12 | the route-tail text still carries `unit is buildable`, and the suite line still greps it |
| 13 | the suite still runs under `set -u` (`@2a1ad30d:15`); the 2 `$(run_grant_hook` callers stand, and the first read of `sgg_rc` is now `@2a1ad30d:3273`, the line the held log printed as 3214 |

| # | Arm (held label) | Class | Cause |
|---|---|---|---|
| 1 | the empty-var deny names the variable | OWN, stale | 964 re-spelled the text; its S7 owed this re-point |
| 2 | the `${TEMP}` deny names TEMP | OWN, stale | as 1 |
| 3 | the tmp deny keeps its sentence, prefix, target, roots | OWN, stale | 964 prints the kind sentence before the target |
| 4 | the posix-root deny, same four | OWN, stale | as 3 |
| 5 | WOM38 AC6 the legacy card alone is read | OWN, hook defect | see "The legacy label" |
| 6 | W-AC4 near-miss: a Read is not a write tool | OWN, runner-exposed | the fixture inherits `init.defaultBranch` |
| 7 | L-AC3 gov-builder writing a spec | OWN, stale | 964 retired `a spec path` |
| 8 | L-AC3 checkRouted asks checkRedLane | OWN, stale | TOOL-dSettledFork-3 S1 moved the reading to `readRedLane` |
| 9 | BR8-AC2 a suite by absolute path | OWN, stale | 964 lower-cased the text, and re-pointed O-AC3 and BR8-AC1 only |
| 10 | BR7-AC5 allowance-out | OWN, stale | 964 lower-cased the text, and re-pointed BR7-AC4 only |
| 11 | BR7-AC7 a throw in the arm | OWN, stale | the unscoped stub defeats 964's message loader |
| 12 | D-AC5 no run-state file | OWN, stale | 964's own re-point added a needle the route-tail text carries |
| 13 | the abort at `sgg_rc` | OWN | a status set inside `$(...)` (the `status-set-in-a-subshell` gotcha) |

No red is classed runner-environment, so this unit leaves none standing under brief A4. Row 6 is
own-code that the runner exposes. The runner's git defaults to `master`, and so does node d's. Node d
reads that from `C:/Program Files/Git/etc/gitconfig`, checked 2026-12-23. So `refs/heads/main` names
no commit in the fixture, the policy reader refuses, and its witness line reaches the stderr that the
arm requires to be empty.

Blob ids. At BASE: `tools/hooks/scratch-guard.test.sh` b6592be4 and `tools/hooks/scratch-guard.js`
f35df1aa. At the tip `d4406ae1`: `tools/hooks/scratch-guard.test.sh` 2a1ad30d and
`tools/hooks/scratch-guard.js` 13e16cb8. The same at both: `tools/hooks/messages.json` 06f4a54c and
`skills/session-kickoff/manifest-check.sh` 1004ec15. Every location below cites the tip's blobs. The
text each one names is the same at BASE, and below the word BASE names that text, the one this unit
starts from.

### The text arms (S1)

The arms sit at `tools/hooks/scratch-guard.test.sh@2a1ad30d:461`, `@2a1ad30d:471`,
`@2a1ad30d:485` and `@2a1ad30d:542`. The hook's stderr for each payload was read on 2026-12-23 by
piping the arm's payload to the hook under `run`'s fixture environment. Each `case` pattern becomes
the tip pattern below, and the ok and FAIL labels stay as they are, so the held log still joins them.

```
arm         BASE pattern                                                    tip pattern
empty-var   *'$TMPDIR is EMPTY'*'lands at the filesystem root'*             *'(`empty-var`)'*'lands at the filesystem root'*$'\n''$TMPDIR'$'\n'*
${TEMP}     *'$TEMP is EMPTY'*                                              *'(`empty-var`)'*$'\n''$TEMP'$'\n'*
tmp         *"BLOCKED by scratch-guard"*'/tmp/hyg'*"appdata/local/temp"*"$SENT_TMP"*     *"BLOCKED by scratch-guard"*"$SENT_TMP"*'/tmp/hyg'*"appdata/local/temp"*
posix-root  *"BLOCKED by scratch-guard"*'/mir/x'*"appdata/local/temp"*"$SENT_POSIX"*     *"BLOCKED by scratch-guard"*"$SENT_POSIX"*'/mir/x'*"appdata/local/temp"*
```

The facts each arm asserts do not change: the variable named on its own line, where the bytes land,
the shared prefix, the kind sentence, the target and a resolved root. Only their order follows the
table's layout, which prints each kind paragraph above its targets and roots.

### The re-pointed literals (S2)

| Arm | Line | BASE needle | Tip needle | Table key |
|---|---|---|---|---|
| L-AC3 role arm | `tools/hooks/scratch-guard.test.sh@2a1ad30d:1518` | `a spec path` | `a path of a class its writer may not write` | `hooks.scratch-guard.role-writer.writer` |
| BR8-AC2 | `tools/hooks/scratch-guard.test.sh@2a1ad30d:1714` | `No checkout root was found` | `no checkout root was found` | `hooks.scratch-guard.role-gate.no-root` |
| BR7-AC5 | `tools/hooks/scratch-guard.test.sh@2a1ad30d:1889` | `The remedy is the driver's` | `the remedy is the driver's` | `hooks.scratch-guard.shell-write.outside-allowance` |

The L-AC3 needle is the one 964 gave BR9-AC4 for the same refusal
(`tools/hooks/scratch-guard.test.sh@2a1ad30d:1317`). The other needles of each arm already match and
are kept.

### The lane probe (S3)

`tools/hooks/scratch-guard.test.sh@2a1ad30d:1526` evaluates the following over the hook's
`checkRouted` source:

```
BASE  const t = String(require(process.argv[1]).checkRouted); const s = t.indexOf("checkRoleWrite('spec'"); s >= 0 && t.indexOf('checkRedLane') > s
tip   const t = String(require(process.argv[1]).checkRouted); const s = t.indexOf("checkRoleWrite('spec'"); s >= 0 && t.indexOf('readRedLane') > s
```

`tools/hooks/scratch-guard.js#checkRouted` now calls `#readRedLane`, which asks `#checkRedLane`
itself (TOOL-dSettledFork-3 S1). Read on 2026-12-23, the spec-class return sits at offset 3708 of
`checkRouted`'s text and the first `readRedLane` at 4113. Both offsets are DERIVED, and re-running the
expression re-derives them. The ok and FAIL labels name `readRedLane`.

### The no-run-state arm (S4)

`tools/hooks/scratch-guard.test.sh@2a1ad30d:2276` fails when the context matches any of three
needles. The second needle, `unit is buildable`, is one 964 added. The route-tail text
`hooks.scratch-guard-subagent.route-tail` ends "unless a routed unit is buildable", and every routed
context carries that text, so the arm reds on a correct hook. The tip needles are
`grep -Fxq 'TOOL-xFix-1'`, `grep -Fq 'A dispatched unit is buildable'` and `grep -Fq 'dispatch row'`.
The middle one is the needle the arm's positive twin already reads, two rows above it.

### The throw stub (S5)

The stub at `tools/hooks/scratch-guard.test.sh@2a1ad30d:1954` makes every `fs.existsSync` throw.
`tools/hooks/scratch-guard.js#loadMessages` resolves `render-message.js` through `#resolveKitDir`,
and that walk calls `fs.existsSync` too. So the refusal composed in `main`'s catch comes out as the
loader's stand-in text, `render-message.js not loaded`. The tip stub throws only on the arm's own
target, the first path `#resolveTargetPlace` probes inside `#checkShellWrites`:

```
const fs = require("fs"); const real = fs.existsSync; fs.existsSync = function (f) { if (String(f).endsWith("a.py")) throw new Error("stub: existsSync throws"); return real(f) }
```

This is the shape of the BR92-AC4 stub at `tools/hooks/scratch-guard.test.sh@2a1ad30d:2544`. A direct
run on 2026-12-23 piped the arm's payload to the hook in a scratch repository. With this stub, the
`gov-builder` call exited 2 naming `the shell-write arm threw` and `stub: existsSync throws`, and the
main-loop call exited 0 with an empty stderr. With the BASE stub, the first call printed the
stand-in text. The comment above the arm and the BR92-AC4 comment that calls BR7-AC7's stub one
"which throws on every path" are rewritten, so the suite states the stub once and correctly.

### The legacy label (S6)

TOOL-dWellOiledMachine-73's F2 pick (b) made `--card --path` print the legacy file
`<git-common-dir>/orientation/<sid>.md` wherever no binding exists
(`skills/session-kickoff/manifest-check.sh@1004ec15:1116`). That spec's own §4 says `readCard` names
such a card `(legacy card)`. But `#readCard` sets `shown` to the printed path in its checker branch
(`tools/hooks/scratch-guard.js@13e16cb8:1313`), and that branch returns the card before the labelled
fallback at `@13e16cb8:1329` is reached. So the label never prints. A direct call on 2026-12-23 at
the tip confirmed it. `readCard` was given a scratch common dir and a stub checker printing that
dir's legacy file, and it returned the bare path.

The fix: in the checker branch, where `buildComparablePath` of the printed path equals that of
`path.join(commonDir, 'orientation', sid + '.md')`, `shown` gains ` ${LEGACY_CARD}` as the fallback
branch already spells it. Nothing else in `readCard` moves. The label is a display value. No reader
parses it, and `tools/runtime/session_binding.py#read_card_view` already labels the same file the same
way. The function's comment states both routes.

The arm is not re-grounded instead because both 73's §4 and WOM38 AC6 state the label. Re-grounding
would rewrite an arm to agree with a defect, which the brief's non-goals refuse.

### The fixture branch (S7)

The suite's 10 `init -q` call sites were PINNED by a grep at 2a1ad30d on 2026-12-23, the same count
as at b6592be4. Each gains `-b main`, the idiom `tools/hooks/annotations-read.test.sh` and
`tools/lib/resolve-python.test.sh` already use. Two of them sit above TOOL-dMendedShelf-1's
`scan_walk_spellings` block, which runs from `@2a1ad30d:2057` to `@2a1ad30d:2114`, at `@2a1ad30d:719`
and `@2a1ad30d:1091`. The other eight sit below it, from `@2a1ad30d:2476` to `@2a1ad30d:3354`. The
block holds no `init -q` line, and the edit touches no line inside it. No arm compares a fixture's branch to a literal: the three readers of a fixture's branch
(`SG_LANE_ON`, `SGDR_MAIN` and `SGR_REF`) derive it from `symbolic-ref`. A grep found one main-loop
read tool driven outside `run_read`, and it is the W-AC4 arm itself. The DR-AC1 row "main-read-default"
pins that a main-loop Read under the default `driver.reads` says nothing. So a fixture whose `main`
resolves gives W-AC4 its empty stderr.

### The status (S8)

`run_grant_hook` (`tools/hooks/scratch-guard.test.sh@2a1ad30d:3265`) ends `sgg_rc=$?` inside the hook
pipeline's shell. Its callers at `@2a1ad30d:3272` (SGG AC1) and `@2a1ad30d:3321` (the SGR AC8 loop)
capture its stdout with `$(...)`, so the assignment happens in a subshell. The first read aborts the
suite under `set -u`. The second, if reached, reads whatever status the last bare call set. The tip
function writes the hook's stdout to a file under `$TMP` and then assigns `sgg_out` from that file and
`sgg_rc` from the hook's exit, both in the caller's shell. Every caller calls it bare. The callers
that already discard its stdout with `>/dev/null` keep working, since it now prints nothing. The
function and both callers that are made bare sit below the `scan_walk_spellings` block, and none of
its SW94 rows calls `run_grant_hook`.

### The probes

These are probes, not suite runs. They are kept under the run's scratch, and each is read on the BASE
files (`git show d4406ae1:<path>` into the scratch, the text this unit starts from) and again at the
unit's own tip.

- `P` pipes one JSON payload to the hook. It uses the environment that
  `tools/hooks/scratch-guard.test.sh#run` sets: HOME, USERPROFILE, TEMP and TMP, with TMPDIR empty.
  It can take an optional `node -r <stub>`, and it prints the exit code and stderr.
- The slice is the suite's lines from `SGG="$TMP/sgg"` through the last SGR AC8 row. It runs under
  `set -u` with the definitions it reads extracted from the suite: `resolve_python`, `HERE`, `HOOK`,
  `TMP` and the `pass` and `fail` counters. The suite's `check_suite_grant` call is excluded, so the
  slice is not a suite start.

### Inventory

None minted. The tip stub is written to the file the arm already uses, `$TMP/sw7throw.js`.

### Rollout

The unit's order is 2. It follows TOOL-dMendedShelf-1, CLOSED at rev-3, which edited both of these
files (README "Build-level rules"). This unit's edits sit in other functions and other arms. No criterion
here reads that unit's output, so the ordering is a sequence, not an edge.

### Files touched (estimate)

- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/scratch-guard.js`, the `#readCard` label alone

### Alternatives rejected

- Re-grounding WOM38 AC6 on the unlabelled path. Rejected by the brief's non-goal: no recorded unit
  meant to drop the label (S6).
- Setting `GOV_DEFAULT_BRANCH` around the W-AC4 arm alone. That fixes the instance and leaves nine
  fixture repositories on the node's default (the charter's `[class]` rule).
- Scoping the throw stub by call stack, throwing only where `new Error().stack` names
  `checkShellWrites`. It works too, but it would be a second stub idiom in one suite, where the
  path-scoped one already exists and the direct run showed it reaching the arm first.

## 5. Production-readiness checklist

- security — no rule, class, admission or refusal moves. One refusal's card cell gains a label. The
  suite's throw stub narrows to the arm it tests, which makes that arm a check of fail-closed again.
- perf / scale — one extra path compare per `readCard` call that the kickoff checker answers.
- error / empty / loading states — unchanged. The loader's stand-in and `main`'s catches are not
  edited.
- observability — a refusal naming a legacy card says so, as 73's §4 states.
- risks — `-b main` at every fixture init could turn an arm that passes today only because `main` is
  absent. The grep in §4 found no such arm. The owed full run is the check for arms the probes do not
  read.
- testing — the direct probes of §4 and §6, read red on the BASE files and green at the tip. The
  suite is slow, so its full run is OWED to the owner's typed `slow suites:`.
- migration — none. An adopter copy-installing the hooks kit gets the corrected suite and the label
  at its next upgrade, and the lander mints the version.
- user docs — N/A. No `help/` page quotes a text this unit moves, and no page describes the legacy
  card.

## 6. Acceptance criteria

`P` and the slice are §4's probes. Each criterion is read on the BASE files for its red, and then at
the tip.

- **AC1** — When `P` pipes each of the four payloads `cp x $TMPDIR/y`, `echo x > ${TEMP}/y` (with
  `delete process.env.TEMP` as its prelude), `echo x > /tmp/hyg` and `mkdir -p /mir/x` to
  `node tools/hooks/scratch-guard.js`, each stderr matches its arm's tip pattern in §4 "The text
  arms", and matches none of the BASE patterns.
  Red when: a fact the tip pattern names is cut from a scratch copy of `tools/hooks/messages.json`,
  such as `lands at the filesystem root` from `hooks.scratch-guard.scratch-root.empty-var`, and the
  pattern still matches.
- **AC2** — When `node -e` reads `tools/hooks/messages.json` and tests each needle in §4 "The
  re-pointed literals", every tip needle is a case-sensitive substring of its key's text, and every
  BASE needle is a substring of no key's text. Also, `grep -nF` prints each tip needle on its arm's
  line of the suite file tools/hooks/scratch-guard.test.sh.
  Red when: a needle differs from its key's text by one byte, case included, as
  `No checkout root was found` does at BASE.
- **AC3** — When `node -p` evaluates §4's tip expression with `tools/hooks/scratch-guard.js` as its
  argument, it prints `true`, and the BASE expression prints `false`.
  Red when: a scratch copy of the hook calls `readRedLane` above the spec-class return in
  `checkRouted`, and the tip expression still prints `true`.
- **AC4** — When `node -e` renders every `hooks.scratch-guard-subagent.*` text of
  `tools/hooks/messages.json` through `tools/hooks/render-message.js`, the route-tail text carries
  `unit is buildable`, and `A dispatched unit is buildable` and `dispatch row` occur in the
  `hooks.scratch-guard-subagent.dispatched` text and in no other. Also, `grep -nF` prints
  `A dispatched unit is buildable` on the D-AC5 no-run-state line of
  the suite file tools/hooks/scratch-guard.test.sh.
  Red when: a tip needle occurs in the route-head, route-tail, buildable or unbuildable text, so the
  no-run-state arm reds on a correct hook.
- **AC5** — When `P` pipes `sed -i 's/a/b/' a.py` as `gov-builder`, with a scratch repository as cwd
  and the tip stub preloaded, it exits 2 and the stderr carries `the shell-write arm threw` and
  `stub: existsSync throws`. With no `agent_type`, the same payload exits 0 with an empty stderr. With
  the BASE stub, the `gov-builder` stderr carries `render-message.js not loaded`. Also,
  `grep -n 'throws on every path'` over the suite file tools/hooks/scratch-guard.test.sh prints
  nothing.
  Red when: the stub throws on a path the kit resolver also probes, so the stand-in text returns.
- **AC6** — When `node -e` calls `readCard` from `tools/hooks/scratch-guard.js` with a scratch common
  dir, session `sgtest-wb3`, and a stub checker printing that dir's legacy file holding a card, the
  returned `shown` ends with `(legacy card)`. With the stub printing a session-binding path under
  `gov/session-bindings/` that holds a card, `shown` carries no label.
  Red when: the label is set only in the fallback branch, as at BASE, where the first call returned
  the bare path when read on 2026-12-23, at `e0f261ed` and again at the tip `d4406ae1`.
- **AC7** — When `grep -nE 'init -q'` runs over the suite file tools/hooks/scratch-guard.test.sh,
  every line it prints carries `-b main`. Also, when `P` pipes a main-loop `Read` payload, its cwd a linked worktree
  of a scratch repository built the way the orientation fixture builds its own, all under
  `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=init.defaultBranch GIT_CONFIG_VALUE_0=master`, it exits 0 with
  an empty stderr when the repository is made by the tip's init line. When it is made by the BASE
  init line, the stderr carries `driver.reads unread`.
  Red when: an init line drops `-b main` on a node whose git defaults to `master`.
- **AC8** — When `grep -cF '$(run_grant_hook'` runs over the suite file
  tools/hooks/scratch-guard.test.sh, it prints 0 where the BASE file prints 2. Also, the slice prints no `unbound variable` line, and prints
  an ok row for SGG AC1 and for each SGR AC8 phrase.
  Red when: the slice's hook is a scratch copy that exits 3 on every `UserPromptSubmit` payload, and
  SGG AC1 or an SGR AC8 row still prints ok. That stale status is what BASE's loop reads.
  cost: the slice runs the hook once per row, a few dozen calls.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `scratch-guard self-test` · `format-guard self-test` · `spawn-guard self-test` · `unattended-build self-test` · `annotations-read self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test`

The self-tests are named because their guards hold the two touched files. Each is OWED at the close,
and the scratch-guard suite only on the owner's typed `slow suites:`. The probes in §6 are their
arms' direct check.

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the held log's twelve FAIL rows and abort at BASE, and each criterion's staged break at the tip · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft from `2026-12-23-prompt-TOOL-dMendedShelf-1-brief`, item 2. Read
  against the code at `e0f261ed` and the held log of run 51049694464.
- rev-2 · 2026-12-23 · §3 §4 §6 AC6 · re-grounded by `2026-12-23-prompt-TOOL-dMendedShelf-2-revision`,
  read at the build tip `d4406ae1` after TOOL-dMendedShelf-1 closed. Every line cite now names the
  tip's blobs, 2a1ad30d and 13e16cb8. Each held arm in §4 was re-read at the tip and still fails for
  its cause, with none turned by unit 1, and the `sgg_rc` abort stands. §3 now puts unit 1's SW94
  rows and `scan_walk_spellings` out of scope, and §4 says where S7 and S8 sit beside them. The
  status goes to SPECCED.

## 10. Reuse audit

No reuse scout record exists for this build. The reuse-first probe was run by hand, and every item
extends a seam that already exists. Nothing new is minted.

- The suite's own helpers: `run`, `run_edit`, `run_role_bash`, `run_shell_write`, `run_sub`,
  `check_ctx` and `run_grant_hook` of `tools/hooks/scratch-guard.test.sh`.
- Its path-scoped throw stub (BR92-AC4's `sgdrthrow.js`), whose shape S5 copies.
- The `init -q -b main` idiom of `tools/hooks/annotations-read.test.sh` and
  `tools/lib/resolve-python.test.sh`.
- 964's own re-pointed needles for the sibling arms, and `#readCard`'s existing `LEGACY_CARD` constant.

The recall query returned the ask itself (TOOL-aCarriedStop-7) and the other held-red filings. It
returned no record that re-points these arms. Where a hit and the source disagreed, the source won:
the brief counts 13 failing arms, but the held log prints 12 FAIL rows and the abort. The gotchas
checklist for the two paths selected `floor-left-below-the-arms-it-guards`, which does not bite since
no arm is added. It did not select the classes of S7 and S8, `fixture-inherits-ambient-machine-state`
and `status-set-in-a-subshell`; both were found by reading `memory/gotchas/`. None of the open asks
the index lists for the two paths is closed by these arms.

Recall terms used: `python tools/memory-recall/query.py "why does the scratch-guard self-test fail on
the held job after the hook texts moved to the message table" --terms "scratch-guard self-test held
red message table renderRefusal re-pointed arm stale fixture default branch subshell"`.
