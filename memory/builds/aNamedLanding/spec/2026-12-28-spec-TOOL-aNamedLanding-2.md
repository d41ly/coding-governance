# TOOL-aNamedLanding-2 — the unattended kit's live reads of the remote follow the declared landing branch

**Status:** CLOSED · rev-3 · 2026-12-29 · node a · Tier-2 · base b917efc7 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-28-build-TOOL-aNamedLanding-2-1-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-deviation-1.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-deviation-1.md) | deviation | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-deviation-2.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-deviation-2.md) | deviation | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-deviation-3.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-deviation-3.md) | deviation | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-deviation-4.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-deviation-4.md) | deviation | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-deviation-5.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-deviation-5.md) | deviation | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-widen-3.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-widen-3.md) | widen | — |
| [2026-12-28-build-TOOL-aNamedLanding-2-widen-4.md](../build/2026-12-28-build-TOOL-aNamedLanding-2-widen-4.md) | widen | — |
| [2026-12-29-build-TOOL-aNamedLanding-2-deviation-6.md](../build/2026-12-29-build-TOOL-aNamedLanding-2-deviation-6.md) | deviation | — |
| [2026-12-29-build-TOOL-aNamedLanding-2-deviation-7.md](../build/2026-12-29-build-TOOL-aNamedLanding-2-deviation-7.md) | deviation | — |
| [2026-12-29-build-TOOL-aNamedLanding-2-deviation-8.md](../build/2026-12-29-build-TOOL-aNamedLanding-2-deviation-8.md) | deviation | — |
| [2026-12-29-build-TOOL-aNamedLanding-2-widen-10.md](../build/2026-12-29-build-TOOL-aNamedLanding-2-widen-10.md) | widen | — |
| [2026-12-29-build-TOOL-aNamedLanding-2-widen-7.md](../build/2026-12-29-build-TOOL-aNamedLanding-2-widen-7.md) | widen | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md) | research | TOOL-aNamedLanding-1 TOOL-aNamedLanding-3 |
| [2026-12-28-prompt-TOOL-aNamedLanding-2-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-2-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-2-3-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-3-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-2-4-builder.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-4-builder.md) | log | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-2-5-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-2-5-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-1-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-2-spec-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-3-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-3-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-4-builder.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-4-builder.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-5-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-5-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-6-spec-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-6-spec-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-2-fix-1.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-2-fix-1.md) | research | — |
| [2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md](../reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md) | diff-review | TOOL-aNamedLanding-1 TOOL-aNamedLanding-3 |
| [2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md](../reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md) | diff-review | TOOL-aNamedLanding-1 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4 |

<!-- /gen:spec-records -->

## 1. Goal

The unattended kit asks the remote for its HEAD in four places and takes that branch as the one a run
is anchored on and lands on. Where the default branch declares a landing branch in
`.governance/landing-branch`, each of the four answers with that branch instead. A repository whose
default branch is not its landing branch can then run unattended, and one that declares nothing sees
no change.

## 2. Scope (IN)

- **S1** — `tools/unattended/lib-unattended.sh` carries the ladder block, moved there from
  `tools/unattended/unattended.sh`, and gains `read_declared_tip`, the one step all four readers take.
  It reads the declaration at the advertised commit and asks the remote for the declared branch's tip.
  Observed by AC1, AC4, AC5 and AC6.
- **S2** — `observe_anchor` sets `AREF` and `ASHA` to the declared branch and its tip. Checks 27, 28,
  29 and 30 judge that answer, and the driver gains no `fail` call site. Observed by AC1, AC3 and AC4.
- **S3** — `read_advertised_tip` answers the same, silently, in `ADVQ_REF`, `ADVQ_SHA` and `ADVQ_WHY`.
  Observed by AC1 and AC4.
- **S4** — `read_advertised_head` answers the declared branch's tip, and compares that tip with
  `GATE_PUSH_BASE`. Observed by AC5.
- **S5** — `tools/unattended/check-unattended.sh` sets `ADV_HEAD` and `ADV_NAME` to the declared branch
  and its tip, and refuses under check 9 a declaration it cannot follow. Observed by AC6.
- **S6** — With no declaration, each of the four prints what it prints today, but for the driver line
  numbers the gate quotes, and asks the remote no more often. Observed by AC2.
- **S7** — `tools/unattended/PROTOCOL.template.md` states the rule and its limit, and
  `memory/guides/UNATTENDED-PROTOCOL.md` is re-rendered from it. Observed by AC7.

