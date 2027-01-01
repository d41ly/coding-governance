# Five plans for running the methodology inside gov

**Serves:** log PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

This is a design record. Nothing in it is built, and it argues for none of the plans. The tests that compare them, and
the conditions under which each one loses, are in
[the trial design](2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md).

What all five share is in [the methodology](2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md) and is not
repeated in the plans:

- the seven classes of improvement, their signals and their proof: its section 4;
- the proof standard, four parts named Comparison, Timing, Suites and No gaming: its section 5;
- what goes to the owner in every case: its section 6;
- what one agent costs: its section 7.

How to read the tables:

- Each plan has the same fields in the same order. `none` means that there is nothing to say.
- Every policy key named here is new and would sit under `improve.`. The key that switches a plan on is `off` by
  default, and `off` means that no command and no agent of that plan runs.
- A figure in a policy key's default is a proposal, and the owner sets it.
- Each unit of another build that a plan leans on was DEFERRED at `04dc1950eb`: specced and not built. What it does is
  quoted from the title of its spec.
- P19 says that built work is never rewritten in place, and P28 that the core never depends on an expansion.

## Plan A — Touch

| Field | Plan A |
|---|---|
| Trigger | each unit pass that edits code |
| Actor | the unit's builder, over the functions it has just edited |
| Inputs | the pass's own diff with whole functions around it, and the signals of each class read over those functions |
| Budget | one improvement commit for each pass |
| Proof | the four parts for the class. Comparison, Timing and No gaming are read in the pass |
| Proof runs at | the pass, except Suites: a pass runs no suite, so a touched kit's suite is read at `VERIFYING`, with every later pass already on top |
| Landing route | with the build, under its closing review and its one bar |
| Seam | the builder's unit pass, in section M6 of the build method: the improvement is a second code commit of that pass |
| Chain builds | none |
| Until they land | the plan runs whole, because it waits for no other build |
| Policy keys | `improve.touch`, default `off` |
| Owner decides first | whether a pass may hold a second code commit |
| Keeps P19 | the improvement is made inside a unit that is still open, on code that unit has just written or changed |
| Keeps P28 | it attaches to the unit pass, which a core layer declares, and a pass ends in the same way with no second commit |
| Switched off by | `improve.touch` set to `off`, or by the stop readings in the methodology's section 8 |

## Plan B — Closing pass

| Field | Plan B |
|---|---|
| Trigger | the last unit of a build is terminal, and the closing review has not started |
| Actor | one improver agent |
| Inputs | every code file the build touched, whole, and a search of the tree for copies of what it changes |
| Budget | one agent start for each build |
| Proof | the four parts for the class |
| Proof runs at | the added unit's own pass, except Suites, which are read at `VERIFYING`, with no later pass of the build on top |
| Landing route | with the build, under its closing review and its one bar |
| Seam | a unit added by the ADD act in section M2 of the build method, placed before the closing review of section M8 |
| Chain builds | TOOL-dCalibratedLens-1, DEFERRED: "each stage review's lenses and effort". TOOL-dCalibratedLens-2, DEFERRED: "the shared value ledger: its snapshot, its view, its row grammar and the `price` verb" |
| Until they land | what each closing pass found, kept and dropped goes to a record in the build's folder. No ledger prices the pass, and the closing review looks for defects only |
| Policy keys | `improve.close`, default `off` |
| Owner decides first | whether an unattended run may add this unit to every build |
| Keeps P19 | the improvement is a new unit with its own micro-spec. The units it follows stay as they were built |
| Keeps P28 | it attaches where M2 already lets a build add a unit, and a build with no such unit closes unchanged |
| Switched off by | `improve.close` set to `off`, or by the stop readings in the methodology's section 8 |

## Plan C — Sweep

