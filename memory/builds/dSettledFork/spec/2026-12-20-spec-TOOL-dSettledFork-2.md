# TOOL-dSettledFork-2 — the contract names the few things that wait for the owner, and a decision hand-off needs one of them

**Status:** CLOSED · rev-3 · 2026-12-20 · node d · Tier-2 · base 21816741 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md](../build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-build-TOOL-dSettledFork-2-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dSettledFork-2-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dSettledFork-2-deviation-4.md](../build/2026-12-20-build-TOOL-dSettledFork-2-deviation-4.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-2-deviation-5.md](../build/2026-12-20-build-TOOL-dSettledFork-2-deviation-5.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-2-deviation-6.md](../build/2026-12-20-build-TOOL-dSettledFork-2-deviation-6.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-2-deviation-7.md](../build/2026-12-20-build-TOOL-dSettledFork-2-deviation-7.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-2-red-fix-3.md](../build/2026-12-20-build-TOOL-dSettledFork-2-red-fix-3.md) | red-fix | — |
| [2026-12-20-build-TOOL-dSettledFork-2-red-fix-4.md](../build/2026-12-20-build-TOOL-dSettledFork-2-red-fix-4.md) | red-fix | — |
| [2026-12-20-build-TOOL-dSettledFork-2-widen-5.md](../build/2026-12-20-build-TOOL-dSettledFork-2-widen-5.md) | widen | — |
| [2026-12-20-build-TOOL-dSettledFork-2-widen-6.md](../build/2026-12-20-build-TOOL-dSettledFork-2-widen-6.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-2-red-fix-15.md](../build/2026-12-21-build-TOOL-dSettledFork-2-red-fix-15.md) | red-fix | — |
| [2026-12-20-prompt-TOOL-dSettledFork-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-prompt-TOOL-dSettledFork-2-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-2-spec-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-2-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-2-fold.md) | research | — |
| [2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md](../reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md) | diff-review | TOOL-dSettledFork-1 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |

<!-- /gen:spec-records -->

## 1. Goal

The contract states one closed list of what a run still leaves to the owner, and says that every other
fork is the run's to pick, record and land. The driver then refuses a decision hand-off where nothing on
that list stands open, so a run can no longer stop on a question it already settled.

## 2. Scope (IN)

- **S1** — `tools/unattended/PROTOCOL.template.md` gains a last section, "What still waits for the owner",
  with the text §4 gives, and its passages that park agree with it: the parked DECISION of "The run-state
  file", the absent-owner default, the adoption rule's three dispositions and the interactive exits.
  Observed by AC1, AC5 and AC6.
- **S2** — The room for S1 is made by the cuts §4 names. No cap row is raised. Observed by AC7.
- **S3** — `tools/unattended/STOPS.template.md`: the hand-off codes paragraph, what `--handoff` adds to the
  refusals, and the close-decision table, each in the shape §4 gives. Observed by AC5 and AC8.
- **S4** — `tools/unattended/unattended.sh#run_handoff` admits `owner-decision` only where a decision row
  stands open, read by a new function `check_open_decision`, and its check 91 says what to do otherwise.
  Observed by AC2 and AC3.
- **S5** — `tools/loop/position.py <slug> --open-decisions` prints the open rows `read_open_decisions`
  answers, so the driver and the position engine read "open" through one reader. Observed by AC3 and AC4.
- **S6** — The mandated-ask hold of `asks-disposed` is graded by a new function `check_hold_decision`: a
  withheld row naming the ask admits the hold, a legacy row's veto text still does, and a picked row never
  does. Observed by AC9.
- **S7** — The carry-forward term's message stops sending a partial build to a hand-off and names the pick
  instead, and the driver's comments that make the same claim agree. Observed by AC10.
- **S8** — `tools/unattended/ASKS.template.md`, `tools/unattended/SKILL.template.md`,
  `tools/unattended/VERBS.template.md`, `tools/unattended/README.md` and the question deny of
  `tools/unattended/gate-guard.js` say the same, each pointing at S1's heading. Observed by AC1, AC5, AC7 and
  AC11.
- **S9** — `tools/memory-tree/BUILD-METHOD.template.md`: the fork rule, the parking paragraph, the wrap-up's
  table and the unattended deltas agree, and `tools/memory-tree/README.md` with them. Observed by AC5, AC7 and
  AC12.
