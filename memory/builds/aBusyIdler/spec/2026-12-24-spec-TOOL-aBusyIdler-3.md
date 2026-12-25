# TOOL-aBusyIdler-3 — a wake renews its own aged claim last, where every other check passed

**Status:** WONTDO · rev-3 · 2026-12-24 · node a · Tier-2 · base c98353bda3 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md](../build/2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md) | research | TOOL-aBusyIdler-4 |
| [2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md](../build/2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md) | log | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-23-prompt-TOOL-aBusyIdler-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aBusyIdler-3-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-3-2-researcher.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-3-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-3-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-3-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-3-2-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

An idle-wake tick whose only finding is an aged claim runs a full `--resume` and `--audit` to renew it.
This unit makes `--wake` renew that claim itself, as its last step, and answer `HEALTHY`. A stalled
run, a foreign claim, an absent claim and a failed write all still answer `FULL`.

## 2. Scope (IN)

- **S1** — The claim test of `print_wake` in `tools/unattended/unattended.sh` splits its one failing
  answer in two. An own claim whose renewal is due sets a local `due` and the checks go on. Every other
  claim that is not healthy still sets the reason `claim` at the same place as today.
  Observed by AC2, AC3 and AC5.
- **S2** — After the task checks, and only when no reason was set and `due` is set, `print_wake` renews
  the claim through `write_claim`. A write that lands leaves the answer `HEALTHY`. Any other result
  sets the reason `claim`. Observed by AC1, AC2 and AC4.
- **S3** — The words that describe the verb say so: the comment above `print_wake`, the `--wake` entry
  of `tools/unattended/VERBS.template.md` with its rendered guide, and `help/idle-wake.md`.
  Observed by AC6.
- **S4** — The figures. Section 4 holds the before figure and the program that counts it. The same
  program gives the after figure. Observed by AC7 and AC8.
- **S5** — The new arms in `tools/unattended/unattended.test.sh`, as section 7 declares them.
  NOT OBSERVED by a criterion: a pass runs no suite. The main loop observes each arm RED and then
  GREEN at the close, once the owner has typed `slow suites:`.

## 3. Non-goals (OUT)

- The wake prompt. The commands in the Skill, the protocol and the verbs guide stay byte for byte.
- `--beat`, `--resume`, `--audit` and `--dispatch`. None of them changes.
- The due threshold, a quarter of `RESUME_STALE_BOUND`, and every other bound or hook budget.
- Checks 107 and 108, the claim table of `check_claim_writable`, and the compare-and-swap writer.
- A new field on the wake line, or a new reason. A renewal shows in `gov-feed.log`, as every claim
  write does.
- A record of the `FULL` reason in `driver.log`. It would make the count of section 4 exact, but the
  saving does not need it.

### Edges

- **consumes-from** external — build `dFurnishedOrders` has landed on main. It rewrites `read_claims`,
  whose rows this unit reads, so the unit is built on top of it.

## 4. Design

### Why the claim ages in a healthy run

A claim is due a write at a quarter of `RESUME_STALE_BOUND`, which is 1350 s (DERIVED: 5400 / 4).
Ticks come every ten minutes and `--wake` never writes, so a run that dispatches nothing for that long
meets a due claim at a tick. `print_wake` reads the due claim as the reason `claim`
(`tools/unattended/unattended.sh#print_wake`). It tests the claim before the tree clocks and the tasks,
so the line cannot say whether anything else is wrong.

### The mechanism

Two edits inside `print_wake`, and no new function.

**First, the claim test.** Today any exit of `check_claim_writable` other than 2 sets the reason. The
subshell now also tells an own renewal from every other write the table allows:

```bash
( check_claim_writable "$slug" holder "$ka" "${ls_sid:-absent}" "$ka" "$rel" || exit
  [ "$CW_CLS:$CW_ACT" = mine:renew ] ) >/dev/null 2>&1
case $? in 0) due=1 ;; 2) ;; *) why=claim ;; esac
```

| Claim read | Exit of the subshell | Effect |
|---|---|---|
| own, not due | 2 | none, as today |
| own, due | 0 | `due` is set |
| absent, which the table answers `create` | 1 | reason `claim`, as today |
| this session under another keepalive, which it answers `take` | 1 | reason `claim`, as today |
| another session's, or a tombstone | 1 | reason `claim`, as today |

**Second, the renewal.** It sits after the block that sets `task probe` and `task stalled`, and before
the line is printed:

```bash
if [ -z "$why" ] && [ -n "$due" ]; then
  ( check_claim_writable "$slug" holder "$ka" "${ls_sid:-absent}" "$ka" "$rel" || exit
    [ "$CW_CLS:$CW_ACT" = mine:renew ] && write_claim "$slug" live "$ka" quiet "$rel"
  ) >/dev/null 2>&1 || why=claim
fi
```

