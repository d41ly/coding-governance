# The orientation card

**What it is.** Every session start writes an orientation card: one per session, stored in the session's
binding `<git common dir>/gov/session-bindings/<session id>.md` after its `<!-- card -->` line, written by the
kickoff engine `manifest-check.sh --card`, and read back by `session_binding.py read <session id> --card`. A
card a session wrote before this release, at `<git common dir>/orientation/<session id>.md`, is still read
where the binding holds none, until the upgrade row `kickoff-manifest/card-into-binding` closes.

**The legacy home, where the runtime kit is not installed.** The binding is the runtime kit's, and that kit
is optional: an install that selects the kickoff engine without it has no binding to store into. There the
card is written and read at its legacy home `<git common dir>/orientation/<session id>.md`, as before the
binding store, the first write in a run prints `card — legacy home · runtime kit not installed`, and
`manifest-check.sh --card --path` prints that file. So that file is retired as a write home only where the
runtime kit is installed, and closing the upgrade row above keeps it wherever the kit is not.
Its cells say where the session stands, the tree, the worktrees, the drift, the overlaps, the claims,
the health log and the retrofit's progress, then `recent —`, the last commits, and the kickoff's `READY` line once one is
appended. A resumed or compacted session reads it back through the replay. Every cell is derived but one,
and nothing on the card is typed by hand.

That one is the `project-map —` cell, directly below `live —`, which a kickoff's append adds. The
orientation scout composes it: the header line the memory-tree kit's `gov_map.py` prints, then the build's
neighbourhood as indented rows. The append refuses a kickoff whose cell is missing, repeated or opens on
anything but that header, and checks no row. Where no `gov_map.py` resolves the append writes
`project-map — not-installed: …` itself and refuses a cell the scout composed. Where one resolves, a cell
with that header is taken as composed and nothing is run. Only a body with no cell makes the append run the
renderer, bounded: one that fails or does not answer in time never blocks the kickoff, the append writes
`project-map — unavailable: gov_map.py exited <code>`; one that answers refuses the body, since the scout
could have composed the cell. The cell stays with its kickoff: a replay carries it, and the next kickoff replaces it.

`manifest-check.sh --card --check` grades the paths and ids the stored card names against the tree, one
`UNVERIFIED —` line per miss and exit 1. It does not grade the lines of five cells, whose inputs sit outside
the tree: `cli —`, `worktrees —`, `drift —`, `memory —` and `health —`. So
`health — none recorded: no runlog/health.log in the git common dir`, what the cell reads on a machine with
no health log, is no miss. A check that finds a miss prints how many lines went ungraded, as
`not graded — <n> line(s) …`; a clean check prints nothing. Only the card's own cells are left out. A line you
type is graded whatever word it opens with, above your text's first `## ` heading and below it, by
`--card --append` and by every check after it. A card whose only paths sit in those five cells is refused
with a `DEAD PROBE` line, which says how many lines went ungraded and names the cells.

The `node —` cell names your machine's row of the node registry: the row whose tag `GOV_NODE` names
when you set it, as the gate runner and the unattended driver read it, else the row whose user is
yours; a `GOV_NODE` that names no row reads `node — UNKNOWN:` with the reason.

The `tree —` cell names the tree the session-start payload's `cwd` resolves to: its toplevel,
`worktree` or `primary`, and the branch, HEAD and dirt read there. So a desktop session started in a
worktree gets a card naming that worktree, though its hooks run from the primary tree, and the
scratch guard admits its commits there without a hand edit. With no payload, as for `--session`, or
a `cwd` git places in no repository, the cell names the tree the verb runs in. The `now —` line and
the `drift —` cell still read the tree the hook runs in.

A session that resumes in, or moves to, another tree of the same repository re-points its card there
with one command run in that tree: `manifest-check.sh --card --rebind --session <sid>`. It rewrites
the `tree —` cell for that tree and the `READY` line's branch and `base` to that tree's branch and
HEAD, so the scratch guard admits the session's commits there, and keeps every other part of the
card; the `## pockets` section is re-derived, as at every write. It prints
`rebound — <card file> · tree <old> → <new>`. It refuses, leaving the card as it was, a card that
does not exist, one that holds other than one `READY` line, one whose `READY` line carries no
`<branch> · base <sha>` pair, a tree with no commit, and, with exit 1, a card still reading
`READY — none yet`, which has no kickoff to re-point: run `/session-kickoff` there instead.

