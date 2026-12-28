# Spec brief — PLAY-aKeenWhetstone-1: the methodology record

**Serves:** research PLAY-aKeenWhetstone-1
**Caused-by:** PLAY-aKeenWhetstone-1

Tier 2. Order 1. Sources: the run brief beside this file, and the research record
`memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md`.

## What the unit makes

One file, `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md`: the single
comprehensive methodology the owner asked for. It is a design record. It binds nobody until a later build ships
it, and it says so in its first lines.

## What it holds, in this order

1. **Scope.** What counts as an improvement: more compact, more efficient or faster, with behaviour unchanged.
   What does not: a feature, a bug fix, a rename for taste, a style pass.
2. **Rules the evidence supports.** Each rule one line, its E or G rows beside it. At least: measure before
   changing; one improvement per commit, never mixed with a feature; green tests are not proof; a speed claim is a
   difference between intervals; keep it small; look where change is frequent; stop at a bound; keep the losses;
   an improvement never repairs or removes a check that would judge it.
3. **The cycle.** Notice, qualify, predict, change, prove, keep or drop, learn. Each step states what it takes in,
   what it hands on, who does it (a command or an agent) and what ends it.
4. **Classes of improvement.** A table: class, signal that finds it, proof it needs, usual gain, main risk. At
   least: dead code, true duplication, needless process spawns, repeated reads or parses, algorithmic cost,
   verbose code, stale flexibility. Deliberate inline copies between kits are named as not a finding (G9).
5. **The proof standard.** Old against new over the same inputs, planted inputs that make the output change
   included; repeated paired timing with intervals; the suites the change can reach; the anti-gaming rule (E5):
   no cache that outlives a run, no change to the test or the timer.
6. **Authority.** The strictly beneficial test of protocol section 11 as the no-owner boundary, and what always
   goes to the owner: a public surface, a gate or its threshold, a security, data or write surface, a behaviour
   change however good.
7. **What makes the process itself fast and efficient.** The cost model: when an agent is worth starting; cheap
   signals first; never look twice at bytes already looked at; share the bar the change already pays for; a budget
   per build; stop on a dry spell.
8. **Measures and stop rules.** What the process reports about itself, and the reading at which it switches a
   class, or itself, off.
9. **How it can fail**, each failure with the rule that catches it.
10. **What is unknown**, and which part of the trial answers it.

## Limits

- Every external claim links its source from the research record; no claim is added from memory.
- A figure the research record marks abstract or summary keeps that mark.
- It names no plan as the winner: the trial decides that.
- Plain words, short sentences, at most 24 KiB (PINNED here).

## Acceptance to spec

Each of the ten sections present and non-empty; every rule carries a row id that resolves in the research record;
every link in it appears in the research record; the class table has a proof for every class; the size cap holds.
A small checker under `build/` that exits non-zero on a planted break of each is welcome and is not product code.