## 3. Non-goals (OUT)

- The parse of the file and every offline reader, the driver's own offline sites among them. Those are
  TOOL-aNamedLanding-1's, and so is the help page.
- The refusal of a push that changes the file, which is TOOL-aNamedLanding-3's.
- `branch_tip_quiet`. It asks for the run's own branch and never for HEAD.
- Check 3 on the remote's default branch. `check_branch` refuses a run standing on the landing branch.
  A run started on the default branch itself is not refused once another branch is declared. In the
  adopter this build serves that branch holds no kit to start.
- A second hop, a configuration key, and any message that proposes changing the remote's default.

### Edges

- **consumes-from** `TOOL-aNamedLanding-1` — `read_landing_sh <rev>` inside the ladder block, and the
  offline readers. Without the first, nothing here can parse the file; without the second, the lander
  pushes to a branch the run is not anchored on. Its remote-literals gate must admit the
  `ls-remote --symref` these three kit files keep

## 4. Design

### The shared step

The driver, the gate and both history legs already source `lib-unattended.sh`, so the ladder block
moves there and the driver's copy is deleted. The number of copies stays the same.

```
read_declared_tip <runner> <outfile> <remote> <sha of HEAD> [tracking ref of HEAD's branch]
  0    LT_REF and LT_SHA hold the declared ref and its tip, or are both empty: nothing is declared,
       or this clone lacks the commit. LT_UNKNOWN=1, with LT_WHY, marks the second where the
       declaration went unread
  1    LT_WHY says why: the declaration is refused, or the remote holds no such branch
  5    the remote did not answer
  124  the runner's wall-clock bound fired
```

It calls `read_landing_sh` with the sha and `RR_GIT=GIT`, so the read keeps the kit's object pins. The
reason of every status but 0 goes into `LT_WHY`. When a branch is
declared it calls the runner once, with `ls-remote --exit-code <remote> refs/heads/<X>` and the caller's
own scratch file. The runner takes `<outfile> <git args…>`, which is `observe_remote`'s shape in the
driver and `GOVREF_RUNNER`'s in `tools/lib/gov-ref.sh`. The gate's runner makes no call, as said below.

The answer is the row whose second field equals `refs/heads/<X>` exactly. Git matches the pattern at
the tail of a ref, so a pushed branch named `x/refs/heads/land` is listed beside `land`. This was seen
in a scratch repository on 2026-12-28. Status 2, or no such row, is status 1 here: the reason names the
file, the branch, and that the remote holds no such branch. Nothing falls back to the default branch.

**An unread declaration is said and never taken as none.** Where the clone lacks the advertised commit,
its file cannot be read. The step then looks at the tree of the tracking ref it was handed, the last
fetched copy of HEAD's branch. Where that tree holds `.governance/landing-branch`, readable or not, the
step still answers 0 with nothing declared, sets `LT_UNKNOWN=1`, and says in `LT_WHY` which commit is
missing and which branch to fetch. The run can write a tracking ref, so the ref only ever withholds an
answer: no branch name is read from it. Where that tree holds no such file, or no ref was handed over,
`LT_UNKNOWN` stays 0 and each caller says what it says in a repository that declares nothing.

### The four readers

Each asks for HEAD as today. Each follows the declaration only where the advertised commit is in this
clone, since its file cannot be read otherwise. The last three hand the step the tracking ref of HEAD's
branch, `refs/remotes/<remote>/<branch>`. `observe_anchor` hands over none, since checks 29 and 30 refuse
there.

| Reader | Commit absent, `LT_UNKNOWN` 0 | Commit absent, `LT_UNKNOWN` 1 | Declared and followed | Refused or unanswered |
|---|---|---|---|---|
| `observe_anchor` | checks 29 and 30, as today | never set: no ref is handed over | ref and sha replaced before check 29 | 1 is check 28; 5 and 124 are check 27 |
| `read_advertised_tip` | today's reason, ref and sha kept | `ADVQ_WHY` says it, ref and sha emptied | ref and sha replaced, then today's test that the tip is here | `ADVQ_WHY` says which, ref and sha emptied |
| `read_advertised_head` | today's comparison, then today's reason | `ADVH_WHY` says it, ahead of the comparison, and the caller widens | sha replaced, then compared with `GATE_PUSH_BASE`, then tested | `ADVH_WHY` says which, and the caller widens |
| `check-unattended.sh` | `ADV_HEAD_OK` stays 0, as today | `ADV_HEAD_OK` stays 0 and `ADV_NAME` is emptied, see below | `ADV_HEAD` and `ADV_NAME` replaced before `ADV_HEAD_OK` is set | see below |

