**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# Brief: the asks dRankedPlan and dIndexedDesign wait on, classified against main, group c

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who then chose the scope "All 11 builds": every unbuilt chain build of dClosedLoop.

Why a wait stalls a run: `--dispatch` refuses any later order while an earlier unit is neither terminal nor
deferred, and a unit the landed spec run added cannot be carried forward again (UNATTENDED-STOPS §15 term 2). So a
unit that waits on another build's unbuilt deliverable stops its whole build run at that unit's order. dBoundRoles
stopped that way at 38 of 59 (`318e20c91`).

## The brief

### Goal

Find every place the open specs of dRankedPlan and dIndexedDesign make one of their units depend on ANOTHER build delivering
something, and classify each against this branch's HEAD, `418a4dfed`. No spec is edited by you: your rows feed the
spec writers who will move each missing deliverable into a unit of the waiting build.

**What counts as a dependency.** A resolved fork in a spec's §8 whose resolution asks another build for a verb, a
flag, a key, a column, a row, a kind, a schema field or a behaviour (an ask filed, or one "the build run files" or
"the main loop files" in another build's `BACKLOG.md`), and any line in §2 to §6 that makes a scope item, a design
step or an acceptance criterion wait on that delivery ("waits on", "until it lands", "before the verb lands",
"cannot pass until"). A delegated resolution counts as much as an owner's.

**Verdicts.**

- **LANDED:** the deliverable exists at HEAD as the spec asked it. Name the file and symbol that serves it
  (`path#symbol`) and say in one sentence how; the spec's change is to re-cite the fork to that symbol and drop
  the wait.
- **CHAIN-BUILT:** the deliverable is absent at HEAD, but a spec of an ANCESTOR chain build of the waiting build
  (its `parents:`, followed up the chain) builds it as a scope item. Cite that spec and its S-item. No stall: the
  ancestor lands first.
- **WAIT:** the deliverable is absent at HEAD and no ancestor chain build's spec builds it. This is the stall.
- **INTERNAL:** the dependency is on a unit of the same build, or the hit carries no dependency. Counted, no row.

A deliverable that exists only in part is a WAIT, its row naming what exists and what is missing.

**For every WAIT row, also give:**

- the target build and the deliverable as the spec asks it, its accept line quoted where the spec has one;
- the ask's row id and the `BACKLOG.md` that holds it if it was filed (`grep -rn` the deliverable's words over
  `memory/builds/*/BACKLOG.md`), or `unfiled`;
- whether the target build is terminal: its row in `memory/LIVE.md` (absent there means terminal);
- the code file that would hold the deliverable, and the existing seam it extends there (`path#symbol`), with the
  grep that shows it absent;
- every unit of the waiting build that reads the deliverable, with each one's `order` from its status line, and
  which of them is the earliest;
- a proposed home: the earliest reader unit (it builds the deliverable as a new scope item and the others
  consume it from that unit), or a new unit of the waiting build placed no later than the earliest reader, with
  one sentence on why. Say when the deliverable is shared by two or more builds of this group.

**The leads.** A text probe over the specs' §8 found the forks below. It is a lead, not the population: verify
each, count the ones that carry no dependency, and run your own search over every non-terminal spec of these
builds (status not CLOSED or WONTDO), §2 to §8, for the waits it missed. Report each miss as a row and name it a
miss.

