# TOOL-dWellOiledMachine-1012 — the two readers of `--lease fields`: `beat.py members` prints one line per live node, and discovery reads a released lease's `offer`

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base 0fa8c8abffedf9fbe8ac6a5a88c5bcc81630cbc6 · streams tooling · order 101 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1012-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1012-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1012-deviation-1649.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1012-deviation-1649.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1012-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1012-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Unit TOOL-dWellOiledMachine-1007 builds `unattended.sh --lease fields <key>...`, which prints a lease's
node keys and its `offer` by name. Two approved readers wait on that act and neither exists. This unit
builds both: `python beat.py members`, which lists the nodes whose beats are live, and the `offer` of a
claimable row in `tools/runtime/discover.py`, which today is the constant `-`.

The scope is spec 52's S5 and AC5, and spec 54's S1 where it reads `offer`, as the ask fold wrote them on
main (`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-52.md@24f8ff1c:70` and
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md@b945c9e7:40`). This
run's own specs 52 and 54 are CLOSED without them.

## 2. Scope (IN)

- **S1** — The shared reads, in `tools/runtime/discover.py`. `read_claim_lines(repo)` returns each
  `--claims` row as its five fields, and refuses claims off as `read_claim_rows` does today.
  `read_lease_fields(repo, *keys)` returns `{lease name: [each key's value]}` from one
  `--lease fields <key>...`. Both run through `run_sibling_verb`, whose refusal now names the driver's
  last line that is not an `unattended: NOTE` line (§4 "The refusal text"). Observed by AC1, AC2.
- **S2** — The offer. `read_claim_rows` calls `read_claim_lines`, and reads `offer` through
  `read_lease_fields` when some row's verdict is `released`. Each lease it returns carries its offer as a
  fourth value, and `derive_claimable_set` puts that value on the row. A row whose unit holds no lease
  carries `NO_OFFER`, `-`, and that is all the constant now says. Observed by AC4, AC5.
- **S3** — Membership, `python beat.py members [--repo <root>]`, the root defaulting to the working
  directory. It prints one line per fleet tag holding a lease the lease reader judges `live` whose record
  carries a node beat. §4 "What `members` prints" states the line and every other answer.
  Observed by AC1, AC2, AC3.
- **S4** — The arms. `tools/runtime/beat.py` gains the fixture case `members` and the plant
  `count-stale`. `tools/runtime/selftest.py#test_beat` gains the plant's row, and its bound on one fixture
  run goes from 120 s to 300 s. `tools/runtime/pick.py` gains the fixture case `offer`, the plant
  `no-offer` and `fixture --case offer`, which runs that case alone. §4 "The cases" states each.
  Observed by AC1, AC2, AC3, AC4, AC5.
- **S5** — The sentences the two reads make false, in `help/runtime.md` and in four docstrings. §4 "The
  sentences to correct" lists them. Observed by AC6.

## 3. Non-goals (OUT)

- No second parser of the lease record. Neither reader opens a lease commit or a lease ref.
- No change to `--lease fields`, to `--claims` or to any other code of the unattended kit. Unit 1007 owns
  the act.
- No change to how the pick uses an offer. `tools/runtime/pick.py#derive_pick` step 5 stands as built.
- No judgment of an offer's deadline in discovery (§8 F1).
- Choosing work from the members' free slots or load. `members` prints, and nothing reads it.
- No stored membership, and no member for a node that holds no live lease in this project.
- No edit to any CLOSED spec (P19).

### Edges

- **consumes-from** external — the act `--lease fields <key>...` and the node columns behind it, which TOOL-dWellOiledMachine-1007 builds one order earlier; without it both reads are refused. That spec names these two readers as its two external hand-offs.
- **consumes-from** external — the node beat and the pick, both built at the base by TOOL-dWellOiledMachine-52 and TOOL-dWellOiledMachine-54

## 4. Design

### What stands at the base

Read at base 0fa8c8abf, 2026-12-19:

| Reader | What it reads now | What it reads after |
|---|---|---|
| `beat.py members` | not built: `tools/runtime/beat.py#main` admits `render` and `fixture` only | `--claims` for the tag and the verdict, `--lease fields` for four values |
| `tools/runtime/discover.py#derive_claimable_set` | `--claims`, and `tools/runtime/discover.py#NO_OFFER` on every row | `--claims`, and `--lease fields offer` when a lease reads `released` |

### The offer in discovery

An offer lives only on a `released` record. `tools/unattended/unattended.sh#write_lease_offer` is the one
writer that sets the key, it writes the status `released`, and every other write puts `-` there. So
`read_claim_rows` makes its second read only when some verdict is `released`, and a tick over a project
with no released lease costs what it costs today.

What each row prints:

| Row | `offer` |
|---|---|
| `fresh`: the unit holds no lease | `-`, the constant |
| `released` with no offer | `-`, as the record holds it |
| `released` by `--lease offer` | the record's target, `<fleet tag>` or `<fleet tag>/<session>` |
| `expired` | `-`, since a `live` record carries no offer |

Which reader of a row moves: `tools/runtime/pick.py#derive_pick` step 5 now sees a real target and moves
that row to the front on the node it names. `tools/runtime/pick.py#run_pick_next` prints the value it is
given. `tools/unattended/resume-tick.sh#run_pick` reads a row's name and class alone, so it does not move.
No other file calls `derive_claimable_set`.

The two reads are two fetches, so a lease can change between them. A name the second read does not hold
reads `-`. The claim is still a compare-and-swap, so a torn pair can only reorder a list.

### What `members` prints

`members` reads `node-capacity`, `node-free-slots`, `node-load` and `beat-utc` through
`read_lease_fields`, and joins them to the `--claims` rows on the lease's name. A row counts when its
verdict is `live` and one of the first three values is not `-`. A tag holding several such leases prints
once, from the row with the newest `beat-utc`. Those stamps come from one node's clock, so they compare.
Lines are sorted by tag.

| When | Line | Exit |
|---|---|---|
| a live lease carries a node beat | `<tag> · capacity <n> · free <m> · load <x> · beat <utc>`, one per tag | 0 |
| leases were read and none carries one | `beat — no live node beat` | 0 |
| `RUN_CLAIMS` is off | `beat — members not read · RUN_CLAIMS is off, so no lease is read and none is taken` | 2 |
| either verb is refused or the remote does not answer | `beat — members not read · <the verb, its exit and its last line>` | 2 |

A node whose beats went stale reads `stale`, so it is no member. An unread fleet and an empty one differ in
both the line and the exit.

`members` imports `discover` inside its own function. `render` runs at every beat and must not load the
loop and roles readers that module brings.

### The refusal text

`run_sibling_verb` quotes the last line of the driver's output. Where the project declares no
`RESUME_STALE_BOUND`, that line is an `unattended: NOTE` about the bound, and the reason is lost. A probe
over a moved remote printed the NOTE and not check 109. The function now passes over lines that open
`unattended: NOTE`, as the pick fixture's own `run_driver` already does.

### The probe

A scratch clone carrying unit 1007's S1 and S2 as its spec states them, and S1 to S3 of this one, was run
against two bare remotes (PINNED 2026-12-19, node a):

- Four planted leases, one live with a node beat, an older one of the same tag, one stale and one live with
  no node line, gave one line: `a · capacity 6 · free 2 · load 0.25 · beat <utc>`. It took 9 to 11 s.
- With claims off, the remote moved and the leases deleted, the other three answers printed as tabled.
- In the pick fixture's world, `--lease offer unit fxPick TOOL-fxPick-2 --to b` turned that unit's line
  from `fresh · offer -` into `released · offer b`. One `next` took 71 to 79 s.

### The cases

`beat.py fixture --case members` builds its remote and clone as unit 1007's `lease-fields` case does, the
building code moved into one function both cases call. It plants the probe's four leases. The stale one is
planted as `tools/runtime/selftest.py#test_facts` plants its own: a change-feed line that first sights the
beat 25 hours ago, past the 24-hour default of `leases.expiry-hours`. It then runs `members` five times:
over the four leases, with claims off, with `MEMBER_KEYS` naming `host`, which the act refuses, with the
remote moved away, and with every lease deleted. It runs in about 40 s (DERIVED from the probe).

The plant `count-stale` hands `derive_member_rows` every row as `live`, so the stale tag is printed.

`pick.py fixture --case offer` builds its own `World`. Node `na` acquires the build lease of `fxPick`,
which the `driver-only` rule asks of an offerer, and offers unit `TOOL-fxPick-2` to `b`. Node `nb` then
runs `next`. The plain `fixture` runs this case after the others, in its own world, so the tick in the AC1
case still claims the row it expects. The plant `no-offer` makes `read_lease_fields` return nothing.

### The sentences to correct

Unit 1007 rewrites each of these first. This table says what each states after this unit.

| Where | Says after |
|---|---|
| `help/runtime.md`, the `beat.py members` paragraph | the command, one example line, and the three answers that are not a list |
| `help/runtime.md`, "What an offer may do" | a released row prints its lease's offer, with the example `released · offer b`; a row offered to another node stays listed, and the claim is refused `offered` |
| `tools/runtime/beat.py`, the usage block and "WHAT IT DOES NOT CHECK" | `members` is in the usage; the list names a node with no live lease here, and a lease that changed hands between the two reads |
| `tools/runtime/discover.py`, the docstrings and the `NO_OFFER` comment | `offer` is read for a released lease and is `-` on every other row |
| `tools/runtime/pick.py`, step 5 and the usage block | the offer is the lease's own; `fixture --case offer` |
| `tools/runtime/selftest.py#test_beat`, the docstring | the stale beat is armed |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `read_claim_lines`, `read_lease_fields` | Python functions, `tools/runtime/discover.py` | `py.function`, OK |
| `derive_member_rows`, `run_members`, `run_case_members` | Python functions, `tools/runtime/beat.py` | `py.function`, OK |
| `MEMBER_KEYS` | Python constant, `tools/runtime/beat.py` | none |
| `run_offer_case` | Python function, `tools/runtime/pick.py` | `py.function`, OK |
| `members` | a verb and a `--case` value of `beat.py` | none |
| `count-stale`, `no-offer`, `offer` | two `--plant` values and a `--case` value | none |

The verdicts are `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, 2026-12-19.

### Files touched (estimate)

- S1, S2, S5: `tools/runtime/discover.py`
- S3, S4, S5: `tools/runtime/beat.py`
- S4, S5: `tools/runtime/pick.py`, `tools/runtime/selftest.py`
- S5: `help/runtime.md`
- the new functions' render: `memory/map/generated/symbols.json`, by the codebase map's generator with
  `--write`

No leg is added, so the rendered leg table does not move. No path here is on the kickoff manifest's
`watch:` line, so its stamp does not move. The runtime kit's README names neither the node beat nor what
discovery reads, so it does not move. Units 1000 to 1008 write some of these files first, and unit 1007
writes all of them.

### Alternatives rejected

- **The shared reads in a new module.** `discover.py` already runs the same driver verb and refuses the
  same two answers, so a module for two short functions would split one reader.
- **`members` over `owner_items.run_driver`.** It returns the output with the exit and refuses nothing, so
  `beat.py` would hold a second copy of the claims-off and refused branches.
- **The second read on every tick.** It costs a fetch of about 5 s per tick and can only return `-`.

## 5. Production-readiness checklist

- security — both readers are read-only. `members` prints a fleet tag and four values, which the beat's
  writer checked against the node profile before writing. No session, host or build name is printed.
- perf / scale — `members` makes two bounded fetches, about 10 s. Discovery makes one more fetch, only
  while a lease reads `released`. Each is bounded by `VERB_BOUND`, 600 s.
- error / empty / loading states — §4 "What `members` prints". A refused second read in discovery is
  `pick — refused · claims · <why>`, exit 2, the line a refused `--claims` prints today.
- observability — the refusal names the verb, its exit and its reason, and the pick prints each offer.
- risks — a lease taken over between the two reads of `members` can print the old tag with the new
  holder's values. The next run corrects it, nothing stores the line, and the docstring says so.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — nothing stored changes shape, and a lease with no node line is simply not listed.
- user docs — `help/runtime.md` (S5).

## 6. Acceptance criteria

- **AC1** — When `python tools/runtime/beat.py fixture --case members` runs, it exits 0 and prints an `ok`
  line for this: over the four planted leases `members` exits 0 and prints exactly one line, which opens
  `a · capacity 6 · free 2 · load 0.25 · beat `. The older lease of tag `a`, the stale tag `b` and the tag
  `c` with no node line print nothing.
  Red when: the stale node is printed, the live one is missing, or one tag prints twice.
  cost: about 40 s.
- **AC2** — When the same `--case members` run goes on, it prints an `ok` line for each of these: with
  `RUN_CLAIMS` set to `off` `members` exits 2 opening `beat — members not read · RUN_CLAIMS is off`; with
  `MEMBER_KEYS` naming `host` it exits 2 and its line names `host`; with the remote moved away it exits 2
  and its line holds `the remote did not answer`; with every lease deleted it prints
  `beat — no live node beat`, exit 0.
  Red when: a refused or unanswered verb reads as an empty fleet, or the reason printed is the driver's
  NOTE.
- **AC3** — When `python tools/runtime/beat.py fixture --case members --plant count-stale` runs, it exits 1
  and prints a `beat: FAIL · members` line.
  Red when: the case passes while a stale beat is counted.
- **AC4** — When `python tools/runtime/pick.py fixture --case offer` runs, it exits 0 and prints a
  `PASS offer` line: after `na` offers `fxPick`'s second unit to `b`, the lines `next` prints in `nb` hold
  `pick — fxPick/TOOL-fxPick-2 · released · offer b`, and every `fresh` line ends `offer -`.
  Red when: an offered row still prints the constant, or a unit with no lease prints an offer.
  cost: about two minutes.
- **AC5** — When `python tools/runtime/pick.py fixture --case offer --plant no-offer` runs, it exits 1 and
  prints a `FAIL offer` line.
  Red when: the case passes over a discovery that reads no offer.
  cost: about two minutes.
- **AC6** — When `grep -cF "· capacity 6 · free 2 · load 0.25 · beat " help/runtime.md` and
  `grep -cF "released · offer b" help/runtime.md` run, each prints `1` or more, and
  `grep -cF "every row reads" help/runtime.md` prints `0`. At the base they print `0`, `0` and `1`.
  Red when: the page still says no offer is read, or shows no `members` line.
  figure: the base counts are PINNED 2026-12-19 at 0fa8c8abf.

## 7. Gates

`runtime selftest` · `runtime points registry` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/runtime/beat.py · covers AC1 AC2 AC3 · the `members` case, red under `--plant count-stale`, a stale lease handed on as live · none
New arm: tools/runtime/selftest.py · covers AC3 · `test_beat`'s row for that plant, red while the case passes under it · none
New arm: tools/runtime/pick.py · covers AC4 AC5 · the `offer` case, red under `--plant no-offer`, a lease-fields read that returns nothing · none

What these gates do not check:

- No leg runs `pick.py fixture`, at the base or after. Its arms are observed by the direct runs of AC4 and
  AC5, as unit 54's were.
- The 'runtime selftest' guard holds no path of the unattended kit, so a later edit to the act alone does
  not run the `members` case.

## 8. Open questions

- **F1 — What does discovery do with a row offered to another node while that offer is open?** Main's S1
  names a unit "with no live, held or offered lease", and its S3 says an offer "only reorders". The two
  agree only if an offered row is listed.
  (a) Keep the row and print its offer. The acquisition refuses it `offered`, and the tick tries the next
  row, as spec 54 S1 at rev-8 says. (b) Leave the row out on every node but the one named, until the window
  passes. Discovery would then judge `offer-deadline` against the tip's first sighting, which
  `tools/unattended/unattended.sh#check_claim_writable` already judges, and neither verb prints that
  sighting. That is a second judge of one fact.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Is a live lease whose record holds no node value a member?** A `node-` line rides only on a beat,
  so a lease just acquired reads `-` until its first beat, and a node with no profile reads `-` always.
  (a) No line. S5 lists a tag "whose lease record carries a node beat", and a record of dashes cannot be
  told from one with no node line. (b) A line of dashes, which names a node and says nothing of it, and
  which S5's text does not admit.
  RESOLVED (agent, 2026-12-19, delegated): (a). The empty answer reads `no live node beat` and not "no
  node", so it stays true of such a fleet. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief
  2026-12-19-prompt-TOOL-dWellOiledMachine-1012-adopt-brief: spec 52 S5 and AC5 at blob 24f8ff1c, and spec
  54 S1's `offer` at blob b945c9e7.

## 10. Reuse audit

The seams extended are `tools/runtime/discover.py#run_sibling_verb`, the bounded run of a sibling kit's verb,
and `read_claim_rows`, the one Python reader of `--claims`, which the second reader now shares. The scout
record `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md` names `read_claims` as the only parser of
the lease record, and both readers stay behind its verbs. The `members` case extends `CASE_RUNS`, `PLANTS`
and `set_plant` in `tools/runtime/beat.py`. The `offer` case extends `World` and `PLANTS` in
`tools/runtime/pick.py`.

The recall query's first hits are ask TOOL-dPlacedRequest-112, which unit 1007 closes, and unit 1007's own
spec. Neither names a second `members` or a second discovery. The one open ask that
matches these paths, TOOL-aProbedUnit-17, targets `tools/` whole and concerns neither reader.

Recall terms used: `python tools/memory-recall/query.py "how does beat.py print fleet members from live lease beats and how does discovery read a live lease's offer" --terms "members node beat lease fields offer discover NO_OFFER derive_claimable_set read_claims stale verdict fleet tag pick DiscoverRefused"`
