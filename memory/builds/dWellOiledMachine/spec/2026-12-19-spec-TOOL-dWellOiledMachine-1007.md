# TOOL-dWellOiledMachine-1007 — `unattended.sh --lease fields <key>...`: the lease reader keeps the node beat's keys, and one read-only act prints them by name

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 100 · advances TOOL-dWellOiledMachine-62 · closes TOOL-dPlacedRequest-112
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1007-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1007-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1007-deviation-1644.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1007-deviation-1644.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1007-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1007-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The supervisor's beat writes seven `node-` keys onto a lease, and no verb returns them. No verb prints a
lease's `offer` either. This unit makes the lease reader keep the seven keys and adds
`--lease fields <key>...`, which prints any of them, and eight of the older record keys and `offer`, by
name for every lease.

The scope is spec 52's S7, as the owner-approved ask fold wrote it on main
(`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-52.md@24f8ff1c:79`), and
that blob's AC7. This run's own spec 52 is CLOSED at rev-6 without it.

## 2. Scope (IN)

- **S1** — The columns. `tools/unattended/unattended.sh#read_claims` keeps the seven keys of
  `tools/runtime/beat.py#NODE_BEAT_KEYS` as seven new `CLAIM_ROWS` columns, fields 21 to 27, in that
  tuple's order, `-` where the record holds none. Fields 1 to 20 keep their places. A key the record
  repeats, as `node-hold` and `node-plan` do, keeps every value, joined by `; ` (§8 F3). The comment over
  `read_claims` that counts the fields states the new ones. Observed by AC1, AC4.
- **S2** — The act. `--lease fields <key>...` runs a new function `print_lease_fields` beside
  `tools/unattended/unattended.sh#print_lease_status`. It makes one `read_claims quiet` and prints one
  TAB-separated line per row of `CLAIM_ROWS`: the row's name, then each named key's column in the order
  named. It writes no ref. §4 "What it prints" states each other answer, and §4 "The keys it admits" the
  closed key list. `--claims` keeps its five fields. Observed by AC1, AC2.
- **S3** — The arm. `tools/runtime/beat.py` gains the fixture case `lease-fields` and the plant
  `blind-reader`. `tools/runtime/selftest.py#test_beat` gains the plant's row. §4 "The case" states
  both. Observed by AC1, AC2, AC3.
- **S4** — The verb's reference. `tools/unattended/VERBS.template.md` gains the act after its
  `--lease show` sentence, and `memory/guides/UNATTENDED-VERBS.md` is installed from it by
  `tools/unattended/adopt-unattended.sh`, never by hand. The driver's usage header gains one line after
  the `--lease show` line. Observed by AC5.
- **S5** — The sentences the act makes false. Seven lines under `tools/` and `help/` say that no verb
  prints these keys, or wait on ask TOOL-dPlacedRequest-112. §4 "The sentences to correct" lists them and
  what each says after. No code in those files changes but S3's. Observed by AC6.

## 3. Non-goals (OUT)

- **No `beat.py members`, and no `offer` read in `discover.py`.** They are the act's two readers, and each
  is another spec's item (§8 F4). §4 "The readers" says what each does today.
- No change to the five-field `--claims`, to `--claims --with-key`, to `--lease status` or to
  `--lease show`.
- No `--lease fields` form naming one lease. A caller filters the rows by name.
- No change to `CLAIM_KV_AWK`, which three programs share.
- No edit to any CLOSED spec (P19), and none to `memory/builds/dPlacedRequest/BACKLOG.md`. The header's
  `closes` link is what settles the ask.
- No widening of the 'runtime selftest' guard to the unattended kit. §7 says what that costs.

### Edges

- **consumes-from** external — the lease record and its reader (TOOL-dPlacedRequest-1) and the node beat that writes the seven keys (TOOL-dWellOiledMachine-52), both built at the base
- **hands-off** external — `python beat.py members`, spec 52 S5, which reads `node-capacity`, `node-free-slots`, `node-load` and `beat-utc` through this act
- **hands-off** external — the live `offer` of a claimable row, spec 54 S1, which `discover.py` reads through this act

## 4. Design

### What is built already, and what is not

Read at base ce47cf6a0, 2026-12-19:

- **Built.** `write_claim_beat` renders the seven lines and `write_claim` appends them to a beat's record
  (`tools/unattended/unattended.sh@4aec3c0958f1:3264`).
- **Not built.** `read_claims` keeps two closed key lists, and neither names a `node-` key
  (`tools/unattended/unattended.sh@4aec3c0958f1:2589`). `--lease fields` is refused as an unknown act,
  exit 2.

Two statements of the folded text no longer hold, and this spec corrects them:

