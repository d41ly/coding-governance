# TOOL-dRedeemedHarness-11 — the settle arms' claims are written by a writer the record door admits

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 10 · ratified 2026-12-24 · closes TOOL-dWitnessedBar-1000

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |
| [2026-12-25-build-TOOL-dRedeemedHarness-11-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-11-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-26.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-26.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-27.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-27.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-11-widen-8.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-11-widen-8.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 |

<!-- /gen:spec-records -->

## 1. Goal

Driver shard 6's settle arms that turn the run claim on stop at check 103. The settle is right to stop:
the run it is asked to settle never started, because the record door refused its first claim. This unit
gives those arms a bound writer, a settling owner the door admits, and claims seeded where the driver
reads them.

## 2. Scope (IN)

All of it is in the `TOOL-dUnstuckLanding-14` block of `tools/unattended/unattended.test.sh`, except S6.

- **S1** — `run_su` sets `USERNAME=daily-agent`, and `init_su_fixture` binds the session the suite exports as
  `CLAUDE_CODE_SESSION_ID`, and `owner-session`, through `write_writer_binding` when it turns the claim on.
  Observed by AC1.
- **S2** — Every settle of a claim-on arm runs with `CLAUDE_CODE_SESSION_ID` empty, as an owner's
  terminal does. The one exception is S5's first settle. Observed by AC1, AC2 and AC3.
- **S3** — `seed_su_claim` writes the slug's build lease where one exists, with the lease's own keys, and
  the legacy claim ref otherwise. Observed by AC3.
- **S4** — The dead run of the `GH31` AC2 arm records `host:` as `read_host_name` answers it. Observed by
  AC2.
- **S5** — The first write that does not complete, in the `GH36` AC5 arm, is a settle under
  `owner-session`, which the door refuses. The `push-main-active` marker goes. One `hit` is added for the
  `cross-session` line. Observed by AC4.
- **S6** — The comment above the claim write in `tools/unattended/unattended.sh#run_settle` says who may
  release the claim. It says today that the claim reads `mine` whoever settles. Observed by AC5.

## 3. Non-goals (OUT)

- No change to the content predicate, to check 103, to the door or to `--settle`'s behaviour.
- No admission of a settle by another session. `TOOL-dWellOiledMachine-58` F9 decided that the door
  compares a run claim with its writer alone.
- The text of the retry line, which names a re-run. A re-run by the same foreign session is refused again;
  a re-run from a shell with no session id is not. Rewording it is an ask of its own.
- The rest of the suite's claim fixtures, which are `TOOL-dRedeemedHarness-8`'s.
- No kit version move, which the landing's mint makes.

### Edges

- **hands-off** external — the ask closes when driver shard 6 is green on the daily held job at the
  default branch's tip. That run comes after the landing.

## 4. Design

### What was read

The brief's lead is that check 103 cannot decide whether the fixture's work landed. The check is where the
arm stops and not the cause. The daily held run 51577803004 reds only the arms that set `SU_CLAIMS=on`;
the same settle with the claim off passes beside them.

A probe on 2026-12-24 built the block's fixture in scratch, turned the claim on and ran the shipped
driver's `--preflight tRun`:

```
UNATTENDED check 109 FAILED — the claim write did not complete, … door — refused · refs/gov/leases/tRun/build · no-binding
unattended: --preflight refused; the run-state file is unchanged
```

So the record has no phase and no `base:` fact. `--hold` and `--handoff` refuse it in turn, and `--settle`
takes its last branch, where `tools/unattended/lib-unattended.sh#check_work_landed` answers that the record
carries no base. With the session bound and the user on the fleet, the preflight and the hand-off pass and
the claim reads `held`.

Four more causes stood behind that one. Each was probed the same day.

| Arm | What it met next | Fix |
|---|---|---|
| `GH31` AC1, `GH36` AC5 | a settle under `owner-session` is refused `cross-session` | S2 |
| `GH31` AC2 | the dead run's record names no host, so the door reads no run of this host | S4 |
| `GH31` AC4, `GH36` AC6 | the seeded legacy claim is not read once the slug holds a build lease, so the settle releases its own | S3 |
| `GH36` AC5 | the marker stops no claim write since `TOOL-dPlacedRequest-11` | S5 |

With all five in place every settle of the block printed what its arm wants.

### Who releases a claim

`tools/memory-tree/gov_record.py#check_writer_binding` admits three writers of a run's claim.

| Settler | The door's answer |
|---|---|
| the run's own session | admitted |
| no session id, on the host the record names | admitted as the node writer, when the claim's keepalive is the record's |
| another session, bound or not | refused; the settle still exits 0, writes `LANDED` and says the claim write did not complete |

The hand-off's recipe ends in a command its owner types in a terminal, which is the second row. The arms
used `owner-session` to prove that the claim keeps the run's identity and never the settler's. A settler
with no session proves the same, and the third row gets its arm in S5.

### The changes

`run_su` gains `USERNAME=daily-agent` beside `GOV_DEFAULT_BRANCH=main`. The block is self-contained, so it
states its own user, as `run_ln` does.

In `init_su_fixture`, inside the branch that turns the claim on:

```bash
( cd "$su_dir" && write_writer_binding "$CLAUDE_CODE_SESSION_ID" daily-agent && write_writer_binding owner-session daily-agent )
```

No driver call of the suite runs under a session named `fixture-session`, so binding that name would leave the
preflight refused `no-binding`. The binding sits under the clone's git directory, so no reset or clean removes
it.

`seed_su_claim` keeps its five arguments. When `refs/gov/leases/<slug>/build` exists in the block's origin,
it writes there and adds the keys `epoch`, `kind`, `fleet-tag`, `renews`, `witness`, `offer`,
`offer-deadline` and `last-fetch`, with tag `b`, since the seeded holder is another node. It plants the
sighting at the ref it wrote.

The `GH36` AC5 arm becomes three settles over one hand-off: `owner-session`, refused and named; no session,
which retries and releases; no session again, which leaves the ref unmoved.

### Inventory

The unit mints no function, file, key or verb.

### Files touched (estimate)

`tools/unattended/unattended.test.sh` · `tools/unattended/unattended.sh` · `memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-11-widen-8.md`

Each shell file is held at its recorded count of code lines, and S1, S3 and S5 add two net to the suite, so the
widen record raises its row from 19294 to 19296 (PINNED 2026-12-25).

### Alternatives rejected

| Alternative | Why not |
|---|---|
| A hand-written `held` record in place of the preflight and hand-off | the arms would grade a record no verb wrote |
| `USERNAME` left to `TOOL-dRedeemedHarness-8`'s prologue pin | the block would pass or fail by a line far above it |

## 5. Production-readiness checklist

- security — nothing loosens. The new `cross-session` arm holds the door's refusal in place.
- perf / scale — two python starts per claim-on fixture, and the claim writes that were refused before.
- error / empty / loading states — a tree with no runtime kit binds nothing, and the door then refuses by
  name.
- observability — an unbound writer still prints `no-binding` in the arm's own output.
- risks — shard 6 held no other red, so a further cause can only sit behind these arms; the probe ran each
  settle of the block to its end.
- testing — the probes of §6 at the pass, and driver shard 6 on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — behaviour does not change; no page under `help/` describes the claim's writer.

## 6. Acceptance criteria

Each probe lifts the block's setup into a scratch repository with its own bare origin and starts no suite.

- **AC1** — When `write_su_handoff owner-landing` runs with `SU_CLAIMS=on` and its commit is pushed to
  `main`, the claim reads `held`, and `CLAUDE_CODE_SESSION_ID= run_su --settle tRun` exits 0, writes phase
  `LANDED` and leaves the claim `released` under the record's `session` and `keepalive`.
  Red when: the session is unbound, where the preflight is check 109 and the settle is check 103.
- **AC2** — When the dead run `tAwork`, its record carrying this host's name and a lease of the year 2000,
  is settled with no session id, its claim reads `released`.
  Red when: the record names no host, and the settle prints `cross-session`.
- **AC3** — When `seed_su_claim tRun other-session k9 live` follows a hand-off, the next `--settle` with no
  session id exits 0, prints `claim not written — tRun is held live by session other-session` and leaves
  `refs/gov/leases/tRun/build` where the seed put it.
  Red when: the seed writes `refs/gov/runs/tRun`, and the settle releases the run's own lease.
- **AC4** — When `owner-session` settles a claim-on hand-off, the call exits 0, prints a `claim not written`
  line ending `cross-session` and the `re-run --settle tRun` line, and `--claims` reads `held`. The same
  settle with no session id then prints `claim retried — tRun now reads released on the remote`, and a
  third leaves the ref unmoved.
  Red when: the first settle runs with no session id, where it completes and nothing is retried.
- **AC5** — When `grep -c 'whoever settles'` reads `tools/unattended/unattended.sh`, it prints 0, and the
  comment above the claim write in `run_settle` names the two writers the door admits.
  Red when: the comment still promises the write to any settler.

## 7. Gates

Driver shard 6 is owed its run. It runs on the daily held job, or at the close where the owner's typed
opt-in covers it. No pass runs it. The arms below are red at the base, so the base is each one's failing
case.

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `memory hygiene`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · the claim-on settle arms, whose preflight the door refuses at the base · none
New arm: tools/unattended/unattended.test.sh · covers AC4 · the first settle of the `GH36` AC5 arm run under `owner-session`, with one added line for the refusal · shard 6's assertion floor, by one

## 8. Open questions

- **F1 — What does a claim-on settle by another session owe, now that the door refuses it?** (a) The arms
  settle as the owner's terminal, which the door admits, and one arm holds the refusal. (b) The driver
  writes the claim as the node writer whatever session settles. (c) The arms settle under the run's own
  session. (b) reopens what `TOOL-dWellOiledMachine-58` F9 closed and widens a write surface, so it ranks
  last. (c) grades a settler that a hand-off does not have. RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §2 S1 · §4 The changes, Files touched (estimate) · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-26` and
  `2026-12-25-build-TOOL-dRedeemedHarness-11-deviation-27`: the fixture binds the session id the suite exports,
  and the suite's shell-role row is widened. No status, criterion label or criterion number moves.

## 10. Reuse audit

Probe result: the seam is `write_writer_binding` in the driver suite, the one writer of a fixture's session
binding, called here from `init_su_fixture`. For the seeded claim no existing seam fits across blocks.
The lease keys S3 adds are the ones `seed_lease` of the run-claim
block writes. That helper writes the suite's main origin and this block has its own, so the seeder the block
already has is extended and not replaced. `read_host_name`, which the suite sources for this purpose, gives S4
its value.

Recall terms used: settle claim door cross-session no-binding session binding node writer lease released
hand-off fixture RUN_CLAIMS
