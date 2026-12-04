**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# Brief: the asks dShippedRelease, dTendedCadence and dMindYourWords wait on, classified against main, group d

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who then chose the scope "All 11 builds": every unbuilt chain build of dClosedLoop.

Why a wait stalls a run: `--dispatch` refuses any later order while an earlier unit is neither terminal nor
deferred, and a unit the landed spec run added cannot be carried forward again (UNATTENDED-STOPS §15 term 2). So a
unit that waits on another build's unbuilt deliverable stops its whole build run at that unit's order. dBoundRoles
stopped that way at 38 of 59 (`318e20c91`).

## The brief

### Goal

Find every place the open specs of dShippedRelease, dTendedCadence and dMindYourWords make one of their units depend on ANOTHER build delivering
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

- **dShippedRelease** (parents: see `memory/builds/dShippedRelease/README.md`'s `parents:` line):
  - `DEPL-dShippedRelease-22`, order 30: F3 — How does 'mirror-out' refuse on a tree without the integrations kit?
  - `DEPL-dShippedRelease-25`, order 18: F4 — What a source receipt's 'source_remote' holds.
  - `DEPL-dShippedRelease-27`, order 14: F6 — An ask for dWellOiledMachine.
  - `DEPL-dShippedRelease-3`, order 17: F3 — How 'every-landing', 'owner-cut' and 'every-session' run, given TOOL-dWellOiledMachin
  - `DEPL-dShippedRelease-30`, order 16: F5 — An ask for dDeclaredLoop.
  - `DEPL-dShippedRelease-30`, order 16: F6 — An ask for dPlacedRequest.
  - `DEPL-dShippedRelease-5`, order 15: F3 — An ask for dWellOiledMachine.
  - `DEPL-dShippedRelease-5`, order 15: F4 — An ask for dKeptSession.
  - `DEPL-dShippedRelease-7`, order 19: F6 — The ask this unit's rows need.
- **dTendedCadence** (parents: see `memory/builds/dTendedCadence/README.md`'s `parents:` line):
  - `TOOL-dTendedCadence-13`, order 17: F2 — Which lenses run?
  - `TOOL-dTendedCadence-14`, order 5: FACT-QUESTION · F2 — What is the log band's journal line?
  - `TOOL-dTendedCadence-14`, order 5: F3 — 'probe.py trigger' takes '--build <slug>' or '--request <content key>'
  - `TOOL-dTendedCadence-15`, order 7: F1 — Where does a 'file-ask' ask live?
  - `TOOL-dTendedCadence-16`, order 14: F4 — The commit reading needs a range 'commit_keys.py --check' does not take.
  - `TOOL-dTendedCadence-16`, order 14: F5 — Every node must run Maintain once a period under 'every-node', and a cadence row runs
  - `TOOL-dTendedCadence-48`, order 20: F1 — Where does a live ask's recurrence go (id 44)?
  - `TOOL-dTendedCadence-8`, order 3: F7 — How does a patch intake become a build while a 'cadence' receipt never ratifies
  - `TOOL-dTendedCadence-9`, order 15: F1 — A sweep patches no build: what is its origin?
- **dMindYourWords** (parents: see `memory/builds/dMindYourWords/README.md`'s `parents:` line):
  - `TOOL-dMindYourWords-1`, order 1: F2 — How does the clause's own upgrade step land when its grammar's build is not an ancest
  - `TOOL-dMindYourWords-11`, order 5: F5 — Where does the re-baseline's delta live?
  - `TOOL-dMindYourWords-17`, order 17: F4 — The two runtime keys spelling the session sense.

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
  under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/rev-askfold-d/` and nowhere else, and deletes nothing outside that folder.
- No review of the specs' own design, wording, sizes or acceptance criteria, and no spec-token finding.
- No fork re-opened: the owner's question settles where a missing deliverable is built; you classify and propose.
- No build outside this group's, except to read a target or ancestor build's code, specs and `BACKLOG.md`.