`write_claim` reads the `CW_` globals that `check_claim_writable` sets, and those die with the first
subshell. So the table is asked again beside the write. It reads the same `CLAIM_ROWS`, from the one
`read_claims` of this call, and starts no second fetch. The subshell stays for the reason the first one
has: a `fail` inside it must not set the status of this verb.

`due` joins the `local` line of `print_wake` with an empty value.

### What holds, and why

- **A stalled run is still found.** Every other reason is tested before the write, so `tree idle` or
  `task stalled` answers `FULL` and moves no ref. The `--resume` that follows then renews the claim, as
  today.
- **Only the holder writes.** `print_wake` reaches the write after `holder` and `lease` passed, so the
  keepalive, the session and the pid of the caller are the ones on the record
  (`tools/unattended/unattended.sh#check_lease_current`). A fresh commit or a heartbeat file that a dead
  session left behind supplies none of the three.
- **A race is lost safely.** The push is a compare-and-swap on the sha the table read. If another
  session moved the ref, `write_claim` returns 1 and the tick answers `FULL · claim`. The `--resume`
  that follows then prints check 108.
- **The record of the write is the holder's own.** The run-state file is passed to `write_claim`, so
  `session`, `host` and `lease-utc` are copied from it. `renews` comes from `read_lease_renewal`, as it
  does for `--resume`. `GOV_DOOR_VERB` is not set, as `--resume` does not set it, so the record door
  judges the two writes alike.
- **The run-state file is not written.** A claim that reads `mine` through the `prior-session` fact is
  renewed too, and the fact stays. That is what a landed `--beat` does. The next holder row of
  `--resume` that writes the claim empties the fact.

### The words that change

| Place | Change |
|---|---|
| comment above `print_wake` | "It writes nothing" becomes: it writes nothing to the record, and it renews the run's own due claim when no reason holds |
| `--wake` entry of `tools/unattended/VERBS.template.md` | one sentence: where `RUN_CLAIMS` is `on`, an own claim that is due is renewed last, and `claim` means the claim is absent, not this run's, or its renewal did not land |
| `help/idle-wake.md`, the paragraph under "Running it" | the same fact, beside "It writes nothing to the run's record or worktree", which stays true |
| `help/idle-wake.md`, the `claim` row | `RUN_CLAIMS` is `on` and the claim is absent, another session holds it, or its due renewal, tried only when no other row holds, did not land |

`memory/guides/UNATTENDED-VERBS.md` is a copy of its template and is written by
`tools/unattended/adopt-unattended.sh`.

### Measurement

The instrument is `.git/runlog/driver.log` joined to `.git/gov-feed.log`, both in the main checkout.
`driver.log` does not hold the `FULL` reason, so the count is inferred. It takes each `--resume` that
is the first after a `--wake`, and asks whether the feed shows a write of the build's lease between the
end of that wake and the end of that resume. Run it with the two logs, the slug, and a start and an end time in UTC:

```python
import calendar, sys, time
log, feed, slug, start, until = sys.argv[1:6]
def read_utc(text): return calendar.timegm(time.strptime(text, "%Y-%m-%dT%H:%M:%SZ"))
rows = [dict(x.split("=", 1) for x in line.rstrip("\n").split("\t") if "=" in x)
        for line in open(log, encoding="utf-8", errors="replace") if "ev=end" in line]
rows = sorted((r for r in rows if r.get("slug") == slug
               and read_utc(start) <= float(r["t"]) <= read_utc(until)), key=lambda r: float(r["t"]))
feed_rows = [line.rstrip("\r\n").split("\t") for line in open(feed, encoding="utf-8", errors="replace")]
wrote = [read_utc(f[5]) for f in feed_rows if len(f) == 6 and f[1] == f"refs/gov/leases/{slug}/build"]
wakes = resumed = claim = 0
since = None
for r in rows:
    if r["verb"] == "--wake":
        wakes, since = wakes + 1, float(r["t"])
    elif r["verb"] == "--resume" and since is not None:
        resumed += 1
        claim += any(since <= w <= float(r["t"]) + 2 for w in wrote)
        since = None
assert wakes, "no wake matched: check the log path, the slug and the window"
print(f"{slug} wakes={wakes} resumed={resumed} claim={claim} per-100-wakes={100 * claim / wakes:.0f}")
```

| Figure | Before | Source |
|---|---|---|
| resumes after a wake that wrote the claim, `dFurnishedOrders` | 47 of 52, over 158 wakes, 30 per 100 wakes | PINNED 2026-12-24, the program above from `2026-12-01T00:00:00Z` to `2026-12-23T17:57:30Z` |
| time of those resumes and of the 46 audits after them | 96.7 and 74.8 minutes | PINNED 2026-12-23, `2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md` |
| expected saving at the base | about 1.7 minutes per unit, over 54 units (PINNED) | the same record |

