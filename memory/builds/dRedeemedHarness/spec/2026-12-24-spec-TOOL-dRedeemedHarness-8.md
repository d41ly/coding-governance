# TOOL-dRedeemedHarness-8 — the driver suite's coordination fixtures state their whole writer, so the record door judges the write the arm means

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 7 · advances TOOL-aLevelledCopy-21

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-8-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-8-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-19.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-19.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-20.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-20.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-21.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-21.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-8-widen-5.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-8-widen-5.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

Driver shard 8's claim, lease, mail and request arms write coordination refs as a writer the driver no
longer accepts, or no longer accepts on the runner. The record door wants a session binding and a fleet
tag, git wants an identity in the bare origin, and the slug grammar refuses a two-letter build. This
unit makes the suite's fixtures state all four, so each arm meets the refusal or the write it names.

## 2. Scope (IN)

All of it is in `tools/unattended/unattended.test.sh`.

- **S1** — The prologue pins the node beside the session it already pins: `export USERNAME=daily-agent`
  and `unset GOV_NODE`. Every driver call then resolves fleet tag `a`, whoever runs the suite. An arm
  that means another user or node still sets it on its own call. Observed by AC1 and AC2.
- **S2** — The run-claim block binds, once and before its first claim, each session that writes a
  coordination ref from the suite's main clone. The list is in §4 "The sessions". Observed by AC2.
- **S3** — Each wrapper that hands the driver a session id in a clone of its own binds that session
  first, as `run_lease_arm` and `run_offer_arm` do. The wrappers are in §4 "The wrappers".
  Observed by AC3.
- **S4** — `write_writer_binding` takes a fleet tag as well as a user, `a` beside `daily-agent` and `b`
  beside `agent5`, for the two mail wrappers whose node is a `GOV_NODE` tag. Observed by AC3.
- **S5** — `write_lease_fixture` gives its bare origin a `user.email` and a `user.name`, as the prologue
  gives the suite's main origin. Observed by AC4.
- **S6** — The mail blocks and the two question-witness arms rename their builds to slugs the grammar
  admits: `fx` to `tFx`, `fy` to `tFy`, `fz` to `tFz` and `fxy` to `tFxy`, expectations and comments
  included. One line keeps the old names, and §4 "The slugs" says why. Observed by AC3 and AC5.
- **S7** — The GH11 arm of a Workflow child's dispatch expects what the door decides: exit 0, one
  `claim not written` line naming `cross-session`, and the claim unmoved. Observed by AC6.
- **S8** — The change-feed block sets the stub door `GOVREF_DOOR=(true)` beside its `GOVREF_RUNNER`. It
  grades the feed and not the door. Observed by AC7.

## 3. Non-goals (OUT)

- No change to the driver, the door, the binding store, the slug grammar or `fleet.toml`. Each refusal
  the arms met is right.
- No second writer of a binding. Every one goes through `session_binding.py set`.
- No git identity exported for the whole suite. It would override the `-c user.name` arms and hide the
  next fixture that lacks one.
- The mail functions `write_mail_post` and `derive_message_id` stay as they are.
- The shard's other causes. `TOOL-dRedeemedHarness-7`, built last, owns the arms that lift driver text,
  source the driver twice, call `render_edges` without its keys or compare text that moved.
  `TOOL-dRedeemedHarness-10` owns the gates-green arms. §4 "What stays red" lists what was read.
- The sessionless arm of `tools/unattended/resume-tick.test.sh`. That suite is outside the mandate.

### Edges

- **hands-off** external — the ask `TOOL-aLevelledCopy-21` closes when driver shard 8 is green on the
  daily held job at the default branch's tip. That run comes after the landing, and it needs the
  shard's other causes fixed as well.

## 4. Design

### Evidence

The refused take-over is the door's. On 2026-12-24 a scratch repository built like the suite's, with
`RUN_CLAIMS` on, ran the shipped driver's `--preflight tFresh` four times.