## The retrofit cell

The `retrofit —` cell, directly below `health —`, shows how much legacy each ledger population still
carries and whether it is draining. A population is one `[[ledger]]` registration: the rows a check
still tolerates, kept in the population's home file. The memory-tree kit's `retrofit_progress.py`
reads every registration and its home's history, and the cell totals what it prints:

```text
health — 3 in the last 24h of 41 logged · …
retrofit — 2 populations · 262→248 · drained 6 this period · 1 regrammared · reads not installed
  sh-substitution-loops 210→201 · drained 6
  positional-refs regrammared · 140 now · drained 3
  instructions-legacy 52→47 · drained 0
recent —
```

The figures are illustrative. The head line counts the armed populations: their rows when each
was seeded, then their rows now, and their drain this period. One row per armed or regrammared
population follows, the largest count now first, at most `CARD_RETROFIT_ROWS`, 5 (PINNED: that
constant's value), then a `… <n> more` line counting the rest. Each population's state is one of:

- `armed`: its home holds rows, and the row reads `<seeded>→<now> · drained <d>`. A home written
  and not yet committed reads its count now as its seeded count, with nothing drained.
- `regrammared`: its home was first committed in an older grammar or under another field set, so its
  seeded count is never shown. Its row reads `regrammared · <now> now · drained <d>`, and the head
  line counts it apart, never in the sums. Its drain reads `-` until the period start is newer than
  the commit that rewrote it in the ledger grammar.
- `unarmed` or `absent`: its home declares it unarmed, or does not exist yet. When every population
  is one of these, the cell reads `retrofit — not seeded: <k> populations registered, none armed`.

**The period** is the last 30 days (PINNED: `RETROFIT_PERIOD_DAYS` in `retrofit_progress.py`), the window the
seed measures an adopter's drain load over. The drain counts, over each row the home held at the
period start, how far that row's count has fallen since, a row gone counting whole; where the home
did not exist at the period start, its seed stands in. `reads not installed` holds the place of the
read share, which no installed reading measures yet.

When the progress read cannot answer, the cell is one `retrofit — skipped:` line and the card still
writes: `no ledger population is registered`, `no memory-tree retrofit_progress.py resolves in this
tree`, `the progress read did not answer within 10s` (`CARD_RETROFIT_BOUND`, PINNED: that
constant's default), or the read's own refusal, such as a malformed row naming its home.

What the cell does not show: a population's home renamed without its rows being carried reads its
seeded count from the new path's first commit; a row whose key was renamed inside the period counts
as drained; and a widened row raises the count now, never reading as a drain.

## The `## pockets` section

The card carries the repository's orientation facts under `## pockets`, immediately above
`recent —`. Each fact is a level-2 instruction unit of the overlay, `.governance/instructions.toml`,
scoped to the card's reader `reader.card`, and the section prints one whole line per unit in the
overlay's order:

```text
## pockets
- A build of more than one pass runs on `memory/guides/BUILD-METHOD.md`; it is in `watch:`, so editing it re-audits this manifest.
- … (+35) — instruction_units.py pockets --all
recent —
```

The playbook kit's `instruction_units.py pockets` verb prints the section. It reads the overlay at
`HEAD`, so a fact shows on the card once the commit that wrote it is `HEAD`. The facts come from
your kickoff manifest's `## §B` bullets, which the upgrade step `kickoff-manifest/facts-to-overlay-2`
moves ([upgrade steps](upgrade-steps.md)); a card written before the step ran reads
`- none declared`.

## Its room

The section has no cap of its own. The card has one cap, `CARD_CAP_BYTES` in `manifest-check.sh`,
8192 bytes by default (PINNED: that constant's default), and the section takes the room the card's
other parts leave under it, measured afresh each time a card is written, appended to or re-keyed by
a replay. The verb prints the facts that fit, whole lines from the first, then one closing line
counting the facts left out and naming the command that prints them all:

```text
- … (+<k>) — instruction_units.py pockets --all
```

A line is never cut. A long kickoff body shrinks the section, never the body, and a card is never
refused for its pockets: where the other parts leave too little room for the heading and that
closing line, the card carries no section. Run `instruction_units.py pockets --all` from the
playbook kit's directory, or with `--root <tree>`, to read every fact.

When the verb cannot run, the section is one `pockets — skipped: <why>` line in its place, for no
playbook kit, no Python, a read that refused or one that did not answer within
`CARD_POCKETS_BOUND` seconds, and the card still writes.

## Change a fact

A fact is a unit, so it changes through the instruction write command, as a proposal the owner
applies: `instructions_edit.py propose add --manifest overlay` with the row's flags for a new fact,
and `propose edit` for a stale one. Your manifest's §B names the command's path in your install.
The other sub-sections of §B, the pointer map, the gate commands and the traps, stay guide text and
are edited in the manifest as before.

## Your build's card

A session's card lives under its session id, so a new session, another machine or a resumed one
cannot find it. The kickoff engine also keeps one card per build, keyed by the build's slug. When a
kickoff appends a `READY` line and a `## route` naming a build, the engine publishes that build's
card. Its first line names the build and the step it is at:

```text
card — dExample · step unrecorded · published 2026-11-19T10:00:00+0000 · by <session id>
```

Below that line come the card's cells, rendered afresh, then your session card's `## task`,
`## route` and `READY` line. The card has the same cap as the session card, `CARD_CAP_BYTES`.

A route's brief must be in the index, staged or committed, before the append takes the route.
A brief you wrote and have not added is refused with `route R5 REFUSED`. The refusal names the
remedy `git add -- '<path>'`, quoted, only for a brief under the build's `prompts/` or its `README.md`
that is a plain relative path and a regular file in the tree, since only that brief is admitted once
added; any other untracked brief gets the refusal alone.

The card is written to each store the `card.store` policy key selects. All three are selected by
default:

| Store | Where | What it is |
|---|---|---|
| `remote-ref` | the ref `refs/gov/builds/<slug>/card` on the clone's one remote | the truth: one commit per write, each on the one before |
| `local-clone` | `<git common dir>/orientation/<slug>.md` | a cache, its first line `# card-ref <commit>`, trusted only while that commit is the ref's |
| `build-folder` | a `card` record in the build's `build/` folder | a snapshot, committed alone, as `card.snapshot` says |

The `remote-ref` store is written by the unattended driver, `--card-ref write`, and only while your
`.unattended.conf` sets `RUN_CLAIMS="on"`. With the switch off, or no `.unattended.conf`, the append
prints `card — remote-ref not written:` and the reason, writes nothing to the remote, and still writes
the other two stores; the cache's first line then reads `# card-ref local`. A read of the card ref
that does not answer within the card's fetch bound wrote nothing and is named the same way, and the
append goes on. The write has its own, longer publish bound, `CARD_PUBLISH_BOUND`, so it is not
stopped while the remote is still answering; a write stopped at that bound prints `card —
remote-ref unknown:` instead, because it may have landed first, and a landed one is picked up at
the next read of the remote. The append goes on either way.

`card.snapshot` is `terminal-only` by default, so the build folder gets one record when the build
ends. With `every-transition` it gets a record at every stage move and at the `READY` publish too.
Snapshots need a clean index: if anything is staged, the snapshot is skipped and named.

Run `manifest-check.sh --card --publish --build <slug> --session <sid>` to publish again by hand.
Run `--card --path --build <slug>` to print the cache's path.

## The card follows the build

Each stage move the loop kit records runs `manifest-check.sh --card --follow --build <slug> --to
<state>`, adding `--terminal` when the state ends the build. The `card.follows` key decides what is
published:

- `re-render-at-transition` (the default): fresh cells, `step <state>`, and the stored card's
  task, route and `READY` line kept.
- `card-per-step`: fresh cells, `step <state>` and `READY — none yet` alone, so the next step
  orients afresh.
- `fixed-at-start`: nothing is published until a terminal move.

Every value publishes at a terminal move. If the build folder already holds a record for that
terminal state, a second terminal move keeps it and prints `card — snapshot kept: <state> already
recorded`. Once a build's card is at a terminal step, appending a route to that build is refused
with `route R7 REFUSED`.

## The card's pointers

The build's card, and a session card once its first item boundary is crossed, carry a `## pointers`
section directly above the `READY` line, saying where the build is now rather than where it started:

```text
## pointers
records — journal memory/builds/dExample/build/2026-10-27-build-KICK-dExample-1-agent-ledger.md · spec-audit memory/builds/dExample/reviews/2026-10-27-review-KICK-dExample-1-spec-audit.md
forks — memory/builds/dExample/spec/2026-10-27-spec-KICK-dExample-3.md §8
item — item.build.base@KICK-dExample-2#3f9c2a71 · at 8c1e0b42
budget — open 3/10
mail — 6299617af701
```

- `records —` names the build's newest record of each base kind, one per kind, read by the memory-tree
  kit's `gen_build_index.py --latest-records <slug>`: a spec audit, a diff review, a journal and a
  research record. A typed record, such as a deviation, a red-fix or a transition, is never named,
  so however many your build keeps, the line stays short.
- `forks —` names the spec of each unit whose open questions are still unresolved, with its `§8`, or
  `none`.
- `item —` names the item in flight, the loop kit's instance key, or `none` while the build waits on
  something other than an item, and the commit it was read at. While the remote is stale or the
  build's inputs do not read, the item already named is kept.
- `budget —` shows the build's remaining rework budget, the line the loop kit's `budget.py state`
  prints, one of three: `budget — open <n>/<total>`, `budget — spent` or `budget — unfrozen <n>/<total>`.
  `open` is a frozen budget with `<n>` of its `<total>` draws made, `spent` one with none left, and
  `unfrozen` one not yet frozen at the end of design. Only you, the owner, raise the budget;
  nothing on the card does. With no loop kit in the repository it reads `budget — skipped:
  no loop kit`, which hides the budget rather than showing it as zero.
- `mail —` names each open message addressed to the build or one of its units, by id, the unattended
  driver's `--mail read <slug> --open --ids`, or `none`. An open message holds the build's moves until
  it is answered, acknowledged or past its deadline ([the loop's moves](loop.md)). With `RUN_CLAIMS`
  off it reads `mail — skipped: RUN_CLAIMS is off`, never `none`.

A line whose source does not answer reads `<word> — skipped: <why>`. `manifest-check.sh --card
--check` refuses a stored section missing one of its lines and names `--card --pointers`, which
renders the section afresh; a card written before a line was added reads that way until then.

**When the section is rewritten.** Every publish and every follow writes a fresh section into the
build's card. Between those, the item boundary does: after a commit, the session's next shell call
notices that HEAD has moved past the `at` of its card's `item —` line and starts `manifest-check.sh
--card --boundary --build <slug> --session <sid>` in the background, so the call is not held up. The
verb moves `at` to HEAD and reads the build's current item. When the item has changed it prints
`boundary — <old> → <new>` and rewrites your session card's section. A crossing then prints the
build's unread mail as a `notice —` line, as `mailbox.notice` says. The verb then lists each open
message addressed to the build as an `interrupt — mailbox` line, as `mailbox.reads` says; see "Where a
build is, and what runs next" in [the loop page](loop.md). The `card.pointers` policy key
decides whether the build's card is published too: <!-- usage: policy:card.pointers 6940ded3 -->

- `every-item` (the default): the build's card is published at every item boundary.
- `at-transitions`: only your session card is rewritten; the build's card gets a fresh section at the
  next stage move.

The read of the build's current item has its own bound, `CARD_BOUNDARY_BOUND`, 60 seconds by
default, since the read runs the unattended driver's `--plan` and took up to 24.6 s on one node. A
read past it prints `boundary — skipped: the position read did not answer within 60s
(CARD_BOUNDARY_BOUND); it runs the unattended driver's --plan`, and the section's `forks —` and
`item —` lines read `skipped:` with the same reason.

The verb's lines are reported to the session at the shell call after it finishes. Run
`manifest-check.sh --card --pointers --build <slug> --session <sid>` to write the section by hand.
A card the section would push past `CARD_CAP_BYTES` is not written and prints `card — pointers not
written: <n> bytes over the cap`.

**With no item in flight.** While your session's card file reads `item — none`, the hooks hold each
tool call to the `actions.free` policy key: <!-- usage: policy:actions.free c5786fdc -->

- `read-only-probes` (the default): a read is admitted, and so are the two acts below. Any other
  write or commit, and every push and agent spawn, is refused.
- `item-reads-only`: every call is refused except the two commands that move the session to its next
  item, the loop kit's position engine (`position.py <slug> --boundary <pointer>`) and the kickoff
  checker (`manifest-check.sh --card --boundary`).
- `recorded-anything`: every call is admitted, and each one the default would refuse is written as one
  line to `gov-free-actions.log` in the repository's git directory.

Under `read-only-probes` two acts need no item, so a run that has handed off, or whose position names
no item, can still do them:

- **A red fix.** While the [red-fix lane](red-fix-lane.md) is open, a file outside the builds' records
  may be written and committed.
- **The records of the build your card routes.** Any file below `<memory root>/builds/<build>/` may be
  written and committed, with the generated indexes the memory-tree kit re-renders beside it.

Every path the call names must be covered, so another build's records are refused under either. Only
a real device is left out: `/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/tty`, `/dev/fd/<n>`, and
`NUL` or `CON`. Any other target, such as `/dev/zero` or `/dev/../<path>`, is judged where the shell
writes it, so a record written beside it does not carry the call. A call whose only target is a
device names no path and is refused. A commit is judged by what is staged. Stage first, then run `git commit -m <text>` in a call of its own:
`git commit -a`, `--amend`, a path after the message and a `git add` on the same line are refused with
that remedy. An admitted call prints one line naming what admitted it:

```text
scratch-guard: actions.free admits this Bash commit at item — none — the records of dExample
```

Once the line names an item, every call is admitted under all three values. A refusal names the
value, the call and the build, and gives the remedy: run the act inside the item that owns it, or
file it as an intake. Under the default, a refused write or commit also names the two admitted acts and
the path, or the part of the command, that kept this one from being either. A refused commit also lists every card precondition it does not meet (a real
READY line, the card's tree, a route naming a buildable unit, an item held), each with the command
that meets it. Under the default, a commit the two acts above cover needs no item, so one refused only for its READY line
or its tree lists no `item` row. A card file with no `## pointers` section holds no call to the key.

## Finding the card on another session or machine

`manifest-check.sh --card --lookup --build <slug> --session <sid>` reads the build's card from the
first selected store that answers: the ref (the unattended driver's `--card-ref lookup`, one bounded
fetch into this node's cache ref that writes no `FETCH_HEAD`), then the cache, then the newest
snapshot. It re-keys that session's own card, with the session's header and freshly rendered cells,
and prints one line:

```text
card — dExample · re-derived · ref 3f9c2a71 · cache rewritten · re-keyed into <sid>.md
```

`fresh` means the cache matched the ref. `re-derived` means the cache was rewritten from the ref.
`evidence` means the remote did not answer, so an older store was read. With nothing published, it
prints `card — none published for <slug>`.

Whose task, route and `READY` line the session's card then holds depends on what it held before:

- A session with no card, or one whose card still reads `READY — none yet`, adopts the build's: its
  task, its route, its `## pointers` section and its `READY` line.
- A session whose card already holds a kickoff's `READY` line keeps its own task, route and `READY`
  line, and takes only the build card's `## pointers` section. The line then ends
  `· published tail not adopted: this session's card holds a real READY line`.

So a route you appended after the build's card was published is still there after a lookup, and
after the lookup a replay runs.

## What a rewrite of your card keeps

Your kickoff's `## task`, `## route`, any other section it appended and its `READY` line are the
part of the card nothing can derive. Only `manifest-check.sh --card --append` changes them, and
`--card --rebind` is the one writer besides it that changes the `READY` line, its branch and `base`
alone. Every
other writer re-renders what is derived and keeps that part byte for byte: the replay and its
re-key, the lookup, the item boundary, `--card --pointers --session`, and `--card --write`. A
follow and a publish write the build's card and never yours.

`--card --write` over a card that holds one `READY` line writes fresh cells under a new header and
keeps the rest. It resets a card to `READY — none yet` only when the card holds no `READY` line or
more than one, which is the repair an append names when it refuses such a card.

Two writers of one card never interleave. Each takes the card's lock, a directory
`<session id>.lock` beside the card, reads the card, writes the new one to a temporary file and
renames it into place, then re-renders the tree's card file before it lets go. A reader never sees
half a card. A writer waits up to `CARD_LOCK_WAIT` seconds, 25 (PINNED: that constant's default),
for the lock. If it is still held, an append exits 2 with `nothing was appended` and the card
unchanged, and any other writer prints one line naming `the card lock stayed held` and leaves the
card as it was; run the command again. A lock left by a process that has ended is broken at once,
and one held past `CARD_LOCK_HOLD` seconds, 20 (PINNED: that constant's default), is broken by the
next writer; each break appends a `card-lock-broken` line to the health log, which the card's
`health —` cell counts.

If you update from an engine older than this, two things change: a lookup over a card that holds a
kickoff's `READY` line no longer replaces its task and route with the build's, and `--card --write`
no longer resets such a card.

## What loads with the card

At startup, after `/clear`, at a resume and after a compaction, the card is followed by the set the policy
key `memory.default-load` names, for the owner's own session only; a launched act session gets the card
alone. `card` loads nothing more. `card-and-map`, the default, adds the level-0 memory map, which the
memory-tree kit's `gov_map.py` prints; `card-and-live` adds `memory/LIVE.md`. The extra prints under one
line, after the card and before the replay's `now —` line:

```text
load — card-and-map · 18211 bytes
```

The extra is armed only once the harness's output cap for a SessionStart hook is measured: the
`session-start-output-cap` row of `tools/runtime/harnesses/claude-code.toml`, which `conformance.py run
--live --write` writes. Until then, and whenever the extra cannot load, the card loads alone and one line
says why:

- `load — card only: the hook output cap is unmeasured for claude-code`
- `load — card only: no map renderer`, while no `gov_map.py` is in the tree
- `load — card only: the map renderer did not answer`, a renderer that fails or runs past 5 seconds
- `load — card only: memory.default-load refused`, a policy read that refused

Everything the run prints is summed before it prints. Over the measured cap the extra is withheld,
never cut: `load — over cap · 40112 bytes · cap 32768 · withheld map`. When the card and its closing
lines alone are over, only that line, the `now —` line and the `next —` line print. The text the
`check-wiring` and `procmon-session` hooks add after the card is not in that sum.

Every one of these runs ends with one `next —` line, the runtime kit's `next.py --tail` for your session's
build: `next — item.build.unit · unit TOOL-x-1 · actor builder · key …`, or `next — none · unbound · no
build named` where the session names no build, or `next — none · unanswered · next verb did not answer
in 10s` when the verb takes more than 10 seconds. Nothing prints after it.

## When a session resumes

When a replayed card's route names a build, the replay runs the lookup first, then checks the route
again and prints the resume lines after the card:

```text
route — re-checked · ok
resume — fresh recommended: idle 1840s past 300s · in C:/work/repo/.claude/worktrees/dExample (resume.context: fresh-when-idle)
partial — 2 uncommitted path(s) · resume.partial: continue-item · kept, the item continues, its witness still owed
position — act · next item.build.unit-pass
lead — the compaction summary is a lead, never a source: check it against the position above and the card's pointers
context — 72% of window · past 60% · fresh at next item boundary (context.on-full: fresh-at-boundary)
```

`resume.context` decides the recommendation. `fresh-when-idle`, the default, recommends a fresh
session once the transcript has been idle more than 300 seconds (PINNED: `RESUME_IDLE_S`, the
prompt cache's lifetime), or when the transcript cannot be found. `always-fresh` always recommends a
fresh session. `always-resume` recommends resuming only while the card-import fixture's recorded
verdict is a pass, and otherwise reads as `fresh-when-idle` and says why. `resume.partial` names
what to do with uncommitted work: `continue-item`, `restart-item` (commit the work to
`partial/<slug>/<sid8>`, then restore the tree) or `ask-owner`. The kickoff skill's resume paragraph
states each act. The replay itself changes nothing in your tree.

The `position —` line is where the build stands, as the loop kit's position engine re-derives it from
witnesses (`position.py <slug> --json`): its answer, and for `act` the next item, else `next none`.
It is always the engine's answer, never the card's stored `item —` pointer; where the two differ, trust
the position line. A card that routes no build, a tree with no loop kit, or an engine that does not
answer within its bound prints `position — skipped:` and why, and the card still prints. After a
compaction, and only then, a `lead —` notice follows the `position —` line: the harness's summary of
the conversation is a paraphrase nothing checks, so read it as a lead and check what it claims against
the position line and the card's `## pointers` before you act on it. A resume restores the transcript
itself and prints no notice.

The `context —` line shows how full the session's context window is, as a whole percent: the tokens
its last request read, as its transcript records them, over the window derived per model from this
node's observed usage: `CLAUDE_CODE_MAX_CONTEXT_TOKENS` where the harness sets it, else the largest
context this node's recent transcripts show on that model, rounded up to the 200k or the 1M window.
No transcript names the window a session runs, so on a node that runs one model at both windows a
200k session reads its fill against the 1M window unless the owner starts it with
`CLAUDE_CODE_MAX_CONTEXT_TOKENS=200000` set. The harness honours that variable only where its own gate
passes, never for a first-party `claude-` model, so for such a model the card still takes the figure
as your declaration of the window and names its source `env, advisory`.
A subagent's requests never count. The `context.on-full` policy key decides what a filling window leads to, and
`context.threshold` where it starts: <!-- usage: policy:context.on-full 50e931f0 --> <!-- usage: policy:context.threshold ba7d79dc -->

- `fresh-at-boundary` (the default): once the share reaches `context.threshold` (`60%` by default),
  end the session at its next item boundary and start a fresh one, which reorients from the card.
  The replay prints `context — 72% of window · past 60% · fresh at next item boundary
  (context.on-full: fresh-at-boundary)`, or `context — 41% of window · under 60%` below it. At the
  item boundary itself, the background boundary verb adds `context — 72% of window · past 60% · fresh
  now, at this item boundary (context.on-full: fresh-at-boundary)` to the lines reported at your next
  shell call: that is the point to stop. Below the threshold the boundary prints nothing.
- `compact-with-card`: nothing is measured at a boundary; the harness compacts the session when its
  window fills and the replay puts the card back. The replay prints `context — 41% of window
  (context.on-full: compact-with-card)`.

When the transcript cannot be read, or the measure does not answer within its bound, the replay
prints `context — skipped:` and why, and the card still prints; a boundary prints nothing.

The card-import fixture's verdict lives in one file per clone, `card-fixture.verdict` in the
`orientation` folder of the git common directory, so every worktree reads the same one. Record it on
a machine by running `manifest-check.sh --card --fixture-run <empty-dir>`: it runs
`card-compaction.fixture.sh` in that directory, which starts two headless sessions and takes
minutes, then writes and prints one line such as `card-fixture — pass · fixture 3f9c2a71 · cli
2.1.308 · 2026-10-27T09:14:02+0000`. The version is that of the `claude` first on PATH, the
binary the fixture launches. A pass counts only while the fixture file is still the one it names and
the tested version is both PATH's `claude` now and the version of the session reading it, so editing
the fixture, upgrading the CLI on PATH, or starting a session whose harness runs another version
makes it stale, and the override returns until you run the fixture again. Versions compare field by
field as numbers, a missing field read as 0, so a recorded `cli 2.1` and a `2.1.0` are one version,
and `2.1.10` is newer than `2.1.9`. The reason names the two
versions that differ: `recorded under cli <old>, PATH now <new>` or `fixture ran cli <x>, this
session runs <y>`. A version that cannot be read on any side, the recorded one, PATH's or the
session's, is red too, as `cli version unknown` with the side named. A machine whose IDE harness and
PATH binary run different versions never passes until the two run one version and the fixture is
run again. With no file, the reason printed is `no recorded run`. Every fresh recommendation names the tree to start in after `· in`: the worktree the
build's card was published from, when `git worktree list` still lists it, else `a new worktree of
<slug>`.