The count is an upper bound for "the claim alone", because the claim is tested before the other
reasons. In 36 of the 47 a commit was under 1800 s old (PINNED 2026-12-23), so `tree idle` could not
hold there. The other 11 are undecided. So a run after this unit may show at most 11 per 158 wakes,
which is 7 per 100 (DERIVED).

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `help/idle-wake.md`
- `memory/project/shell-role.txt`

`TOOL-aBusyIdler-1` changes `tools/unattended/VERBS.template.md` too, which is why this unit has order 2.
The driver gains about ten lines, so its row in `memory/project/shell-role.txt` is widened with the
record that file asks for. The pass commit also carries the unit's own records and the indexes the
pre-commit hook asks for.

### Alternatives rejected

- **Call `write_claim_beat` whole from `--wake`.** It adds a liveness read and a second claim fetch,
  and it cost more than the direct write in the research record.
- **Let the prompt run `--beat` on `FULL · claim`.** The claim is tested before the tree clocks, so a
  stalled run would print `claim` and skip its audit.
- **Raise the due threshold.** Each renewal would still cost the pair. It would only come less often.
- **Defer every claim reason to the end.** An absent or foreign claim would then hide behind
  `tree idle`, and the reasons would leave the order `--resume` tests them in.

## 5. Production-readiness checklist

- security — No new writer. The write goes through `check_claim_writable`, `write_claim` and the record
  door, and only for a claim the table calls this run's own.
- perf / scale — A due tick gains one claim write, 13.5 s traced (PINNED 2026-12-23), and drops a
  resume with a median of 52.5 s (PINNED 2026-12-23) and its audit. A tick that is not due gains
  nothing.
- error / empty / loading states — A remote that refuses, times out or was moved leaves the claim as it
  was and answers `FULL · claim`. The line and exit 0 stay.
- observability — Each renewal is a row in `gov-feed.log`. The `driver.log` row of the wake carries its
  time.
- risks — A run whose commits go on but whose work is useless is renewed without a resume. `--resume`
  renews it today as well, so nothing that stopped such a run is lost.
- testing — Direct probes on a scratch repository, and three arms in the driver's suite.
- migration — N/A: no stored shape changes. The old driver reads a claim this one wrote, and undoing
  the unit is one revert.
- user docs — `help/idle-wake.md` and the verbs guide.

## 6. Acceptance criteria

The probes use a scratch repository with a bare `origin`, `RUN_CLAIMS="on"` and a session bound by
`tools/runtime/session_binding.py`, since the record door refuses an unbound writer. A preflight under
the keepalive `k1` writes the claim, and the record is committed. `RESUME_STALE_BOUND="8"` makes the
claim due after two seconds. "The ref" is `refs/gov/leases/<slug>/build` in the bare `origin`. "The
wake" is `unattended.sh --wake <slug> --keepalive-id k1`.

- **AC1** — When the wake runs over an aged own claim and nothing else is due, it prints one
  `HEALTHY` line and exits 0. The ref has moved by one commit, whose `beat-utc` is newer and whose
  `session`, `keepalive` and `epoch` are unchanged. `git status --porcelain` and the hash of `RUN.md`
  are as before.
  Red when: the renewal is cut, as in the driver at `c98353bda3`, which prints `FULL · claim`.
- **AC2** — When the claim is aged and the newest commit and write are older than `UNIT_STALL_BOUND`,
  the wake prints `FULL · tree idle` and the ref has not moved. The same holds with `FULL · task stalled`
  for a registered task whose heartbeat is older than `TASK_STALL_BOUND`.
  Red when: the write runs before the clock or the task checks, or an aged claim still sets the reason
  first.
- **AC3** — When the ref holds another session's live claim, and again when no claim is on the remote,
  the wake prints `FULL · claim`, exits 0, and leaves the refs under `refs/gov/` in `origin` as they
  were. Each answer is the same with an idle tree.
  Red when: the test for `mine:renew` is cut, so an absent claim is created or read as due.
- **AC4** — When the claim is aged and a `git` stub fails the push, and again when the stub moves the
  ref to a third commit just before it, the wake prints one `FULL · claim` line, exits 0 and prints no
  check. The ref holds what it held before the push, or the third commit.
  Red when: the result of `write_claim` is ignored, or its refusal reaches the output or the exit.
- **AC5** — When the claim is younger than a quarter of `RESUME_STALE_BOUND`, the wake prints
  `HEALTHY` and the ref has not moved. This probe sets that bound to 5400. With `RUN_CLAIMS="off"`
  its output equals that of the driver at `c98353bda3`.
  Red when: the renewal runs without `due`.