- **S10** — `help/loop.md`, beside "An owner decision and its answer", and the `HOLD` recipe of
  `help/spec-audit.md` say for a user what still waits and point at the list. Observed by AC13.

## 3. Non-goals (OUT)

- The `--park` flags, the row's tails, the class set in code, the position engine's answer, the `pick —`
  lines of `--status` and `--landed`, and the park commands the driver's recipes and the hook's question deny
  print are `TOOL-dSettledFork-1`'s. This unit reads them.
- The held leg of a red fix, its messages in `check_red_fixes_seen` and `help/red-fix-lane.md`, whose
  hand-off sentence goes with it, are `TOOL-dSettledFork-4`'s.
- The suite-grant arm of `gate-guard.js` and the typed refusal of slow suites are `TOOL-dSettledFork-5`'s.
- `run.on-owner-question`, `flow.on-exhausted` and `review.spec-audit.chain-ceiling` keep their meaning and
  defaults.
- A decision row written before this build keeps its reading: with neither tail it is open until answered.
- `--abort`, the halt codes and the "ACCEPTANCE or GATES unfillable" exit are unchanged.
- Two pages outside this build's reach still tell a run to park and are named, not edited:
  `skills/session-kickoff/RESUME.md`, whose `ask-owner` act parks the item under a mandate, and the act line
  of the same name in `skills/session-kickoff/manifest-check.sh`. A kickoff unit owes both the new flags.
- No edit under `tools/roles/`, `tools/playbook/`, `tools/gate-lint/`, `tools/run-gates/` or `.githooks/`.

### Edges

- **consumes-from** `TOOL-dSettledFork-1` — the two tails, the closed class set, the refusal of a bare `--park`,
  and `read_open_decisions` reading the tail. Without it a picked row reads open and check 91 refuses nothing.

## 4. Design

### Where the code was read

Every citation was read at BASE `21816741`.

| Fact | Where |
|---|---|
| The hand-off asks only that some decision row exists | `tools/unattended/unattended.sh#run_handoff` |
| The position engine lists a decision row open unless its newest disposition record reads `answered` | `tools/loop/position.py#read_open_decisions` |
| One runner reaches any loop kit script and keeps its output and exit | `tools/unattended/unattended.sh#run_loop_verb` |
| The mandated-ask hold reads the first decision row naming the ask and greps `veto 2` or `veto 3` over it | `tools/unattended/unattended.sh@c66e403d:16710` |
| The carry-forward term's hand-off message | `tools/unattended/unattended.sh@c66e403d:9168` |
| The question deny names no list of what waits | `tools/unattended/gate-guard.js#renderAskDeny` |
| The terms on which a run may raise a size row | `tools/template-size-limits.txt`, "WHEN A RUN MAY RAISE A ROW" |
| The size switch warns and does not refuse here | `.governance/policy.toml`, `budgets.enforce` |

### The protocol's list (S1)

The section is the protocol's last, numbered after "The kickoff engine's interactive exits", so no cited
section number moves. Its text:

```markdown
## 14. What still waits for the owner

**Under a mandate a run never asks, and stops for nothing this list does not name.** Every other fork
is the run's: it picks the most beneficial resolution, records it with `--park --pick` and its reason,
goes on to land, and lists every pick in the wrap-up. The list is CLOSED: a decision waits only where
resolving it needs one of these acts, its row naming the class with `--withheld <class>`.

| Class | What waits |
|---|---|
| `owner-refusal` | an act the owner typed a refusal of; the refusal outranks any pick |
| `safety` | weakening a check, hook or gate that grades this run, bypassing one, or widening a security surface |
| `permission` | an access, a credential or an approval only the owner can give |
| `spending` | money, or a paid resource |
| `others-work` | deleting or overwriting work this run did not make |

A sixth class, `policy`, is written by the driver alone, where the owner's own key
`run.on-owner-question` or `flow.on-exhausted` says the owner decides.

An open row that holds a unit never ends the build in a hand-off: the run defers that unit against an
ask it files, by `--rescope --act defer`, and lands the rest. It hands off under `owner-decision` only
where the landing itself needs the withheld act, or a `policy` row holds the whole build. No pick
admits a bypass of the pre-push hook. The owner overrules a pick with a disposition record of its tag.
```

### The protocol's other passages and the cuts that pay for it (S1, S2)

