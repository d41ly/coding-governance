# Brief — aNarrowedTick: start one build alone, and report a login or limit stop

**Serves:** research TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2
**Caused-by:** TOOL-aNarrowedTick-1

## The prompt

> Start all fixes that can run in parallel, dont wait

The session that relayed those words split the review's open asks into nine groups and handed this one two asks:

> Build two fixes in the runtime kit, one after the other, as one attended build with a slug of its own.
> 1. TOOL-aCountedHours-28 (safety, do it first): starting one build must not walk or drive the others.
> 2. TOOL-aCountedHours-22: tell the owner when a run's last event is a login or usage-limit error, from outside that session.

## The brief

### Goal
`run.py <slug>` starts the driver of the named build and touches no other build. A run whose last event is a login or
usage-limit error reaches the owner within one node tick, from outside the stopped session.

### Items
1. `run.py` serves the named build alone (`TOOL-aCountedHours-28`).
2. The node tick reports a run stopped by a login or usage-limit error (`TOOL-aCountedHours-22`).

### Acceptance
1. On a scratch node with a second live build, `run.py` starts only the named build's supervisor and answers in under a
   minute, and the ordinary node tick still starts both.
2. A planted authentication error and a planted limit error each raise one owner item in one tick, a second tick raises no
   second one, and a healthy run and a finished run raise none.

### Gates
The pass legs after each unit, and the full bar once at the end. The held self-test suites are named as owed.

### Non-goals
Starting, stopping, resuming or messaging any real build. Signing in for the owner. Registering the node tick or a
notification channel on this machine. Any change to how the tick resumes a stalled run.

### Limitations
Edits stay under `tools/runtime/` and `help/runtime.md`, plus the companions the bar asks for. No merge and no push.
Eight sibling sessions share the machine.

### Reuse
`run_supervisors` in `tools/runtime/resume-tick.sh` already decides one lease at a time. `owner_items.py raise` already posts
one item per kind, build and key and pushes it. `stall-recorder.js` already journals a refused turn as a `stall` line.

## Drawn from the session

> Real forks that are the owner's go to the owner in your session, in plain words.
— the starting session, 2026-12-23

## Owner confirmation

Asked: whether to start without a second go.
Answer: "Start all fixes that can run in parallel, dont wait", relayed as the go for this scope.