`read_advertised_tip` empties the ref and sha on a refusal and on an unread declaration because
`derive_refreshed_at` reads a filled pair as "observed, not in this clone". With the pair empty it
records `unobserved`, so `refreshed-at` names no tip of a branch runs may not land on.

**`observe_anchor`** has no room for a new refusal: the driver stood at its ceiling, 352 of 352
(PINNED, `REFUSAL_CEILINGS`, read 2026-12-28 at `47e25dabd9`). At `b917efc76f` the ceiling and the
count of `fail` sites are each one higher, and this unit adds no site. So the step runs between the
parse and check 27, and the existing sites serve both calls:

- Its status 5 or 124 becomes the `rc` that check 27's two sites already read.
- Check 28 reads `the remote answered $_an: $rem at $uf`. `_an` holds today's words unless the step
  answered 1, when it reads "and its declared landing branch cannot be followed: " and then `LT_WHY`.
- Check 29's words "advertise as its default" become a variable, which reads "declare as its landing
  branch" where a branch is declared. `GOV_DEFAULT_BRANCH` is compared with the declared ref and can
  still only refuse.
- Check 30 tests the declared tip, and names the declared ref and sha.

**`read_advertised_head`** spelled its bounded command inline. That command is now the function
`run_history_remote`, the runner for both calls.

**The gate** already makes a second bounded call, `ls-remote --heads`, whose answer holds every
branch's tip. It calls `read_declared_tip` as the others do, and hands it the scratch file holding that
answer and a runner, `read_heads_status`, that makes no call: it returns the `--heads` call's own status
and leaves the answer in place. So the exact match and the words of each refusal have one spelling, and
the gate makes no third call. A refused declaration, or a branch the answer does not hold,
empties `ADV_HEAD` and `ADV_NAME` and is one new check 9 refusal, printed once and outside the
per-record loop. The gate stood at 263 of 266 (PINNED, read 2026-12-28), so one site fitted. Without
that refusal the arms that stay silent on an unknown tip would pass. Where the `--heads` call itself
failed, both are emptied and today's check 9 message for that fault is printed.

An unread declaration is no refusal. It empties `ADV_NAME` alone and prints the reason on the report
channel. Check 19 then skips, where it would have excluded the local default branch in the landing
branch's place. The local arm of check 15 does not run while the advertised tip is absent, so nothing
changes there.

### Who uses the answer, and why none changes

Each was read at `47e25dabd9` for this spec.

| Consumer | How it names the declared branch |
|---|---|
| recorded `anchor-ref`, `anchor-sha` | `--preflight` writes them from `AREF` and `ASHA` |
| the BASE and the authorization | `resolve_base` takes the merge-base of `ASHA` and HEAD |
| check 3 and the build opening | `default_branch` answers from `AREF` first; `run_open_build` compares with `AREF` |
| `GATE_PUSH_BASE` and `GATE_ATTRIBUTE` | the `gates-green` arm sets both from `ASHA` |
| `--landed`, in place | `read_derived_phase` through `read_advertised_tip`, which takes `AREF` and `ASHA` when set |
| `--landed`, primary | the local arm's branch is `AREF`, the remote arm's tip is `ASHA` |
| the gate's anchor scope | `ORIGIN_SCOPE` reads `.unattended.conf` at `ADV_HEAD`, now the landing branch's |

### The protocol

Section 1 gains one paragraph after its four properties:

> **A declared landing branch stands for the default branch throughout.** Where
> `.governance/landing-branch` at the tip the remote advertises for its own HEAD names a branch, the
> anchor is that branch and its advertised tip. The file is read on the default branch alone, one hop,
> so a branch that names itself gains nothing. The limit: where the remote does not protect its default
> branch, a run holding the push credential can change the file there, and only the local hook refuses it.

Section 2's fact on the anchor ref name says "at pin time for its own HEAD, or for the declared landing
branch". At `b917efc76f` the render measured 68302 bytes, 72 under its row of 68374 (PINNED, read
2026-12-29), in `tools/template-size-limits.txt`. With this text it measures 68827 bytes (PINNED, read
2026-12-29), and the row rises to that. The raise is made on the four terms that file states, with this unit's row in
`memory/DECISIONS.md`.