- **AC6** — When `grep -n "renew" help/idle-wake.md` and the same over the `--wake` entry of
  `memory/guides/UNATTENDED-VERBS.md` run, each finds the new sentence, and `cmp` finds the guide equal
  to `tools/unattended/VERBS.template.md`. `git diff --name-only` of the unit names neither
  `tools/unattended/SKILL.template.md` nor `tools/unattended/PROTOCOL.template.md`.
  Red when: the guide is not rendered again, or a page still says that a due claim is `FULL`.
- **AC7** — When one aged tick is run on the scratch repository with the driver at `c98353bda3`, as the
  wake, `--resume` and `--audit`, and one with the new driver, `2026-12-23-build-TOOL-aBusyIdler-1-verb-times.py` over each `driver.log`
  shows three calls before and one after, and a smaller total after.
  Red when: the new tick still needs the pair, or costs as much as it.
  figure: DERIVED at the observation, from the two logs of one sitting.
- **AC8** — When the program of section 4 runs over the first unattended run with 100 wakes under this driver, it
  prints `per-100-wakes=7` or less, against 30 before.
  Red when: claims still age into resumes, for a reason the probes did not meet.
  fixture: a run with `RUN_CLAIMS="on"` and at least 100 wakes under the new driver. None exists today.
  The run that builds this unit may serve, with the start time at the unit's commit in its worktree.
  figure: the bound 7 is PINNED here. The count is DERIVED from the logs.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `unattended kit gate` · `unattended skill wiring` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `docs`

New arm: tools/unattended/unattended.test.sh · covers AC1 · an aged own claim alone reads `HEALTHY` and moves the ref; staged by the renewal block cut from `print_wake` · the assertion floor up by the added assertions
New arm: tools/unattended/unattended.test.sh · covers AC2 · an aged claim with an idle tree reads `FULL · tree idle` and moves no ref; staged by the renewal block moved above the clock check · the assertion floor up by the added assertions
New arm: tools/unattended/unattended.test.sh · covers AC3 · a foreign claim reads `FULL · claim`; staged by the `*)` branch of the new `case` cut · the assertion floor up by the added assertions

The three arms sit beside the holder-renewal arms, where `build_claim_held`, `seed_claim` and
`read_claim_ref` are defined. They cannot join the arms of `build_wake_fixture`, which come earlier in
the file and count on an `origin` with no claim. Those arms stay as they are and stay green. The suite
is slow, so its run is owed until the owner types `slow suites:`.

## 8. Open questions

- **F1 — when may this unit close, given that AC8 needs a run that does not exist yet?**
  (a) It stays INPROGRESS after its code lands, until a run with 100 wakes has been counted.
  (b) It closes on AC1 to AC7, and the after figure of a real run is left to a later report.
  RESOLVED (agent, 2026-12-24, delegated): (a). The brief asks each unit for an after figure from the
  same instrument as its before figure, and the fixture of AC7 is not that instrument. The cost is that
  the build stays open until the count is read.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · S1 to S5 · retired unbuilt. TOOL-aPunctualDriver-1 had already built the same renewal, last in `print_wake`, on `branch/fix-driver-ceaa6d`, and it answers TOOL-aCountedHours-8, so this header closes no ask.
- rev-3 · 2026-12-24 · AC7 · the timing instrument's file is renamed to the dated form; nothing else moves.

## 10. Reuse audit

The seams are `print_wake`, `check_claim_writable` and `write_claim`, all in
`tools/unattended/unattended.sh`. No reuse scout record names this unit. No existing seam fits whole:
`write_claim_beat` is the one function that renews a claim and nothing else, and section 4 says why it
costs too much here. So the unit calls the two functions it is built from, and adds none.

The evidence is `2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md`, whose picked
candidate for unit 3 this is. Its code claims were read again at the base. Its count of 47 in 52 was
reproduced with the program of section 4.

`gotchas.py --for-paths` over the touched files selects these classes, among others:

- `two-answers-to-one-question` — both calls ask `check_claim_writable`, over one read of the claims.
- `destructive-step-before-its-precondition` — the write is the last step, which AC2 observes.
- `fixture-passes-by-finding-nothing` — AC2 to AC4 compare the ref itself, and AC1 shows that the same
  fixture does move it.

The recall query with the terms below was stopped at its bound of 550 s without an answer (PINNED 2026-12-24).
No recall hit supports this spec, so M7's regrounding should run it again.

Recall terms used: wake keepalive claim-renewal lease-renewal idle-wake beat due-quarter RESUME_STALE_BOUND check-108 claim-lost write_claim tree-idle