| User | Session bound | Answer |
|---|---|---|
| `runneradmin` | no | check 109, `door — refused · refs/gov/leases/tFresh/build · no-binding` |
| `daily-agent` | no | check 109, `no-binding` |
| `runneradmin` | yes | check 109, `cross-session` |
| `daily-agent` | yes | `preflight OK`, the lease on the origin |

So a binding alone is not enough: the runner's user has no `fleet.toml` row, and the record it writes
carries no tag the binding matches. The same probe with both in place ran the holder's `--resume`, its
session change, `--hold`, the released `--resume`, `--abort`, `--beat` with no session, the stale
take-over, `--replaces` and `--landed`. Each wrote the claim its arm expects.

The other causes, each read off the log of the held run 51577803004 and probed the same day:

| Arms | Cause | Probe |
|---|---|---|
| The planted lease arms, `DPR1` to `DPR97` | `fatal: unable to auto-detect email address`, 127 times in the log (PINNED from it): the seed's `commit-tree` runs in the lease fixture's bare origin, which has no identity | the seed fails there with no global identity, and with one in the bare repository a take-over opens epoch 2 on the planted tip |
| The mailbox arms, `KDS5` to `KDS65` | the slug grammar refuses a two-letter slug: `the build is no build-folder name: fx` | `--mail post tFx` bound posts, and unbound is refused `no-binding` |
| `DPR1` AC11 and AC12 | a planted question from `fy` is not read as an open question | the renewal is refused on the question from `fy` and lands on the one from `tFy` |
| `DPR12` | `no-node`: a decision needs the fleet tag and no session | `--register` lands once the user has a row |
| The request arms, `DPR19` to `DPR48` | `no-binding` | `--request` bound prints `recorded` |
| `GH11` | the child's session does not hold the lease | exit 0, `claim not written … cross-session`, the beat unmoved |
| The feed arms, `TOOL-dPlacedRequest-13` | no `GOVREF_DOOR` is set, so every write is `door — not wired` | read in `tools/unattended/unattended.sh#write_gov_ref`, the one writer, which the suite has sourced with the driver before the feed subshell runs |

### The sessions

One `for` loop calls `write_writer_binding <session> daily-agent` in the main clone, directly after
`arm_claim_fixture` is defined. Its list is `"$CLAUDE_CODE_SESSION_ID"`, the id the prologue exports, `s1`,
`s2`, `s3`, `s-new`, `s-other`, `s-child`, `T`, `t1` to `t4`, `u2` and `u3`. One pass is enough: `reset_tree`
cleans the work tree, and a binding sits under the clone's git directory. `s-child` is bound so that GH11
reads the door's judgement of a bound child, and not `no-binding`.

An arm that later writes under a session outside the list is refused `no-binding`, by name.

### The wrappers

| Wrapper or call | Bound as |
|---|---|
| `run_mail_arm` | its session, the tag of its clone, `a` or `b` |
| `run_notice_arm` | `p1`, the `GOV_NODE` tag it is handed |
| `run_deadline_arm`, `run_ring_arm` | its session, `daily-agent` |
| `run_request_arm` | its session, its user; `nobody` binds nothing, which that arm wants |
| `run_strict_preflight`, `run_draw_arm` | `s1`, `daily-agent` |
| the second clone's `--lease` loop of `DPR16` AC7 | `s9`, `daily-agent` |
| the recorder subshell of `KDS6` AC2 | `r4`, `daily-agent` |

The binding call sits after the `cd` into the clone, since the store is the clone's own. `run_deadline_arm`
now binds `d6` itself, so the binding `TOOL-dRedeemedHarness-2` wrote by hand for that session goes.

### The slugs