| Passage | Becomes |
|---|---|
| "The run-state file", the parked DECISION | "the question, its reason, and the run's own pick or the class that withholds it (§14)" |
| The absent-owner default, the resumed session's sentence | "A question outside §14's list is picked, recorded and passed, never left for the owner." |
| The adoption rule, its opening paragraph | one sentence: under a mandate a strictly beneficial discovery is adopted when found, because one filed as a question for an absent reader is discarded |
| The adoption rule, "Trips a veto → PARK" to the end of that paragraph | "Trips a veto → an ask filed the same way, the veto named in it, and the run goes on." The sentence on veto 2 goes, since the method's fork rule holds it |
| The adoption rule, "What this does NOT license" | keeps its first sentence, then: a refactor nobody measured is taste and not a discovery, and a run that cannot state the measurement files an ask |
| The adoption rule, "THERE IS NO MACHINE HALF" | two sentences: nothing observes a discovery a run did not record; an adopted one leaves a `--rescope` row, a spec and a unit, a declined one a filed ask |
| Interactive exit, no manifest | "do NOT scaffold; proceed generically, recorded as the run's pick" |
| Interactive exit, a field that cannot be derived | "pick the most conservative reading, record it with its reason and proceed"; its ABORT clause stays |
| "The Definition of Done", the paragraph on `authorization-reachable` | one sentence pointing at §1's reason, then the `gates-green` sentence unchanged |
| "The default directive set", the sentence on the rejected conf key | cut; the driver's comment beside `DIRECTIVES_CORE` holds it |

A draft of this table and the section measured 68276 bytes against the row's 68374 (both PINNED, 2026-12-20,
node d, CR-stripped). The section's last paragraph was reworded after that draft, and the bytes it adds are
fewer than the room between the two. The render at BASE measures 68499
(PINNED, 2026-12-20, node d), already over the row, and passes because the switch warns.

### The stop contract (S3)

- **The codes.** `owner-decision` says an open decision row stands, withheld or legacy, and that the landing
  itself needs the act it withholds, or that the row is a `policy` one holding the whole build. A fork the
  run may pick is no hand-off: it is picked and the run lands. Nor is a held unit: it is deferred against an
  ask the run files, and the run lands the rest.
- **What `--handoff` adds.** The bullet "A parked decision, under `owner-decision`" becomes "An OPEN decision,
  under `owner-decision`": a row withheld or legacy that no disposition record answers, or a pick the owner
  overruled. A record whose every decision row is picked or answered is refused, and the refusal tells the
  run to land. The attribution bullet's last sentence becomes "An OWN red is the run's to fix".
- **The table.** Its rows at BASE keep their first cell. The changed and the new ones are below.
- **The rest.** The three HAND OFF `owner-landing` rows and the `no act` row stay. The closing sentence
  becomes: "A kind this table does not list is the run's own pick: PICK AND LAND." ABORT stays reserved for
  work that must not land as it stands, which is also the end of a partial build no pick makes the term
  meet. The note above the table gains: superseded by `TOOL-dSettledFork-2`, on the owner's words of
  2026-12-20, wherever it handed a decision to the owner. The carry-forward list's last item ends by
  pointing at the table's first row in place of the hand-off.

| Decision kind | Exit | Record |
|---|---|---|
| land a partial build | LAND, when `build-complete`'s carry-forward term meets; otherwise PICK AND LAND: build the unit the term names, retire it, or defer its consumer with it, until the term meets | the `rescope` row of the act, and the decision row with its pick |
| move a shrink-only pin | none owed over the run's own range, as at BASE; where the run's own diff must move one, PICK AND LAND a fix that needs no move, or the move where the pin's file lets a run make it; a move that only weakens the check is `safety` | the decision row |
| choose a fix where every option touches a carrier | PICK AND LAND; the method's veto 2 ranks the option last and never out | the decision row with its pick |
| a question the default branch already answered | observe the advertised tip first and take the exit the answer selects; unanswered, PICK AND LAND | the decision row with its pick |
| an act in a withheld class | LAND the rest with the row open, a unit it holds first deferred against an ask the run files, by `--rescope --act defer`; HAND OFF `owner-decision` only where the landing itself needs the act, or a `policy` row holds the whole build | the decision row ending in its class, and the `rescope` row of each unit deferred |

### The open-decision reader (S4, S5)

`position.py` gains the flag `--open-decisions`, taken with a slug and nothing else, and a function
`render_open_decisions(root, slug)` that reads the run-state file of the working tree, as `derive_position`
does, calls `read_open_decisions` in the shape `TOOL-dSettledFork-1` leaves it, and answers the lines. No
position is derived, so a stale remote or an unread hand-over changes nothing. It prints one line per open
row, then one closing line:

