**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# Brief: the asks dLinkedLibrary and dFurnishedOrders wait on, classified against main, group b

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who then chose the scope "All 11 builds": every unbuilt chain build of dClosedLoop.

Why a wait stalls a run: `--dispatch` refuses any later order while an earlier unit is neither terminal nor
deferred, and a unit the landed spec run added cannot be carried forward again (UNATTENDED-STOPS §15 term 2). So a
unit that waits on another build's unbuilt deliverable stops its whole build run at that unit's order. dBoundRoles
stopped that way at 38 of 59 (`318e20c91`).

## The brief

### Goal

Find every place the open specs of dLinkedLibrary and dFurnishedOrders make one of their units depend on ANOTHER build delivering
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

- **dLinkedLibrary** (parents: see `memory/builds/dLinkedLibrary/README.md`'s `parents:` line):
  - `TOOL-dLinkedLibrary-1`, order 8: F1 — How does a reuse entry beside its dossier become a unit the instruction layer reads?
  - `TOOL-dLinkedLibrary-16`, order 19: F1 — The slot under test has no spec: no dBoundRoles spec carries the per-item 'code' slot
  - `TOOL-dLinkedLibrary-20`, order 11: F1 — Who writes 'role = "selects"' on the 'feature' row?
  - `TOOL-dLinkedLibrary-20`, order 11: F2 — Does a declared feature no unit selects red, as an unused 'reader' or 'practice' does
  - `TOOL-dLinkedLibrary-22`, order 4: F4 — How does 'gotchas.py' read 'platforms.supported''s allowed set across the kit boundar
  - `TOOL-dLinkedLibrary-3`, order 24: F2 — How does a '[[retired]]' row name files of a live entry?
  - `TOOL-dLinkedLibrary-3`, order 24: F3 — Who makes recall's bench and union an 'experiment' instance?
  - `TOOL-dLinkedLibrary-4`, order 12: F3 — PLAY-dOrderedCharter-28 §3 gives the 'gov:note' grammar to dTotalRecall.
  - `TOOL-dLinkedLibrary-7`, order 15: F3 — Who runs the after window?
  - `TOOL-dLinkedLibrary-7`, order 15: F5 — How does the hook read its value and find a bash, when it may not load the policy kit
  - `TOOL-dLinkedLibrary-8`, order 20: F2 — How is an adopt item declared, when the item schema names one of five steps?
  - `TOOL-dLinkedLibrary-8`, order 20: F5 — Where does an adopt item's terminal outcome route, when the program has no step and s
  - `TOOL-dLinkedLibrary-74`, order 30: F2 — How does 'down' meet a conf that appeared after 'up' (S12)?
- **dFurnishedOrders** (parents: see `memory/builds/dFurnishedOrders/README.md`'s `parents:` line):
  - `TOOL-dFurnishedOrders-11`, order 14: F5 — How does the legacy slot read the ledger's registrations without loading a sibling ki
  - `TOOL-dFurnishedOrders-14`, order 10: F1 — Who designs the hook's range matching: this build or dBoundRoles (brief D1)?
  - `TOOL-dFurnishedOrders-14`, order 10: F8 — How does the carry read an open ask's 'data' clause without loading memory-tree's par
  - `TOOL-dFurnishedOrders-17`, order 16: F1 — Who builds the query over the 'code' record?
  - `TOOL-dFurnishedOrders-29`, order 22: F6 — How does unit 12's 'all' unfold read the namespace registry without loading the playb
  - `TOOL-dFurnishedOrders-6`, order 11: F1 — Who owns the answered-call hook: this build or dWellOiledMachine (brief D1)?
  - `TOOL-dFurnishedOrders-7`, order 9: F9 — How does 'route-repair --row' reach memory-tree's row renderers?
  - `TOOL-dFurnishedOrders-9`, order 12: F1 — Who owns arm 2?
  - `TOOL-dFurnishedOrders-46`, order 26: F7 — How does the roles suite reach 'check_self_containment' (S5)?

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
  under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/rev-askfold-b/` and nowhere else, and deletes nothing outside that folder.
- No review of the specs' own design, wording, sizes or acceptance criteria, and no spec-token finding.
- No fork re-opened: the owner's question settles where a missing deliverable is built; you classify and propose.
- No build outside this group's, except to read a target or ancestor build's code, specs and `BACKLOG.md`.