- It puts the new columns after field 18, `last-fetch`. Two columns sit there now: field 19, the renewing
  beat's sha, and field 20, its clock offset (`tools/unattended/unattended.sh@4aec3c0958f1:2713`).
  `check_claim_writable` reads field 19 by position (`tools/unattended/unattended.sh@4aec3c0958f1:2879`),
  so the new columns go after field 20.
- `offer` is field 16, not field 17, which is `offer-deadline`.

### The reader

The seven names are one bash constant, `LEASE_NODE_KEYS`, passed to the first `awk` program of
`read_claims` and read again by the act. In that program each record line also goes through `read_kv` into
an array of its own, emptied per line. That is how a repeated key is seen without changing `read_kv`,
which keeps the first value of a key:

```awk
split("", one); read_kv($0, nk, one, 0)
for (k in one) nv[k] = (k in nv) ? nv[k] "; " one[k] : one[k]
```

`nv` is emptied at each record's opening line, as `v` is. The row gains the seven values after its
eighteenth, and the last `awk` program prints them after field 20.

Every other reader of `CLAIM_ROWS` takes its fields by position and leaves the rest to a last variable,
or picks `$n` below 21, so none reads a moved field.

A value is the lease tip's. A `node-` line rides only on a beat, so a lease whose newest commit is
another write reads `-` until the next beat.

### The keys it admits

| Keys | Fields of `CLAIM_ROWS` |
|---|---|
| `lease-utc`, `beat-utc`, `epoch`, `kind`, `renews`, `witness`, `offer`, `offer-deadline`, `last-fetch` | 10 to 18 |
| the seven of `LEASE_NODE_KEYS` | 21 to 27 |

Every other word is refused, `host`, `session` and `keepalive` among them (§8 F2). A key named twice is
printed twice.

### What it prints

| When | Line | Exit |
|---|---|---|
| a lease or legacy claim exists | `<name>` TAB `<value>`..., one per row, `-` where empty | 0 |
| the remote holds none | `lease — none` | 0 |
| `RUN_CLAIMS` is not `on` | `lease — off` | 0 |
| the read does not answer | `lease not written — <why>` | 2 |
| a key outside the list | `lease not written — --lease fields prints no '<key>'; it prints <the list>` | 2 |
| no key, or any option | `lease not written — --lease fields takes <key>... and nothing else` | 2 |

The key check comes first, so a wrong key is refused with claims off too. The name is `--claims`'s first
field, so a caller joins the two outputs on it. The act is dispatched before `run_lease_verb`, as `status`
and `show` are, so it needs no session.

A scratch copy of the driver carrying S1 and S2 was run against a bare remote holding two planted leases.
`--lease fields node-capacity offer` printed `fx`, `6`, `-` and `gy`, `-`, `b/s1`. Two planted `node-hold`
lines came back joined. `host` was refused, exit 2, and `--claims` printed five fields per row. One read
took about 5 s on node a (PINNED 2026-12-19).

### The case

`beat.py fixture --case lease-fields` builds, under the host temp directory, a bare remote and one clone
whose `.unattended.conf` sets `RUN_CLAIMS="on"`. It plants two build leases with `git commit-tree` in the
record shape `tools/runtime/selftest.py#test_facts` already plants:

- `fx`, with a value for each `NODE_BEAT_KEYS` member, `node-capacity: 6` and two `node-hold` lines among
  them, and no `offer`, written `offer: -`;
- `gy`, with no `node-` line and `offer: b/s1`.

It runs the driver through `owner_items.run_driver`. The key list it passes is `NODE_BEAT_KEYS` itself, so
a key added to the beat and not to the driver is refused and the case fails.

The plant `blind-reader` runs the same checks through a scratch copy of the driver whose
`LEASE_NODE_KEYS` reaches the reader's `awk` empty. The copy's `KIT_DIR` line names the real kit, as the
unattended suite's own copies do. Each remote read is about 5 s, so a run is about 30 s (DERIVED), inside
`run_beat`'s 120 s bound. The 'runtime selftest' budget row is marked MEASUREMENT OWED, so the close's
reading covers the case.

### The readers

Main's text of specs 52 and 54 names two readers. Neither reads a field past the fifth at the base:

| Reader | Reads | At the base |
|---|---|---|
| `beat.py members`, spec 52 S5 | `node-capacity`, `node-free-slots`, `node-load` and `beat-utc`, with the tag and verdict from `--claims` | not built: `tools/runtime/beat.py#main` admits `render` and `fixture` only |
| `derive_claimable_set`, spec 54 S1 | `offer` | reads `--claims`'s five fields and writes the constant `tools/runtime/discover.py#NO_OFFER`, `-`, on every row |

### The sentences to correct