```
open — <item> · withheld <class>|legacy|overruled · answer <tag>
loop: open decisions · <n>
```

It exits 0 for any `<n>`. A build with no run-state file, or one that does not read, prints `loop: open
decisions · unread · <why>` and exits 2.

In the driver, `check_open_decision <slug> <run-state file>` returns 0 where an open row stands, else 1 with
the reason in `_od_note`:

1. No `decision` row at all: 1, "the record holds no decision row".
2. `run_loop_verb position.py "$slug" --open-decisions` answers with exit 0 and the closing line: 0 where
   `<n>` is not zero, else 1, "every decision row is picked or answered".
3. The loop kit does not resolve, or the verb answers anything else: the rows' tails alone are read, after
   one NOTE line on stderr saying that no disposition record was read. A row whose last tail token is not
   ` · pick ` is open.

`run_handoff` calls it where its grep stands today. Check 91 keeps its number, its one call site and its
place before any write, because the driver's count of `fail` sites is at its ceiling
(`TOOL-dSettledFork-1` §4):

```
--handoff --code owner-decision hands the owner a decision that is still open, withheld or legacy, and
this record holds none, so there is nothing for an owner to decide: pick the fork, record it with --park
--pick, and go on to land; what still waits for the owner is the protocol's section of that name: <why>
```

The exhaustion row of `park-for-owner` ends ` · withheld policy`, so that hand-off passes unchanged.

### The mandated-ask hold (S6)

`check_hold_decision <every decision row> <ask id>` takes every decision row of the record and the ask id,
calls `id_rows` inside to find the rows naming the ask, and returns 0 at the first of those, in file order,
that may hold a READY ask. It reads every row, not the matched ones alone, because the pick that settles a
legacy row need not name the ask where the legacy row names it in its reason alone:

- a row with the withheld tail, of any class, admits it;
- a row with a pick tail never does, whatever veto its text names;
- a row with neither tail admits it where its reason names `veto 2` or `veto 3`, unless a later picked row
  has the same whole item text, which settles it by `TOOL-dSettledFork-1`'s rule.

The F3 test calls it instead of its grep, and its message says no decision "names the withheld class that
stopped it, or, on a row written before picks, the M3 veto". `_ad_dec` stays as it is for the two other
readers, the `stale:` write-off and the scope term: each asks that the decision was recorded, and a pick is
a record the wrap-up shows. The asks guide states this, and four more edits follow from it:

- a stale or duplicate ask's park is a `--pick` row, and so is the record of a reopened ask, written with
  `--park --pick`;
- an ask not ready is held on the filed owner-call ask by
  `--park --item <id> --pick "hold it on <own>" --reason "not ready: <rules>"`, and the run goes on; the
  guide's fourth heading, "Owner-call parking" at BASE, reads "The owner-call hold";
- the "Parked" discovery becomes "Withheld", a `--withheld` row beside the same ask rows, and one that only
  trips a veto is "Declined".

### The carry-forward message (S7)

The term's message on a CLOSED unit that consumes from a DEFERRED one ends "so build or retire the open half,
or defer its consumer with it, recorded with --park --pick" in place of the hand-off. The comments above
`check_handoff_bar` and the carry-forward term lose the same claim.

### The Skill, the verbs guide, the README and the hook (S8)

- **Skill.** The fenced `--park` line takes `--pick "<resolution>"|--withheld <class>`. "Hand it off" opens:
  every fork outside the protocol's "What still waits for the owner" is yours to pick and list in the
  wrap-up; sound work whose landing is the owner's, or itself waits on that list, is handed off. The
  no-override paragraph keeps its two names and drops its reasons, pointing at protocol §1, which pays for
  both.
- **Verbs guide.** The `--park` entry says the verb records the run's own pick or the class that withholds
  it, and that an open row holding a unit never ends the build in a hand-off: the run files an ask, defers
  that unit against it by `--rescope --act defer`, and lands the rest, also where every remaining unit waits
  on such a row. A held unit the carry-forward term cannot carry takes the close-decision table's
  partial-build row. The entry points at the list by its heading, and names the two cases that do hand off
  as the protocol does. The `--handoff`, `--close` breakpoint, `--authorization` and
  `--chain-verdict` entries, the "Park what you refuse to decide" and "STRICTLY BENEFICIAL" bullets, the
  carry-forward step and "Hand it off" follow. The wrap-up step names the `pick —` lines.
  The breakpoint, authorization and chain recipes spell `--withheld permission`, as the driver prints them
  once `TOOL-dSettledFork-1` lands. The pre-flip BASE of the guide's list is parked `--withheld permission`
  too, since a relocation is the owner's merge, an approval only the owner gives.