### Inventory

`read_declared_tip`, `run_history_remote`, `LT_REF`, `LT_SHA`, `LT_WHY` and `LT_UNKNOWN` in the library,
and `read_heads_status` in the gate; the lexicon's naming predicates grade the functions. No verb, flag, key
or record fact is minted.

### Files touched (estimate)

- `tools/unattended/lib-unattended.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/check-unattended.sh`
- `tools/unattended/PROTOCOL.template.md`
- `memory/guides/UNATTENDED-PROTOCOL.md`
- `tools/template-size-limits.txt`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/check-pass-order.test.sh`
- `memory/project/shell-role.txt` and `memory/project/spawn-idiom-sites.txt`, the measured counts. Both
  ledgers only shrink and count per file, so the moved block owes a row on each side: the files that grew
  through one widen record a ledger, and the driver's two rows lowered. The fix pass after the closing
  review widens the shell-role rows of the six kit files it grew, the driver's among them, through one more
- `memory/map/generated/symbols.json`, regenerated

Two more are no part of the pass commit, and the driver commits them with the records:
`memory/DECISIONS.md`, this unit's row, and `memory/project/code-purpose-pending.txt`, regenerated, whose
new rows name the pass commit.

### Bug classes

- `fixture-passes-by-finding-nothing` — a fixture whose declaration is never read passes every arm that
  expects no change
- `two-answers-to-one-question` — four readers of one advertisement, of which three would follow the file
- `fixture-inherits-ambient-machine-state` — an exported `GOV_DEFAULT_BRANCH` or `GOV_REMOTE` decides
  these arms

### Alternatives rejected

- **A second copy of the block in the library.** The driver sources the library, so its own copy would
  only redefine the same functions.
- **A new driver refusal with a raised ceiling.** The existing sites can say it.
- **Reading `<remote>/HEAD` or a tracking ref for the declared branch.** The run can write both. The one
  tracking ref the step looks at can only withhold an answer.

## 5. Production-readiness checklist

- security — the declaration is read at the commit the remote advertises for its own HEAD, so a run's
  branch cannot choose its anchor. The limit on an unprotected default branch is stated in the protocol.
- perf / scale — one more bounded call per observation where a branch is declared, none otherwise, and
  none in the gate.
- error / empty / loading states — a bad file, a missing branch, an unfetched tip, an unread declaration,
  no answer and a fired bound are each told apart in §4.
- observability — the preflight line and the record name the declared ref and sha.
- risks — an unfetched default branch hides the declaration. Three readers say so where its last fetched
  copy holds the file. Where that copy holds none, each answers as if nothing were declared. F1 says what
  the preflight prints.
- testing — each criterion runs in a scratch repository, and the suites are owed by name.
- migration — N/A — a record pins its own anchor and no recorded fact changes shape.
- user docs — the protocol, S7. The help page is TOOL-aNamedLanding-1's.

## 6. Acceptance criteria

The fixture is one scratch adopter, built by the builder's script in the scratch directory. Its bare
remote's HEAD is `main`, which holds one plain file and `.governance/landing-branch` naming `land`.
`land` holds the kit, its conf with `LANDER_MODE="in-place"`, the real `tools/push-main.sh` as `LANDER`,
a stub bar that records its environment, and a build README. The clone's pointer names `main`, and
`GOV_DEFAULT_BRANCH` and `GOV_REMOTE` are unset. "At base" means the same fixture with the kit files of
`47e25dabd9`.

- **AC1** — When `unattended.sh --preflight`, the unit commits, `push-main.sh --prepare`,
  `unattended.sh --close`, `push-main.sh --land` and `unattended.sh --landed` run in turn, each exits 0.
  The record's `anchor-ref` is `refs/heads/land`, the bar saw `GATE_PUSH_BASE` equal to `land`'s
  advertised tip, `--landed` names `refs/heads/land`, and `git ls-remote` shows `main` unmoved.
  Red when: any reader still answers `main`. At base the preflight refuses.
- **AC2** — When the file is removed from `main`, `unattended.sh --preflight` refuses with the output it
  gives at base, byte for byte. In a second fixture whose default branch holds the kit and no file,
  `--preflight` succeeds and `check-unattended.sh` and `check-pass-order.sh` run. Each prints what it
  prints at base, times and process ids apart, and a `git` shim on `PATH` counts the same number of
  `ls-remote` calls. One difference is allowed: the line numbers that three lines of
  `check-unattended.sh` quote from `tools/unattended/unattended.sh`, which the ladder block left. They
  are 11 lower (PINNED, 2026-12-29: the 13 measured over `47e25dabd9` on 2026-12-28, less the two lines
  that commit `46379bd37a` adds above them).
  Red when: a message changed for a repository that declares nothing, or a second call is made.
- **AC3** — When the branch of a run already opened commits a `.governance/landing-branch` naming itself
  and pushes it, `unattended.sh --preflight` answers with the anchor `refs/heads/land` again. A first
  preflight cannot show this: check 114, older than this unit, refuses that branch there, because opening
  a build writes no such file.
  Red when: the file is read anywhere but at the commit advertised for HEAD.
- **AC4** — When `unattended.sh --preflight` runs over each state below, it exits non-zero, records no
  anchor and prints the check named. Over each state but the last, a sourced call of
  `read_advertised_tip` returns non-zero with its reason in `ADVQ_WHY` and prints nothing.

  | State | Check |
  |---|---|
  | the file holds two lines, or is empty | 28, naming the file |
  | the file names a branch the remote does not hold, while it holds `x/refs/heads/<that name>` | 28, naming the branch |
  | a `git` shim exits 128 on the second `ls-remote` | 27, did not answer |
  | the shim sleeps past a lowered `REMOTE_BOUND` on the second `ls-remote` | 27, killed by the bound |
  | `land`'s tip was committed in the bare remote and never fetched | 30, naming `refs/heads/land` |
  | `GOV_DEFAULT_BRANCH=main` is exported | 29, naming the declared branch |

  `grep -cE 'fail [0-9]+ "' tools/unattended/unattended.sh` prints the count it prints at the unit's
  parent commit.
  Red when: a state falls back to `main`, is reported as another, or costs the driver a new site.
  figure: the count is DERIVED at observation.
- **AC5** — When `check-pass-order.sh` runs on the unit branch, its summary reads
  `range <land's tip>..<HEAD>`. It reads the same with `GATE_PUSH_BASE` set to `land`'s tip, and
  `range whole` with it set to `main`'s tip.
  Red when: the range starts at `main`, or the push base is compared before the file is followed.
