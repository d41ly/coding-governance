# The designs, and what would make each one lose

**Serves:** research PLAY-aStandingOrder-1
**Caused-by:** PLAY-aStandingOrder-1

Written after the recorded stops were read and before any design was scored on them. A losing condition is not
moved after a result; where one proves badly drawn, the trial record says so beside the verdict.

## What every design is measured on

- **Turns removed.** The owner's turns on node a from 15 to 26 December 2026, each classed by what the session was
  waiting for. A design removes a turn only where a named mechanism of the design answers that class.
- **Hours removed.** The idle time before those turns, nights included, so it is an upper bound and is used to
  rank, never as a saving.
- **Authority.** What the design lets a session do that nobody authorized.
- **Reach on the day it lands.** What else has to be true, on this node, before it changes anything.
- **Size.** Files changed, and builds that must land first.

## The designs

| Design | Mechanism in one line |
|---|---|
| A Switch on | no code: register the node tick, measure the one unmeasured capability row, renew the CLI login, so the landed supervisor starts |
| B Run at the door | opening a build opens its run: the first commit for a build folder needs a run record, or an attend record that quotes the owner |
| C Guard on the claim | start path unchanged: the stop-guard and the ask-guard key on the build's claim instead of the run record |
| D Finish the chain | build dConvergedCharter units 12 and 17, which retire `/unattended` and `/build` |
| E Ask with a deadline | builds stay attended: each question is posted with a recommendation, which applies when `run.owner-deadline` passes |
| F Door, then driver | B first, with the repairs a run needs once it is opened; then A, once its own faults are fixed; D stays the end state |

### A — Switch on
Loses if a build started through `run.py` with all three settings right still needs the owner's word to merge, or
if one act the supervisor launches cannot do the work it is launched for.

### B — Run at the door
The posture is decided once, at the build's opening, by one reader. No attend record means unattended. An
attend record needs the owner's typed words: a hand-off brief written by another session cannot make one. `/build`
stays for a build that has one.
Loses if the builds that stopped could not have been opened as runs on the day they opened, with no change to the
driver, or if the guards still let an opened run end its turn on a question.

### C — Guard on the claim
Loses if a build it holds has no authority to land, since the guard then refuses the stop and nothing permits the
act that would end the build.

### D — Finish the chain
Loses if the units it waits for would not change the session's posture, or if more than one build has to land first.

### E — Ask with a deadline
Loses if the deadline is longer than most recorded waits, or if silence would authorize a push.

### F — Door, then driver
Loses if its first stage alone removes less than half of the removable turns, since the rest is then a promise.
