---
name: rule-stated-with-no-check-that-fails
description: a principle, a constraint between two keys or another rule is added in prose with no check that can fail on its breach, so it binds nothing and nobody can see that it does not
kind: class
universal: false
cause: method
language: none
platform: any
from: none — names its review by build and round, not by a review record and finding
---

# A rule with nothing that fails on it

## Symptom

A design adds a rule: a principle's clause, a constraint between two keys, an ordering. It is stated
clearly, often in a Why column or a principle's last sentence, and every reader agrees with it. No check
names it, so a configuration or a kit that breaks it loads green, and the rule's presence reads as its
enforcement.

## Where it bit

The expansion round, 2026-10-16:
- `runtime.journal` had to be at least `review.loop.window-days`, stated only in the Why column of the
  catalogue in `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md`,
  while the preset check refused only a missing key or a value outside the key's own schema (review A's
  L7, review B's M19);
- P28 gained EX-1's rule that expansions meet only through the core, and no check in the chain could
  fail on one expansion using a point another declares (review B's M18).

It bit again in the answers fold, 2026-10-18 (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-answers-reviews-compared.md`): the `Gov-Session:`
trailer was to be written "as `trace.identity` says", and `runtime.act-auth` was to try api-key last, each with no check
that could fail. Both now name planted arms, seen red once built.

It bit again in the shape audit, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-shape-reviews-compared.md`). Seven rules of the
converged design had no check that could fail: P38's upgrade step for every adopter-visible change, P35's `not-local`
and `pruned` states, P34's rationale apart, three of P37's seven legs, the plan's claim that every hop of the cycle
closes, the `[docs]` rule over `help/`, and two settled owner answers no clause carried. Each now names its arm, the
step gate first.

It bit again in the last three folds' closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-folds-reviews-compared.md`). Five more: the step
gate's later classes joined with no build arming them; an edited render held at update with no planted case; a pinned
target that no edge check parses; `adopt.instructions`' no-overwrite and wiring promises with no fixture; and a
repository's own policy keys with no schema or reader.

It bit again in the night pass two's closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-night-pass-two-reviews-compared.md`).
`budgets.enforce`, read by every size gate, was proven on one file. The spike that arms the in-flight ledger never
planted the four end kinds it certifies. A bug class's gated mark, which takes it off review, was self-declared and
checked by nothing.

It bit again in the flow and roles adoption's closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-flow-adoption-reviews-compared.md`).
The flow and roles adoption's fixed set, its headline guarantee, had no check that refused an `amends` or a
`supersedes` touching it, only an exclusion. Its widened exclude refusals, its four new step-gate joins and FA-5's
every widening reported had no red case either.

It bit again in the owner's answers' closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-night-pass-two-answers-reviews-compared.md`).
The change feed's ordered, rebuilt-equal promise, the mirror's never-read-by-a-verdict invariant and the pass push's
freedom from the lander's lock each landed with no case that could fail.

It bit again in the tag grammar, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-flow-roles-adoption.md` `[renamed]`).
The grammar forbade a namespace word as a name's first segment, and nothing checked it: the tags research named three
policy keys that broke it and called renaming them free, and three days later four keys and every repository row's
owner segment still broke it. The core's shape check now refuses one, each rule planted red.

It bit again in the parked debt's closing review, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-parked-debt-reviews-compared.md`).
Both rounds' records said each clause was seen red, yet the relayed-consent rule, the stale acquisition, the
declared clock, the twice-reaped instance, the card's budget and the `review.max-rounds` ceiling had no plant
that only they could fail, and the static check's planted stage was one its completion half already caught.

It bit again in aDeferredReader's closing diff review, round 1, as items M3 and L1, 2026-11-28.
`help/policy.md` stated six rules for which specs carry a policy key, and none of the three
sub-cases `TOOL-aDeferredReader-1`'s fixture planted reached any of them, so each rule could be
dropped from `read_key_carriers` and the fixture stayed green. The carriers were promised
sorted, and the one disposed sub-case named a single path, so dropping `sorted` reddened nothing.
`TOOL-aDeferredReader-2` added one sub-case per rule and a two-carrier sub-case, each seen red with
its rule dropped.

It bit again in aDeferredReader's closing diff review, round 4, as item 1, 2026-11-30.
`read_spec_token`'s reading is two clauses: it skips fenced lines, and it stops at the fifth unfenced
line. Rev-7 certified both with one sub-case, `carrier-fenced-header`, seen red under one full
revert of the reading. Its plant's fenced line sat past the fifth line, so dropping the fence rule
alone left it green. `TOOL-aDeferredReader-1` rev-8 gave each clause its own sub-case, each seen red
with that clause alone dropped.

It bit again in round 5, as item 1, 2026-11-30. The README promised that a module resolved from any
other root reads as a Refusal, and the `kit-root-threaded` sub-case swapped one module's resolver,
check_policy's. The `design_lib` load resolves through policy's, so it could drop its kit and the
sub-case stayed green. `TOOL-aDeferredReader-1` rev-9 swaps both modules' resolvers.

It bit again in dSettledFork's closing review, as M4, 2026-12-21
(`memory/builds/dSettledFork/reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md`).
`check_hold_decision` still let an untailed `veto 2` or `veto 3` row hold a READY ask until a later
pick, for a record written before picks. `--park` had stopped writing untailed rows, the diff rewrote
every arm that parked one, and no arm planted one by `printf`, so deleting the branch or the pick that
settles it left the suite green. `TOOL-dSettledFork-8` planted the row and its settling pick, each seen
red with its line deleted.

It bit again in dBridgedDrive's closing review, round 2, 2026-12-25
(`memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2.md`). A plant said
`gov_tag.py --gc` collects what an outside kit built, which is two tables, and counted one. With the delete of
the other taken out it stayed green. `TOOL-dBridgedDrive-1` counts both, before and after the collection.

## The fix

- A rule lands with the check that fails on its breach, named in the same commit: a pair rule in the
  preset check, a principle's arm in the layer check.
- The check is seen red on a planted breach before it counts.
- A rule with no check yet names the gap that owes one.
- Each rule a help page states for a check names, where the check's kit restates the rule, the
  fixture sub-case that reds when the rule is dropped, and that sub-case is seen red with the rule
  dropped from the code.
- A documented output order has a sub-case of at least two items, seen red with the ordering undone,
  since one item prints the same in any order.
- A rule made of several clauses gets one sub-case per clause, each seen red with that clause alone
  dropped from the code. One full revert of the rule does not count, because it reds every clause's
  sub-case at once and cannot show that any one of them pins its clause.
- A verb change that makes a row shape unwritable through the verb owes a `printf` plant for every
  reader branch that still accepts that shape.

It has no machine gate yet: dDeclaredLoop's preset check owes the pair rules, and dOrderedCharter's
layer check owes EX-1's arm (`gap-found-17`).

Related: `armed-but-unreachable-rule` is a rule whose check exists but cannot fire.
