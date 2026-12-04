**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# Brief: the asks dCalibratedLens, dScopedBuild and dConvergedCharter wait on, classified against main, group e

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who then chose the scope "All 11 builds": every unbuilt chain build of dClosedLoop.

Why a wait stalls a run: `--dispatch` refuses any later order while an earlier unit is neither terminal nor
deferred, and a unit the landed spec run added cannot be carried forward again (UNATTENDED-STOPS §15 term 2). So a
unit that waits on another build's unbuilt deliverable stops its whole build run at that unit's order. dBoundRoles
stopped that way at 38 of 59 (`318e20c91`).

## The brief

### Goal

Find every place the open specs of dCalibratedLens, dScopedBuild and dConvergedCharter make one of their units depend on ANOTHER build delivering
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

- **dCalibratedLens** (parents: see `memory/builds/dCalibratedLens/README.md`'s `parents:` line):
  - `TOOL-dCalibratedLens-1`, order 16: F4 — Where does the Maintain review sit?
  - `TOOL-dCalibratedLens-11`, order 13: F3 — What reads a release exit's 'outcome'?
  - `TOOL-dCalibratedLens-11`, order 13: F5 — The brief's PRIMITIVE GAP: no reading of the owner queue's depth.
  - `TOOL-dCalibratedLens-13`, order 15: F2 — How does this unit read 'review.opt-in', and where is the exclusion of a lens it name
  - `TOOL-dCalibratedLens-16`, order 9: F1 — Three of the clause's six classes have no writer.
  - `TOOL-dCalibratedLens-17`, order 10: F1 — How is a beat trended when a lease record keeps no history?
  - `TOOL-dCalibratedLens-3`, order 2: F2 — How do 'monthly' and 'every-n-landings' get a period key?
  - `TOOL-dCalibratedLens-3`, order 2: ?
  - `TOOL-dCalibratedLens-6`, order 8: F4 — The key has no per-role form, so the owner cannot set a role's own value.
- **dScopedBuild** (parents: see `memory/builds/dScopedBuild/README.md`'s `parents:` line):
  - `TOOL-dScopedBuild-10`, order 12: F2 — How does the gate reach a probe program this build does not parent?
  - `TOOL-dScopedBuild-10`, order 12: F4 — What marks a build as coming from a bug report?
  - `TOOL-dScopedBuild-11`, order 11: F3 — Does '--propose' keep its run-state row?
  - `TOOL-dScopedBuild-12`, order 13: F2 — How does this unit meet TOOL-aScoutedSeam-3, a ratified, unbuilt spec of the same dif
  - `TOOL-dScopedBuild-13`, order 15: F4 — Does TOOL-dDeclaredLoop-29 S8's writer take rows and answers a caller derived?
  - `TOOL-dScopedBuild-14`, order 2: F1 — Does gov's policy file declare a 'deviation.gate' value, and who writes it?
  - `TOOL-dScopedBuild-3`, order 4: F1 — At what grain is a path in scope?
  - `TOOL-dScopedBuild-5`, order 7: F5 — dIndexedDesign's 'design.handoff' value 'status-and-tier' leaves its status and tier 
  - `TOOL-dScopedBuild-8`, order 6: F1 — The ledger keys sites by fields and count, never by line. Where does the 'hunk' drain
  - `TOOL-dScopedBuild-8`, order 6: F3 — Where is a carried key recorded?
- **dConvergedCharter** (parents: see `memory/builds/dConvergedCharter/README.md`'s `parents:` line):
  - `PLAY-dConvergedCharter-21`, order 8: F4 — An ask on dShippedRelease.
  - `PLAY-dConvergedCharter-7`, order 17: F2 — How do the closed edge set and the retirement rule admit 'explains'?
  - `PLAY-dConvergedCharter-9`, order 18: F2 — One entry over two commands.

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
  under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/rev-askfold-e/` and nowhere else, and deletes nothing outside that folder.
- No review of the specs' own design, wording, sizes or acceptance criteria, and no spec-token finding.
- No fork re-opened: the owner's question settles where a missing deliverable is built; you classify and propose.
- No build outside this group's, except to read a target or ancestor build's code, specs and `BACKLOG.md`.
