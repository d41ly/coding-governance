---
name: route-names-an-output-its-actor-never-emits
description: a designed route or witness names an output, exit class or record that its actor never produces on that path, so the route is dead or waits forever
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-10-16-review-PLAY-dClosedLoop-1-fold#H1, 2026-10-16-review-PLAY-dClosedLoop-1-fold#H2, 2026-10-16-review-PLAY-dClosedLoop-1-fold#M1, 2026-10-16-review-PLAY-dClosedLoop-1-fold#M9
---

# A route reads what its actor never writes

## Symptom

A design record routes an item on an outcome, or proves it by a witness, that the named actor does not
produce where the route sits: a line the tool prints only on another branch, an exit class it never
returns there, a record it writes only on another path, or a result it starts and never collects. The
table reads well, because each word is something the tool does somewhere.

## Where it bit

The fold of the layer reviews, 2026-10-16, in
`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md`; the fold's
closing review (`memory/builds/dClosedLoop/reviews/2026-10-16-review-PLAY-dClosedLoop-1-fold.md`, H1,
H2, M1, M9) caught four:
- `test.flakes` hung off the green verdict, but `tools/run-gates/run-gates.sh` prints
  `nondeterministic · <leg>` only on a run it has already turned red;
- exit 4 of `tools/push-main.sh` was routed to the post-merge bar's verdict, though that exit starts
  no bar and writes no marker;
- every exit 1 went back to Test, though one exit 1 comes after a landed push;
- `--land` was said to push the prepared merge and nothing else, though its race path re-prepares
  and pushes again.

The follow-up round (`memory/builds/dClosedLoop/reviews/2026-10-16-review-PLAY-dClosedLoop-1-fold-followup.md`) found the class
again inside those fixes:
- the `nondeterministic · <leg>` line prints only for a cached-green leg that a reuse run samples, so
  Test's declared invocation never sees it (H1);
- `check_slug_claimed` was cited as a compare-and-swap lock, though it only reads the local clone (H2);
- the lander's marker, the post-merge start and the last-verdict file are each missing or overwritten
  on paths the routes took as covered, and `post-merge.sh`'s REFUSED had no route (M1, M2, M3);
- a release item was to mark messages in a snapshot already committed (M9).

The expansion round's two reviews (`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-expansions-reviews-compared.md`) found four more in its design:
- `release-verify-failed` named the release record as its producer, though that record was written
  only on a green verify;
- a remote red under `GATE_POST_MERGE=ci` was said to reach the pre-push hook, though only the local
  post-merge bar publishes the bar-red ref;
- the cadence-items point required a host key that distribution's programs never named;
- DI-1's "source, 0 behind" was a reading `kits.currency` had no arm to produce.

It bit again in the owner's answers' closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-night-pass-two-answers-reviews-compared.md`).
The attended queue held a call for as long as the spike shows a hook can hold one, and no spike case measured the
hold. A fan larger than its share waited for room it could never have.

## The fix

Before a route names an outcome, read the actor's code on that path:
- name the run outcome and the invocation env under which a printed line appears, and cite the
  evidence test that runs that env;
- check every exit class against the actor's exit lines, its early `return 0` paths, and its retry
  and loop paths; a class split by a probe states the probe's own failure and its route;
- give every witness its carrier and the code that writes it, such as the verdict file
  `tools/run-gates/post-merge.sh` writes; a witness read from a shared slot is keyed by the SHA or run
  it witnesses, and every value its writer can write, refusals included, has a route;
- cite a function as a lock or a claim only with the write it performs and the ref it writes; a
  read-only probe is a pre-check;
- give each policy value that changes a route a witness that value produces, and send a re-entry to
  the item that reads the state the route just changed;
- name the item that writes into a record, and check that it runs before the record is committed;
- where a fix needs a tool's own enumeration, state the contract and leave the enumeration to the
  tool's owning build, since enumerated internals are where the follow-up round's findings sat;
- let a witness join only records written by its own item or an earlier one (the library round's review, M3);
- name the item that lands a default-branch file a Deploy item writes after `deploy.land`, and let
  its witness read the landed SHA (the library round's review, M6).

It has no machine gate yet, because a design record's routes are prose. The join that dDeclaredLoop
owes over the step definitions (`gap-flow-15`) grades routes against the transition table, not
against an actor's code, so this entry is the guard until a route is declared as data.