- **dRankedPlan** (parents: see `memory/builds/dRankedPlan/README.md`'s `parents:` line):
  - `TOOL-dRankedPlan-10`, order 4: F6 — The ask on dDeclaredLoop: 'item.entry.intake''s fixed row is never armed.
  - `TOOL-dRankedPlan-11`, order 8: F4 — How does the memory-tree module read the loop definition?
  - `TOOL-dRankedPlan-16`, order 1: F4 — What is a patch's or a repeat's plan record, now that the kind lands?
  - `TOOL-dRankedPlan-16`, order 1: FACT-QUESTION · F5 — Can the kind be named 'plan' beside the records already named '-plan-
  - `TOOL-dRankedPlan-2`, order 5: F2 — Who writes the 'plan' workflow's loop row, which no parent owes?
  - `TOOL-dRankedPlan-3`, order 10: F5 — Where do the rows go?
  - `TOOL-dRankedPlan-4`, order 11: F1 — What move disposes a dormant build?
  - `TOOL-dRankedPlan-8`, order 15: FACT-QUESTION · F6 — Is 'read_card_policy kickoff.runs' a read the reader-coverage arm cou
  - `TOOL-dRankedPlan-9`, order 3: F6 — By which memory-tree verb does 'ratify.py' find the build's plan record?
- **dIndexedDesign** (parents: see `memory/builds/dIndexedDesign/README.md`'s `parents:` line):
  - `TOOL-dIndexedDesign-1`, order 4: F5 — Does this unit arm 'item.design.exit' by deleting its '[[stand-in]]' row?
  - `TOOL-dIndexedDesign-10`, order 13: F1 — What is the kind's 'home', when a playbook may live at any tracked path?
  - `TOOL-dIndexedDesign-11`, order 14: F2 — What is the kind's 'home', when each playbook declares its own 'records' root?
  - `TOOL-dIndexedDesign-12`, order 2: F3 — dOrderedCharter's registry, as specced, refuses the clause target, and its site table
  - `TOOL-dIndexedDesign-13`, order 9: F3 — The third grammar.
  - `TOOL-dIndexedDesign-15`, order 15: F3 — The 'plan' workflow entry gives the planner 'harness none' and driver 'agent'
  - `TOOL-dIndexedDesign-20`, order 9: F1 — What does 'interface-change' add once FL-B4 keeps an additive change at the unit?
  - `TOOL-dIndexedDesign-20`, order 9: F3 — Is PLAY-dOrderedCharter-36 S5's widening classifier the seam?
  - `TOOL-dIndexedDesign-3`, order 16: F2 — Which revision does the 'review.design' read take?
  - `TOOL-dIndexedDesign-3`, order 16: F5 — Which reader reads 'review.design.effort'?
  - `TOOL-dIndexedDesign-36`, order 5: F1 — May this run change a sentence of BUILD-METHOD, a governance carrier (M3 veto 2)?
  - `TOOL-dIndexedDesign-38`, order 17: F3 — Raise 'cutoff_keys_armed' or ship the three keys blank (ids 30 to 32)?
  - `TOOL-dIndexedDesign-38`, order 17: F4 — Change the 'plan' entry here, or wait on ask TOOL-dIndexedDesign-27 to dBoundRoles (i
  - `TOOL-dIndexedDesign-45`, order 6: F1 — May this run change a sentence of the unattended protocol, a governance carrier (M3 v
  - `TOOL-dIndexedDesign-53`, order 21: F2 — 'WIRE-INTO-PROJECT.md' is the deployer's guide, a governance carrier (S19, id 23).
  - `TOOL-dIndexedDesign-9`, order 1: F3 — TOOL-dTotalRecall-9's section table keys legacy headings with their ordinal ('heading

The spec files are `memory/builds/<build>/spec/*-spec-<FAMILY>-<build>-<n>.md`.

**Return.** Your return object's `findings` list holds one entry per LANDED, CHAIN-BUILT and WAIT row, each an
object with these keys: `build`, `spec` (the unit id), `order`, `fork` (its label and title, or the section and
item for a wait outside §8), `verdict`, `wait` (the spec's sentence, quoted), `target` (the build asked),
`deliverable`, `atHead` (the `path#symbol` that serves it, or `absent` with the grep that shows it), and for WAIT
rows also `askRow`, `targetTerminal`, `seam`, `readers` and `home`. Add one last entry `{"counts": ...}` giving,
per build, the forks read, the leads that carried no dependency, the misses found, and the rows per verdict.
`outcome` is `findings` when any row exists, else `clean`.

### Non-goals

- No write anywhere in the repository, no gate, no suite and no self-test. A probe that needs a file writes it
  under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/rev-askfold-c/` and nowhere else, and deletes nothing outside that folder.
- No review of the specs' own design, wording, sizes or acceptance criteria, and no spec-token finding.
- No fork re-opened: the owner's question settles where a missing deliverable is built; you classify and propose.
- No build outside this group's, except to read a target or ancestor build's code, specs and `BACKLOG.md`.