| Where | Says after |
|---|---|
| `help/runtime.md`, the `beat.py members` paragraph | `members` is not built; `--lease fields` prints the published values per lease, with one example |
| `help/runtime.md`, "What an offer may do" | `--lease fields offer` prints a lease's offer; the pick does not read it yet, so every row reads `offer -` |
| `tools/runtime/beat.py`, "WHAT IT DOES NOT CHECK" | `members` (S5) is not built; the act it reads is `--lease fields` |
| `tools/runtime/discover.py`, the docstring and the `NO_OFFER` comment | the act prints `offer`, and this module does not read it yet |
| `tools/runtime/pick.py`, step 5 of the docstring | a live row's offer reads `-` until `discover.py` reads it |
| `tools/runtime/selftest.py#test_beat`, the docstring | AC5's stale beat is not armed because `members` is not built |

None of them names TOOL-dPlacedRequest-112 after, since that ask closes with this unit.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `print_lease_fields` | bash function, `tools/unattended/unattended.sh` | `sh.function`, OK |
| `LEASE_NODE_KEYS` | bash constant, `tools/unattended/unattended.sh` | none |
| `--lease fields` | act of the `--lease` verb | none |
| `run_case_lease_fields` | Python function, `tools/runtime/beat.py` | `py.function`, OK |
| `lease-fields`, `blind-reader` | a `--case` and a `--plant` value of `beat.py fixture` | none |