- **Kit README.** Its question-deny paragraph names the two flags.
- **`renderAskDeny`.** Round the two commands `TOOL-dSettledFork-1` prints, the route reads: the question is
  yours to decide, so pick and go on; only an act of the protocol's "What still waits for the owner" is
  withheld. The sentence "One no delegated resolver can take is parked" goes. The `FINISHED-UNSTAMPED` route
  is unchanged.

Each pointer keeps the heading's words on one line, so a grep finds it.

### The build method (S9)

- **The fork rule.** Its second bound becomes: an option that needs an act in a withheld class is never
  picked, the classes being those of "What still waits for the owner" of the unattended protocol, and every
  other fork is the run's. After the three vetoes: "Under a mandate vetoes 2 and 3 rank an option LAST
  instead of discarding it", so one that trips either is picked only where no other survives, recorded with
  the veto it trips; veto 1 and a withheld class always discard; with no mandate vetoes 2 and 3 are owner
  turns. "No survivors → defer the unit against an ask the run files, recorded as its pick", never the
  least-bad option.
- **The passes.** A red check is fixed or its unit deferred against an ask. "Parking, at any point" writes
  the question, the reason and the pick, or the class that withholds it, and the run goes on; a unit an
  open row still holds is deferred against an ask the run files, and the rest lands.
- **The close.** A blocker unfixable inside the mandate defers its unit against an ask.
- **The wrap-up's table** gains one row, `picks`: every picked `decision` row, from `--status`.
- **The unattended deltas** read "derive, ADOPT, pick and abort".

The path stays the `{{UNATTENDED_PROTOCOL}}` placeholder, so an install without the unattended kit reads as
today. A draft of the template measured 31227 bytes against the render's row of 31744 (both PINNED,
2026-12-20, node d, CR-stripped). The parking paragraph's clause on a held unit came after that draft and is
shorter than the room between the two; AC7 reads the render itself.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `check_open_decision` | driver function | the lexicon's `sh.function` cell (`--suggest`: OK) |
| `check_hold_decision` | driver function | the lexicon's `sh.function` cell (`--suggest`: OK) |
| `render_open_decisions` | function of `position.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `--open-decisions` | flag of `position.py` | none |

### Migration

No record is rewritten. A legacy row reads open and its veto text still holds an ask. Kit versions are
minted by the lander at the landing, so no version line is edited here.

### Rollout

The pass edits the templates, then renders. `bash tools/unattended/adopt-unattended.sh` writes the four
unattended guides and the Skill, `bash tools/memory-tree/adopt-memory-tree.sh --render` writes the build
method, and `python tools/codebase-map/gen_map.py --write` the symbol index. Nothing ships behind a switch:
the hand-off refusal acts on records written after the unit, and a legacy row keeps its reading.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/gate-guard.js`
- `tools/unattended/gate-guard.test.sh`
- `tools/unattended/PROTOCOL.template.md`
- `tools/unattended/STOPS.template.md`
- `tools/unattended/ASKS.template.md`
- `tools/unattended/VERBS.template.md`
- `tools/unattended/SKILL.template.md`
- `tools/unattended/README.md`
- `tools/loop/position.py`
- `tools/loop/README.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `tools/memory-tree/README.md`
- `help/loop.md`
- `help/spec-audit.md`
- `memory/map/generated/symbols.json`
- `memory/guides/UNATTENDED-PROTOCOL.md`
- `memory/guides/UNATTENDED-STOPS.md`
- `memory/guides/UNATTENDED-ASKS.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `.claude/skills/unattended/SKILL.md`
- `memory/guides/BUILD-METHOD.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` stamp, because its `watch:` line names the rendered
  build method

The pass writes neither `memory/DECISIONS.md` nor `memory/project/shell-role.txt`: both are shared records
the main loop writes, and no criterion reads either. The main loop owes the row superseding the two
owner-ruled rows of the close-decision table, and the widened rows of the driver and its suites.