| Field | Plan C |
|---|---|
| Trigger | a daily period, taken under a lease so that one node runs it |
| Actor | one improver agent |
| Inputs | the default branch, and the files with the highest product of recent touches and cost |
| Budget | one agent start a day, over five files |
| Proof | the four parts for the class |
| Proof runs at | the patch build's own unit pass, except Suites, which are read at that patch build's `VERIFYING` |
| Landing route | patch builds of its own, each with a review, a bar and a landing |
| Seam | an `[[adapter]]` row at `point.cadence-items`, run by `tools/runtime/cadence.py` |
| Chain builds | TOOL-dTendedCadence-1, DEFERRED: "the Maintain run as its step checklist". TOOL-dTendedCadence-2, DEFERRED: "the cadence: Maintain's row on Runtime's hosts, its period, its event runs and the session-start host". TOOL-dTendedCadence-3, DEFERRED: "the safe-fix set", each fix "routed direct, patch or owner-gated" |
| Until they land | the cadence tick starts a patch build itself, with no Maintain run around it |
| Policy keys | `improve.cadence`, default `off`. `improve.sweep-files`, default five |
| Owner decides first | whether a cadence may open patch builds that change code; what it may spend in a day |
| Keeps P19 | each improvement is a new unit, in a build of its own, with its own micro-spec |
| Keeps P28 | it attaches at a point the runtime layer declares, and no build waits for a sweep |
| Switched off by | `improve.cadence` set to `off`, or by the stop readings in the methodology's section 8 |

## Plan D — Detector

| Field | Plan D |
|---|---|
| Trigger | a command's signal passes its pin: measured time, processes started, growth in size, or a definition nobody refers to |
| Actor | a command reads the signals. An agent starts only when one fires |
| Inputs | the files whose signal fired, whole, with the reading and the pin |
| Budget | one agent start for each build whose signal fired |
| Proof | the four parts for the class, and the signal back under its pin |
| Proof runs at | the added unit's own pass, except Suites, which are read at `VERIFYING`, with no later pass of the build on top |
| Landing route | with the build that caused the signal, else a patch build |
| Seam | the pass legs, which already run after each unit pass, and `tools/run-gates/measure_legs.py`, which times each leg and counts its processes |
| Chain builds | TOOL-dTendedCadence-4, DEFERRED: "reading admission: an ownerless or pinless reading refused at registration, or reported unowned". TOOL-dTendedCadence-14, DEFERRED: "reading bands: log, diagnose read-only or act, by a reading's deviation from its pin". TOOL-dTendedCadence-15, DEFERRED: "an offender over its pin filed as an ask, held by a red leg, or reported" |
| Until they land | a command at the close compares each reading with a pins file kept beside the gate manifest |
| Policy keys | `improve.signals`, default an empty list, which is `off`. `improve.pins`, default the path of the pins file |
| Owner decides first | the pins; which signals may start an agent |
| Keeps P19 | the improvement is a new unit with its own micro-spec, in the build that caused the signal or in a patch build |
| Keeps P28 | it attaches to the pass legs and to a reading. A build with no signal registered closes unchanged |
| Switched off by | `improve.signals` emptied, or by the stop readings in the methodology's section 8 |

## Plan E — Two-speed

| Field | Plan E |
|---|---|
| Trigger | a command at each touch records candidates. One agent pass runs when the build's last unit is terminal |
| Actor | a command at the touch, then one improver agent at the close, and one for each day that has a queue |
| Inputs | at the close, the recorded candidates with the largest product of touches and cost, whole, with their measurements. From the queue, the same for what earlier builds left |
| Budget | one agent start for each build, over three files. The queue has one start a day, over five files |
| Proof | the four parts for the class |
| Proof runs at | the added unit's own pass, except Suites, which are read at `VERIFYING`: the build's own for the close, the patch build's for the queue |
| Landing route | the close lands with the build. What the queue yields lands as patch builds |
| Seam | the pass legs for the recording, plan B's added unit for the close, the build's `BACKLOG.md` for the queue, and plan C's adapter row to drain it |
| Chain builds | TOOL-dCalibratedLens-2, DEFERRED: "the shared value ledger". TOOL-dTendedCadence-1, -2 and -3, all DEFERRED, as plan C quotes them |
| Until they land | the close half runs. The queue is filed as asks, and nothing drains it on its own |
| Policy keys | `improve.close`, default `off`. `improve.close-files`, default three. `improve.cadence`, default `off`. `improve.queue-files`, default five |
| Owner decides first | whether an unattended run may add this unit to every build; what the queue may spend in a day |
| Keeps P19 | both halves make new units with their own micro-specs, the first in the open build and the second in patch builds |
| Keeps P28 | it attaches where plans B and C do. With both keys `off` a build closes unchanged and the queue stays empty |
| Switched off by | `improve.close` and `improve.cadence` set to `off`, each alone or both, or by the stop readings in the methodology's section 8 |