The verdicts are `python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, 2026-12-19.

### Files touched (estimate)

- S1, S2, S4: `tools/unattended/unattended.sh`
- S3, S5: `tools/runtime/beat.py`, `tools/runtime/selftest.py`
- S4: `tools/unattended/VERBS.template.md`, and its installed copy `memory/guides/UNATTENDED-VERBS.md`
- S5: `tools/runtime/discover.py`, `tools/runtime/pick.py`, `help/runtime.md`
- S2, S3, the new functions' render: `memory/map/generated/symbols.json`, re-rendered
  by the codebase map's generator with `--write`

No leg is added, so the rendered leg table does not move. No path here is on the kickoff manifest's
`watch:` line, so its stamp does not move. The unattended kit's README names no act of `--lease`, so it
does not move.

### Alternatives rejected

- **`--claims --fields <key>...`.** Every released card reads `--claims` as five fields, and the settled
  ruling keeps that shape.
- **A change to `read_kv` so it joins repeated keys.** The mailbox reader and the beat walk share it and
  want the first value.
- **The case in the unattended kit's own suite, beside the `--lease show` arm.** README rule 8 waives
  that suite for this landing, so nothing would run it.

## 5. Production-readiness checklist

- security — the act is read-only and its key list is closed. It prints no holder identity. The `node-`
  values were checked against the node profile before they were written.
- perf / scale — one bounded fetch per call, the one `--claims` makes. The reader gains seven short
  columns and one `read_kv` call per record line.
- error / empty / loading states — §4 "What it prints": none, off, unread and refused each have a line,
  and no answer is empty.
- observability — the refusal names the key and prints the list.
- risks — `; ` inside a pool label would read as a join. The profile's labels are the owner's own words,
  and no reader splits the column today.
- testing — the criteria in §6 and the arm in §7.
- migration — N/A — no stored record changes shape, and a record without the keys reads `-`.
- user docs — `help/runtime.md` (S5) and the verb reference (S4).

## 6. Acceptance criteria

- **AC1** — When `python tools/runtime/beat.py fixture --case lease-fields` runs, it exits 0 and prints an
  `ok` line for each of these: `--lease fields node-capacity offer` prints `fx`, `6`, `-` on one
  TAB-separated line and `gy`, `-`, `b/s1` on another; all seven `NODE_BEAT_KEYS` named in one call print
  `fx`'s planted values in order, its two `node-hold` values joined by `; `; and `--claims` prints five
  fields per row.
  Red when: the reader drops a `node-` key or keeps one `node-hold` alone, or `--claims` changes shape.
  cost: about 30 s.
- **AC2** — When the same `--case lease-fields` run goes on, it prints an `ok` line for each of these:
  `--lease fields host` exits 2 naming `host`; `--lease fields` with no key exits 2; with `RUN_CLAIMS`
  set to `off` the act prints `lease — off`, exit 0; with both leases deleted it prints `lease — none`,
  exit 0; and with the remote moved away it exits 2 opening `lease not written — `.
  Red when: an unlisted key is printed, or an unread remote reads as no lease.
- **AC3** — When `python tools/runtime/beat.py fixture --case lease-fields --plant blind-reader` runs, it
  exits 1 and prints a `beat: FAIL · lease-fields` line.
  Red when: the case passes over a reader that keeps no `node-` key.
- **AC4** — When `grep -cF '(ho[NR] == "" ? "-" : ho[NR]), $19' tools/unattended/unattended.sh` runs, it
  prints `1`: the node columns follow field 20, the beat's clock offset. Before this unit it prints `0`.
  Red when: the columns are put after `last-fetch`, which hands `check_claim_writable` a node value as the
  beat's sha.
- **AC5** — When
  `grep -cF -- "--lease fields" tools/unattended/unattended.sh tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md`
  runs, each file's count is above 0, and
  `git diff --no-index --ignore-cr-at-eol --exit-code tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md`
  exits 0.
  Red when: the act is missing from the reference, or the installed copy drifts from its source.
- **AC6** — When `git grep -n "TOOL-dPlacedRequest-112" -- tools help` runs, it prints nothing, and
  `grep -c -- "--lease fields" help/runtime.md` prints `2` or more. Before this unit the first prints
  seven lines.
  Red when: a page or a docstring still says no verb prints these keys.
  figure: seven is PINNED 2026-12-19 at base ce47cf6a0.
- **AC7** — When `python tools/memory-tree/gen_build_index.py --asks TOOL-dPlacedRequest-112 --tsv` runs
  once this spec is CLOSED, its `ask` row's third field reads `CLOSED` and its fourth reads
  `TOOL-dWellOiledMachine-1007`. Today the third reads `OPEN`.
  Red when: the verb lands and the ask that asked for it stays open.

## 7. Gates

`runtime selftest` · `runtime points registry` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `unattended kit gate` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The 'unattended kit gate' leg compares the installed verb reference with its source, S4's pair.

New arm: tools/runtime/beat.py · covers AC1 AC2 AC3 · the `lease-fields` case, red under `--plant blind-reader`, a driver copy whose reader is handed no `node-` key · none
New arm: tools/runtime/selftest.py · covers AC3 · `test_beat`'s row for that plant, red while the case passes under it · none

What these gates do not check:

- The 'runtime selftest' guard holds no path of the unattended kit, so a later edit to `read_claims` alone
  does not run the case. The unattended kit's own suites are waived for this landing (README rule 8).
- Nothing grades the order of fields 19 and 20 but AC4's one reading.

## 8. Open questions

- **F1 — Through which surface are a lease's `node-` keys read?** Spec 52 §8 F3, carried as settled.
  (a) The reader's columns and a read-only verb. (b) `beat.py` parses each lease commit itself. (c) No
  `members` read.
  RESOLVED (owner, 2026-10-29): (a). The ask fold of 2026-12-04 then moved the building from dPlacedRequest
  to this build. The fold calls the ask never filed. This run had filed it as TOOL-dPlacedRequest-112, so
  this unit closes it.
- **F2 — Which record keys does the act admit?** The folded S7 admits "the record keys past the five
  fields `--claims` prints", and its AC7 refuses `host`, which is one of them.
  (a) Those keys less the three that identify the holder, `session`, `keepalive` and `host`: the sixteen
  of §4. (b) All of them, `host` too, which fails the folded AC7, so veto 1 discards it. (c) Only what the
  two readers need: `offer`, `beat-utc` and the seven.
  RESOLVED (agent, 2026-12-19, delegated): (a), which meets both sentences. `--lease status` already
  prints the session of one lease. widens: none · relaxes: none
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — What does a repeated key print?** A beat writes one `node-hold` line per held pool and one
  `node-plan` line per harness, and the folded text does not say what the column holds.
  (a) Every value, joined by `; `. (b) The first, as `read_kv` keeps it, which drops the second harness's
  plan and says nothing.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Does this unit also build the act's two readers?** (a) No: the act, its docs and its arm, the
  readers handed off by name. (b) Yes: `beat.py members` and the `offer` read in `discover.py`. Under (b)
  the act has a caller on the day it lands, and the owner's fold expected `members` in the same pass. But
  this unit's brief holds it to S7 and AC7 and rules out any other folded item, the non-goal §3 carries,
  so veto 1 discards (b). No roster unit holds either reader, which the main loop should know.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief
  2026-12-19-prompt-TOOL-dWellOiledMachine-1007-adopt-brief: spec 52 S7 and AC7 at blob 24f8ff1c.

## 10. Reuse audit

The seam extended is the one lease reader, `read_claims`. The scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md` names it the only parser of the lease record,
and it still is at the base. The act copies the shape of `print_lease_status` and `print_lease_witness`
and their dispatch before `run_lease_verb`. The record lines are split by the shared `read_kv`. The case
extends `CASE_RUNS`, `PLANTS` and `set_plant` in `tools/runtime/beat.py`, plants a lease the way
`test_facts` does, and runs the driver through `owner_items.run_driver`.

The recall query's first hit is ask TOOL-dPlacedRequest-112, whose acceptance AC1 meets. Its other hits are
the two specs and the ask fold's own row. None names a verb that prints lease fields by name.

Recall terms used: `python tools/memory-recall/query.py "which verb prints a lease record's node beat keys and offer by name" --terms "lease fields CLAIM_ROWS read_claims node-capacity node-free-slots offer members print_lease_status read_kv last-fetch claims five fields"`