`tools/memory-tree/id_grammar.py --print slug-re` admits a first lower-case letter and then either two
more letters or a capitalised word. The rename covers the blocks from `KICK-dKeptSession-28` to
`KICK-dKeptSession-6` and the two arms of `DPR1`. The unit ids that carry a build follow it, so
`KICK-fx-3` becomes `KICK-tFx-3`.

The `nf_f` line of the `TOOL-dMendedMail-10` block keeps `fx` and `build:fz`. Its three expected ids are
pinned hashes of those bytes, and `derive_message_id` reads no slug.

### GH11

`TOOL-dWellOiledMachine-58` F9 decided it: the door compares a run claim with its writer alone, so a
Workflow child's due write is refused `cross-session`, and `--dispatch` goes on. The arm still wants exit
0 and `dispatch declared`. Its due-beat check turns round: the claim ref is where the seed put it. One
`hit` is added for the `claim not written` line, and the block's header comment states the rule.

### What stays red

The log shows these in the same shard, and no fixture writer mends them.

- A subshell that sources the driver again stops at the read-only `DRIVER_T0_US`, so `KDS22`, `KDS28`,
  `KDS31`, `DMM10`, `DPR12` AC1 and AC2 and their like print nothing.
- `write_landed_dependent` calls `render_edges` without its relation keys, so `KDS7` and `KDS35` post no
  notice. With the keys and this unit's binding, a probe's `--landed` posted it.
- `run_offer_arm` is called before it is defined, by `DPR49` and by the arms beside it.
- The lock functions the GH37 arms extract from the driver are not in it.
- Three `--lease` refusals gained an act, a kind or a flag, and the `KDS5` AC9 count moved.

### Inventory

The unit mints no function, file, key or verb.

### Files touched (estimate)

`tools/unattended/unattended.test.sh` · `memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-8-widen-5.md`

Each shell file is held at its recorded count of code lines, and the suite already stood 32 over its row at
the base, so the widen record raises the row from 18792 to 18828 (PINNED 2026-12-25). A comment block a change
touches may hold twelve lines, so the eleven block headers the rename touches are split into blocks of at most
that, their words kept.

### Alternatives rejected

| Alternative | Why not |
|---|---|
| A shell function named `bash` that binds before each driver call | It would catch every call, but it hides a side effect behind the interpreter's own name |
| Binding in every arm | More than a hundred sites; one missed site is one red |
| A door that admits a fixture | `TOOL-dWellOiledMachine-58` F7 rejected it: any process could open it |
| A fixture policy that admits `fx` | No key loosens the word length, and the arm would then grade a grammar nobody ships |

## 5. Production-readiness checklist

- security — nothing in the kit loosens; the door, the grammar and the binding store are untouched.
- perf / scale — about ten more python starts for the loop and one per wrapped call; shard 8 also does
  the writes it was refused, so its wall rises. The daily run shows by how much against its bound.
- error / empty / loading states — a tree with no runtime kit binds nothing, as today, and the door
  then refuses by name.
- observability — an unbound session still prints `no-binding` in the arm's own output.
- risks — an arm this unit unblocks can show a further cause; the daily run is what shows it.
- testing — the probes of §6 at the pass, and driver shard 8 on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — a test fixture; no page under `help/` describes it.

## 6. Acceptance criteria

- **AC1** — When `grep -n` reads the driver suite, `export USERNAME=daily-agent` and `unset GOV_NODE`
  each sit above the line that sources the driver.
  Red when: either is absent, where the runner's user resolves no tag.
- **AC2** — When a scratch repository with `RUN_CLAIMS="on"` runs the loop of S2 lifted out of the
  suite under `USERNAME=runneradmin` with the prologue's pin applied, `--preflight tFresh` prints
  `preflight OK` and the lease on its origin names `00000000-0000-4000-8000-000000000016`, the id the
  prologue exports as `CLAUDE_CODE_SESSION_ID`.
  Red when: the loop or the pin is dropped, where the call is check 109 with `no-binding` or
  `cross-session`.
  fixture: a repository built under the short temporary path, its conf and README shaped as the
  suite's `mkconf` and `readme` write them.