### Alternatives rejected

- **The list inside the adoption rule's section.** A run meets a fork far from a discovery, and the brief
  asks for a heading every other guide can point at.
- **A second disposition-record reader in the shell.** Two readers of "open" would drift, and the record
  grammar is the memory-tree kit's.
- **Reading the position's `owner-decision` interrupts.** They hold a live hold's line too, and an answer of
  `stale-remote` would fail a hand-off for a reason that is not its own.

## 5. Production-readiness checklist

- **security** — The list narrows what stops a run and widens no act: the classes still never admit a
  pick, the pre-push hook is never bypassed, and the hand-off's other refusals are unchanged.
- **perf / scale** — One python start per decision hand-off, an act a run makes at most once.
- **error / empty / loading states** — No row, every row settled, and an unread loop kit each have their own
  reason or NOTE in §4.
- **observability** — Check 91 names which case it met; the reader prints each open row's tag.
- **risks** — A run could pick what it should withhold. The class is prose a reader grades; what is
  observable is that every pick is a row the wrap-up lists and the owner can overrule. Check 91 reads that a
  row is open, never that the landing needs its act: a run that hands off over a held unit it should have
  deferred is admitted, and the contract's rule alone forbids it.
- **testing** — The direct checks of §6, and the arms of §7.
- **migration** — None beyond §4's Migration.
- **user docs** — S10's two help pages, and the contract itself.

## 6. Acceptance criteria

The commands run from the worktree root. `$BASE_KIT` is a directory under `%TEMP%` holding
`git archive 21816741 tools | tar -x` and given `git init`, and `$KIT` is `tools` or `$BASE_KIT/tools`. A
kit copy outside any repository cannot resolve the slug grammar
(`tools/unattended/lib-unattended.sh#load_slug_class`), so check 1 would refuse the fixture slug before the
hand-off is reached. The fixture repository is
`%TEMP%/sf2`: `git init`, this tree's `.unattended.conf` and `.memory-tree.conf`, and a build `tPickFork`
whose `RUN.md` holds `phase: BUILDING`, `keepalive: k1` and one decision row, committed. Each reading starts
from that commit, restored, since an admitted hand-off writes the record. The direct check, run in that
repository, is

```bash
bash -c '. "$1" || exit 2; load_driver_conf && run_handoff tPickFork owner-decision r k1 ""' _ "$KIT/unattended/unattended.sh"
```

- **AC1** — When `grep -c '^## .*What still waits for the owner$' memory/guides/UNATTENDED-PROTOCOL.md` runs,
  it prints one, and the section holds the five classes, `policy`, and the sentence that a run never asks.
  When `grep -n 'never ends the build in a hand-off' memory/guides/UNATTENDED-PROTOCOL.md memory/guides/UNATTENDED-VERBS.md`
  runs, it prints a line of each file, and each passage defers the held unit by `--rescope --act defer`.
  Red when: the heading is absent, as at BASE, a class of §4's table is missing, or either guide still hands
  off a build because its remaining units wait on an open row.
  figure: the count is DERIVED by the command.
- **AC2** — When the direct check runs over a row ending ` · pick a`, the base driver prints
  `phase HELD · code owner-decision`, and the unit's prints `check 91 FAILED` naming `--pick` and leaves
  `git status --short` empty. The base reading was made at authoring, in under five seconds (PINNED,
  2026-12-20, node d).
  Red when: the unit's driver admits the hand-off, or writes before refusing it.
- **AC3** — When the direct check runs over a row ending ` · withheld permission`, and again over a row with
  no tail, the unit's driver prints `phase HELD · code owner-decision` both times. Over a copy of `$KIT` with
  no `loop` directory, made under `%TEMP%` and given `git init` as `$BASE_KIT` is, it admits both, refuses the picked row, and prints the NOTE.
  Red when: an open row is refused, or the missing loop kit refuses every hand-off.
- **AC4** — When `python tools/loop/position.py --fixture --plant parked-decisions` runs, it exits 0 and every
  variant's `--open-decisions` lines hold exactly the tags that variant owes open. When
  `position.py tPickFork --open-decisions` runs at the fixture repository, the picked row gives
  `loop: open decisions · 0` (DERIVED).
  Red when: the flag is unknown, as at BASE, or it lists a picked or answered row.
