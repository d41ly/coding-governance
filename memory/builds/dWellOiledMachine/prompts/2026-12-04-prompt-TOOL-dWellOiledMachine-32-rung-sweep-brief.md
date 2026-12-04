**Serves:** journal TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-48
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: dWellOiledMachine's build run settles 32 F7 and 48 F8 by the plan's rungs 5 and 6, which park nothing

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`; and on the
run's hand-off of these two forks, the owner, 2026-12-04: "This build is unattended, why are you raising a question
to me?"

## The brief

### Goal

The 2026-12-04 fork sweep parked 32 F7 and 48 F8 on a brief clause that told writers to park a fork whose survivors
trip only veto 2 or 3, or that has no survivor. That clause contradicted the README's build-level fork rule, which
binds the run to the dClosedLoop execution plan's rungs 5 and 6
(`memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-execution-plan.md`, lines 912-945): rung 5,
the owner's standing ruling (ER:240, ER:388), takes the most capable option that passes veto 1 and fails only veto 3,
the goal bound or veto 2 outside the grant; rung 6 (ER:328) relaxes the weakest failing bound of a fork with no option
left, one at a time and lowest tier first, and runs M3 again. Nothing parks. Settle both forks under those rungs so
specs 32 and 48 grade READY.

### Items

The two specs, and no other: `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-32.md` and
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md`.

1. **32 F7** (which process calls `write_act_record` at the act's exit, under the lease holder's session id). The
   sweep refused (a) and (d) on veto 1 (`read_mint_authority` refuses a process with no `CLAUDE_CODE_SESSION_ID`
   under a live lease), (b) on veto 3, (c) on vetoes 2 and 3, and (e) on veto 1 (it misses the exit S7 and F2
   require). Re-read each refusal at HEAD; where (c), a node-writer arm on the record door like unit 63's on the refs
   door, passes veto 1 and fails only veto 2 outside the grant or veto 3, take it under rung 5 as the most capable
   survivor (or another option rung 5 ranks higher), and mark `widens: <the door's mint authority change>`.
2. **48 F8** (as which slug an item's ack, decision and owner answer post, and how an acked or expired item is still
   answered). The sweep found no option surviving veto 1 because F9's probe shows `BUILD_SLUG_RE` matches `project`,
   so `read_mailbox` reads it as `build:project`. Apply rung 6: name each failing bound, rank it by the plan's tiers
   (strongest a carried clause or an owner ruling the spec quotes; middle a v2 principle or policy key the spec cites;
   weakest a bound the spec writer added), relax the weakest one at a time and rerun M3 until an option survives.
   Equally open to you: an option rung 5 can take, such as the remedy the park names (`read_mailbox` tests the
   recipient words before the slug shape) built as part of this unit's own write paths, where that passes veto 1.
   Pick by M3 and say why.
3. Mark each in place: `RESOLVED (agent, 2026-12-04, delegated): (<letter>), rung <5|6>, <ruling ER:240|ER:388|
   ER:328>, <why>. widens: <value|none> · relaxes: <value|none>`. Replace the "Parked by the 2026-12-04 fork sweep"
   sentence; do not keep a park.
4. Fold the consequence into scope, files touched, acceptance and gates where the choice changes them, and drop a
   relaxed bound from the spec text. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and
   `**Deferred:**` line and every quoted clause token byte-identical.
5. Bump only `rev-<n>` once per spec, and add one revision-log line in its existing form, naming this brief
   `2026-12-04-prompt-TOOL-dWellOiledMachine-32-rung-sweep-brief`.
6. Return, per fork, the non-`none` `widens:` or `relaxes:` value with its `Surface`, or its `Bound` and `Tier`, and
   its `Reason`, so the main loop writes the departure record; return any ask or AMEND the choice needs.
7. Run `python tools/check-spec-tokens.py --spec <path>` on both specs and leave it printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades specs 32 and 48 READY; the token checker
prints no hit for either; each fork's mark names its rung and ruling.

### Gates

`python tools/check-spec-tokens.py --spec <path>` per revised spec. No merge bar or suite: the bar runs once, at the
close.

### Non-goals

No code. No spec outside the two. No fork the owner resolved is re-opened, no status word moves, and no unit is added
or retired here: an AMEND or ask a choice needs is returned, not made. No park.

### Limitations

Write only the two spec files. Commit nothing: the main loop commits the pass.

### Reuse

Each spec's own reuse section names its seam; unit 63's refs-door node-writer arm is the precedent for 32 F7's (c).
The re-ground's record
`memory/builds/dWellOiledMachine/build/2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck.md` holds the
as-built facts.