- **AC6** — When `check-unattended.sh` runs over the landed record of AC1, no check 9 or 15 line
  names that record, and the summary names `land`'s tip as the advertised one. With the file holding two lines, or naming a branch the remote does not
  hold, it exits 1 with one check 9 line naming the file. The shim counts two `ls-remote` network calls
  each time.
  Red when: the record is graded against `main`, a bad file passes in silence, or a third call is made.
- **AC7** — When `cmp tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md` runs, it
  exits 0, `grep -c 'governance/landing-branch'` over the render prints at least 1, and
  `tr -d '\r' < memory/guides/UNATTENDED-PROTOCOL.md | wc -c` prints the number in that file's row of
  `tools/template-size-limits.txt`.
  Red when: the guide is not re-rendered, or the row and the render disagree.
  figure: DERIVED at observation.

## 7. Gates

`unattended kit gate` · `unattended protocol size` · `remote literals (kit code names no remote)` · `lexicon naming predicates` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `routed-commits selftest` · `scratch-guard self-test` · `tier2-review self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 · the parent's driver over the suite's in-place fixture with the declaration on the remote's `main`, where the preflight refuses · FLOOR_ASSERTIONS and FLOOR_SHARD_8
New arm: tools/unattended/check-pass-order.test.sh · covers AC5 · the parent's library, whose range starts at the default branch · none
New arm: tools/unattended/check-unattended.test.sh · covers AC6 · a two-line declaration, which the parent's gate does not read · FLOOR_ASSERTIONS and FLOOR_SHARD_1
New arm: tools/unattended/unattended.test.sh · covers none · the kit of `da9b2a29dd` where the declaration went unread, one line or two, whose park records the default branch's tip as `unlisted` · FLOOR_ASSERTIONS and FLOOR_SHARD_8
New arm: tools/unattended/unattended.test.sh · covers none · the rule on bounded remote reads, with the call in `read_declared_tip` changed to `GIT ls-remote` · FLOOR_ASSERTIONS and FLOOR_SHARD_3
New arm: tools/unattended/check-pass-order.test.sh · covers none · the library of `da9b2a29dd` where the declaration went unread, which gives another reason for the whole range · none
New arm: tools/unattended/check-unattended.test.sh · covers none · the gate of `da9b2a29dd` where the declaration went unread, whose check 19 excludes the local default branch · FLOOR_ASSERTIONS and FLOOR_SHARD_1

The three arms of the unread declaration run over a default branch that moved inside the bare remote
alone. Each has a control whose default branch declares nothing, green on both sides. Each floor named
rises by the assertions added.

The driver suite's rule on bounded remote reads covers the driver, the gate and
`tools/unattended/lib-unattended.sh`. In the library it admits `run_history_remote` and the one line of
`read_declared_tip` whose runner is its first argument.

The pass-order arm stands on `seed_range_fixture`, which now seeds the memory-tree kit through
`seed_fixture_kits`, as `mkfixture` of that suite does. Without it the leg exits 2 before it grades
anything, over the parent and over this change alike, so no arm on that fixture could turn green.

The last seven legs are owed by their guards alone. The suites are held: each arm is seen red and green by running its own commands directly, and the
suites are named owed.

What these checks do not see: a remote that answers the two calls from different states, a default
branch that anyone may push to, and a caller that hands `read_declared_tip` a runner with no bound. The driver suite's arm lands by a push of its own, so only the fixture of
§6 runs the real lander.

## 8. Open questions

- **F1 — which refusal comes first where the default branch's tip is not in this clone?** The brief says
  an unfetched tip is refused as today and that the variable is checked against the declared branch. In
  the code the variable's check, 29, stands before the fetch check, 30. With the tip absent the
  declaration is unknown, so a node exporting the declared branch's name is told by check 29 that the
  remote does not advertise it, when the cure is a fetch.
  (a) Keep the order, and follow the file before 29 only where the tip is here. (b) Move 30 ahead of 29.
  RESOLVED (agent, 2026-12-28): (a). Under (b) a repository that declares nothing prints a different
  refusal, which the brief forbids. The cost of (a) is one misleading refusal until the clone fetches.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — does the gate ask the remote once more?** The brief has every reader ask again for the declared
  branch. (a) The gate takes the tip from the `--heads` answer it already holds. (b) It makes a third call.
  RESOLVED (agent, 2026-12-28): (a). The bytes are the same remote's, under the same bound, and a third
  call would lengthen every push.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft.
- rev-2 · 2026-12-29 · §2 · §4 · §6 · §7 · the build's departures folded, from
  2026-12-28-build-TOOL-aNamedLanding-2-deviation-1, 2026-12-28-build-TOOL-aNamedLanding-2-deviation-2,
  2026-12-28-build-TOOL-aNamedLanding-2-deviation-3, 2026-12-28-build-TOOL-aNamedLanding-2-deviation-4 and
  2026-12-28-build-TOOL-aNamedLanding-2-deviation-5; the base is b917efc7, over which the unit was laid
  again, and the protocol's sizes, the function names and the raised floors are as built.
- rev-3 · 2026-12-29 · §4 · §5 · §6 · §7 · the fix pass after the closing review folded, from
  2026-12-29-build-TOOL-aNamedLanding-2-deviation-6, 2026-12-29-build-TOOL-aNamedLanding-2-deviation-7 and
  2026-12-29-build-TOOL-aNamedLanding-2-deviation-8: an unread declaration is said and three readers
  withhold their answer, the rule on bounded reads covers the library, and AC2's figure follows the driver.

## 10. Reuse audit

No scout ran for this unit. The seams were found by reading the kit. `read_landing_sh`, from
TOOL-aNamedLanding-1, is the parse. `observe_remote` is the bounded runner, passed by name as
`tools/lib/gov-ref.sh` already does with `GOVREF_RUNNER`. `lib-unattended.sh` is the home, because all
four readers' files source it. No existing seam fits the second ask itself: `branch_tip_quiet` asks for
one named branch, but it derives the name from the checkout and requires the tip to be an ancestor of HEAD.

Recall terms used: `python tools/memory-recall/query.py "how does the unattended driver observe the
remote's default branch as its anchor" --terms "observe_anchor advertised tip symref ls-remote default
branch anchor GOV_DEFAULT_BRANCH landing branch remote HEAD bounded observation GATE_PUSH_BASE"`