- **AC5** — When `grep -l others-work memory/guides/*.md .claude/skills/unattended/SKILL.md` runs, it names
  `UNATTENDED-PROTOCOL.md` alone, and `grep -l 'What still waits for the owner'` over the same files names
  the protocol, the stops, the asks and the verbs guides, the build method and the Skill.
  Red when: a second guide restates the list, or one of them does not point at it.
- **AC6** — When `grep -nE 'Trips a veto → PARK|park the question, options|never parks a question' memory/guides/UNATTENDED-PROTOCOL.md`
  runs, it prints nothing.
  Red when: a passage that parks still stands, as each of those three does at BASE.
- **AC7** — When `tr -d '\r' < <file> | wc -c` runs over `UNATTENDED-PROTOCOL.md`, `BUILD-METHOD.md` and the
  rendered Skill, each figure is at or under its row of `tools/template-size-limits.txt`, and
  `git diff 21816741 -- tools/template-size-limits.txt` shows no row of the three moved.
  Red when: a render is over its row, or a row moved.
  figure: DERIVED at observation time against the declared rows.
- **AC8** — When `grep -n 'HAND OFF .owner-decision' memory/guides/UNATTENDED-STOPS.md` runs, it prints the
  withheld-class row alone, that row defers a held unit by `--rescope --act defer` before it names the
  hand-off, and `grep -n 'PICK AND LAND'` over the file prints the changed rows and the closing sentence.
  Red when: another kind still hands a decision to the owner, as at BASE, or the row hands off a held unit.
- **AC9** — When the driver is sourced and `check_hold_decision` is called over planted rows naming one ask,
  it returns 0 for a withheld row and for a bare row whose reason reads `veto 2`, and 1 for a picked row
  whose reason reads `veto 2`, for a bare row naming no veto, and for a bare veto row followed by a pick of
  the same item. The base has no such function, and its grep admits the picked row.
  Red when: a picked row holds a READY ask, or a legacy veto row no longer does.
- **AC10** — When `grep -n 'HAND OFF' tools/unattended/unattended.sh` runs, no line it prints sends a partial
  build to `owner-decision`, and the carry-forward message names `--park --pick`.
  Red when: a build whose closed half needs an open half is still told to hand off, as at BASE.
- **AC11** — When `node tools/unattended/gate-guard.js` is fed an `AskUserQuestion` payload leased to a
  BUILDING record in a scratch repository, its deny holds `unattended.sh --park`, `--pick` and
  `What still waits for the owner`.
  Red when: the deny does not name the list, as at BASE.
- **AC12** — When `grep -nE 'rank an option LAST|^. picks .|No survivors' memory/guides/BUILD-METHOD.md` runs,
  it prints the vetoes' sentence, the wrap-up row and a "No survivors" line that defers the unit, and the
  paragraph headed "Parking, at any point" defers a unit an open row holds and lands the rest.
  Red when: the method still says "No survivors → park", as at BASE, or leaves a held unit with no ending.
- **AC13** — When `grep -c 'What still waits for the owner' help/loop.md help/spec-audit.md` runs, neither
  count is zero (DERIVED), and the `HOLD` recipe of `help/spec-audit.md` spells `--withheld permission`.
  Red when: a page does not point at the list, as at BASE.
- **AC14** — When `bash tools/unattended/adopt-unattended.sh` and
  `bash tools/memory-tree/adopt-memory-tree.sh --render` run a second time, `git status --short` does not
  change, and each of the four unattended guides equals its template under
  `diff <(tr -d '\r' < A) <(tr -d '\r' < B)`.
  Red when: a render was edited by hand or not re-rendered.

## 7. Gates