- **AC3** — When the lifted `run_mail_arm` posts from `tFx` to `build:tFy` in a scratch clone, it prints
  `mail — posted`, and `--mail read tFy` then lists that id `open`.
  Red when: the wrapper does not bind, where the post prints `no-binding`, or the build is `fx`, where
  it prints `the build is no build-folder name`.
- **AC4** — When the lifted `write_lease_fixture` and `seed_lease_at` run with `GIT_CONFIG_GLOBAL` naming
  a file that holds only `user.useConfigOnly = true`, the seed prints a commit sha, and a
  `--lease take-over` of that lease, first seen 25 hours ago, writes `epoch: 2` on it.
  Red when: the bare origin has no identity, where the seed prints nothing and the epoch is 1.
- **AC5** — When `grep -nwE 'fx|fy|fz|fxy'` reads the lines of the driver suite from the
  `KICK-dKeptSession-28` header to the end of the `KICK-dKeptSession-6` block, the one hit is the
  `nf_f` line, and the two question-witness arms of `DPR1` name `tFy`.
  Red when: a build keeps a two-letter slug.
- **AC6** — When a scratch run held by `s1`, its beat due, is dispatched under the bound session
  `s-child`, `--dispatch` exits 0, prints `dispatch declared` and one `claim not written` line ending
  `cross-session`, and the claim's `beat-utc` is unchanged; the GH11 arm of the suite expects those.
  Red when: the arm still wants the beat renewed.
- **AC7** — When the feed block's opening lines, lifted into a scratch clone, write one ref through
  `write_gov_ref`, the call returns 0 and the feed holds one line.
  Red when: `GOVREF_DOOR=(true)` is absent, where the call returns 2 with `door — not wired`.

## 7. Gates

Driver shard 8 is owed its run. It runs on the daily held job, or at the close where the owner's typed
opt-in covers it. No pass runs it. The arms below are red at the base, so the base is each one's failing
case.

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `memory hygiene`

New arm: tools/unattended/unattended.test.sh · covers AC6 · the GH11 due-beat arm, moved to the door's answer, with one added line for the refusal · shard 8's assertion floor, by one

## 8. Open questions

- **F1 — Do the identity, the slugs and the feed's stub door belong in this unit, which the roster
  names for the session binding alone?** (a) One unit, whose mechanism is a fixture that states its
  whole writer. (b) The binding here, and three more units for the rest. The brief asks this unit to say
  what else these arms meet. Each part is a line or a rename in the same fixtures of one file, and a
  mail arm needs two of them before it can go green, so (b) builds units no probe can show working.
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §4 Evidence, The sessions, The wrappers, Files touched (estimate) · §6 AC2 · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-19`,
  `2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-20` and
  `2026-12-25-build-TOOL-dRedeemedHarness-8-deviation-21`: the suite's shell-role row is widened, eleven block
  headers are split and one hand-written binding leaves, the one writer of a coordination ref is the driver's,
  and the suite's own session is the id its prologue exports. No status, criterion label or criterion number
  moves.

## 10. Reuse audit

Probe result: no existing seam fits every arm at once, and one fits each. The binding seam is
`write_writer_binding` in the driver suite, which `TOOL-dWellOiledMachine-58` F7 added for the lease and
offer fixtures and whose own comment says the other arms bind nothing. This unit calls it from the rest
and adds no second binder. `TOOL-dMendedMail-3` mended the same cause in the
loop kit with `write_fixture_binding`, a python factory over the same store. It is not reused here: a
shell suite would start one more process per session to reach it. The identity lines copy the prologue's
own, the slug fix follows the `fxFix` choice of the door's fixture, and the stub door is the one
`tools/lib/resolve-python.test.sh` sets.

Recall terms used: record door writer binding session fixture claim lease mail no-binding fleet tag slug
grammar