The main loop runs these at the close; no pass runs one.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `unattended skill wiring` · `unattended protocol size` · `unattended skill size` · `build-method size` · `kit/dogfood doc parity` · `loop position fixtures` · `docs` · `codebase-map coverage + freshness` · `code record` · `hook destinations (every declared hook path ships)` · `check-wiring self-test` · `adopt program selftest` · `adopt instructions selftest` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test`

`unattended skill wiring` and `kit/dogfood doc parity` hold the rendered copies to their templates. The
three size legs read their rows under the warning switch, so AC7 and not they binds the caps.

New arm: tools/unattended/unattended.test.sh · covers AC2 AC3 · check 91's existing arm reworded, then a picked-only record refused and writing nothing, and a withheld row admitted; its failing case is `run_handoff` reading any decision row · none
New arm: tools/unattended/unattended.test.sh · covers AC9 · beside the F3 arms, a READY ask held with a withheld row admitted and with a picked row naming `veto 2` refused; its failing case is the base grep · none
New arm: tools/unattended/unattended.test.sh · covers AC10 · the carry-forward arm's text as reworded; its failing case is the base message · none
New arm: tools/loop/position.py · covers AC4 · every variant of the parked plants asserts the verb's lines; its failing case is the reader ignoring the tail · none
New arm: tools/unattended/gate-guard.test.sh · covers AC11 · the Q1 tokens gain the section's heading; its failing case is the base route · none

`unattended.test.sh` and `gate-guard.test.sh` are slow suites and the owner typed no opt-in, so both are
OWED: their arms are observed through the direct checks of AC2, AC3, AC9, AC10 and AC11.

## 8. Open questions

- **F1 — where does the closed list live in the protocol?** (a) a numbered section after the last one;
  (b) inside the adoption rule's section. A new last section moves no cited number and gives the other
  guides one heading to point at.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — how does the driver read "open"?** (a) a verb of the position engine over its own
  `read_open_decisions`; (b) a shell reader of rows and disposition records in the driver; (c) the tail
  alone. Only (a) reads the disposition records by the rule the position engine answers with.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — what does the driver do where the loop kit does not resolve?** (a) read the tails alone and say
  so; (b) refuse the hand-off. The loop kit is optional, so (b) would leave an adopter without it no
  decision hand-off at all.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — is the protocol's size row raised?** `tools/template-size-limits.txt` lets a run raise it on the
  terms it states. (a) cut the text the list replaces, with two passages that restate §1 and a driver
  comment; (b) raise the row. The draft fits by (a), and (b) is for growth nothing can pay for.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — does a picked row still answer the two other ask terms?** (a) yes, for the `stale:` write-off and the
  scope term, which ask only that the decision is on the record; (b) no, which would leave an ask that is
  not ready with no ending a run may write.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F6 — what ends a partial build whose closed half needs an open half?** The brief turns the row into PICK
  AND LAND. (a) pick the act that makes the carry-forward term meet, and abort only where none does, since
  that work must not land as it stands; (b) override `build-complete`, which lands a half that cannot work.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dSettledFork-2-spec-brief`, grounded at
  `21816741`.
- rev-2 · 2026-12-20 · §2 S8 · §4 the protocol's list, its byte note, the stop contract, the Skill, the verbs
  guide and the build method · §5 risks · §6 AC1 AC8 AC12 · one rule throughout: an open row that holds a unit
  never ends the build in a hand-off, from `2026-12-20-prompt-TOOL-dSettledFork-1-4-spec-writer`.
- rev-3 · 2026-12-21 · §4 The mandated-ask hold, The Skill, the verbs guide, the README and the hook, Files
  touched · §6 the preamble, AC3 · folds `2026-12-20-build-TOOL-dSettledFork-2-deviation-4`,
  `2026-12-20-build-TOOL-dSettledFork-2-deviation-5`, `2026-12-20-build-TOOL-dSettledFork-2-deviation-6` and
  `2026-12-20-build-TOOL-dSettledFork-2-deviation-7`: the two shared records are the main loop's, the hold test
  reads every decision row, the kit copies are repositories of their own, and two more passages name the
  flag. No status, criterion label or criterion number moves.

## 10. Reuse audit

The seams extended: `tools/loop/position.py#read_open_decisions`, the one reader of an open decision, given a
command line; `tools/unattended/unattended.sh#run_loop_verb`, which already reaches any loop kit script;
`#run_handoff`'s check 91 and the F3 test of `asks-disposed`, each changed in place; and the contract
templates with their two renderers. For `check_hold_decision` no existing seam fits: the one decision-row
reader of `asks-disposed` is a pipeline inside `dod_met`, which no caller can probe, and `check_row_recorded`
compares one exact row. The brief named these leads and the code agrees, with one difference: the brief reads
the protocol as at its cap, and its render is already over it (§4).

The recall probe's owning records: `TOOL-dUnstuckLanding-18` and `TOOL-dUnstuckLanding-23`, the close-decision
table and the ruling behind it; `TOOL-dUnstuckLanding-14`, the settle; `TOOL-aAnsweredPark-1`, the answer
record; and `TOOL-dBoundRoles-11`, the owner-question key.

Recall terms used: parked decision owner-decision handoff mandate delegated fork veto close-decision table withheld pick wrap-up on-owner-question
