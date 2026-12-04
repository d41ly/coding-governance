# Revision — aLoweredFloor: TOOL-aLoweredFloor-3's forks F1 and F2 answered by the owner, and unit 7 added

**Serves:** research TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-3

## The prompt

> Add path sets too

> No sample (Recommended)

The owner's answers to TOOL-aLoweredFloor-3's forks F1 and F2, asked under `/build` on 2026-12-02.

## The brief

### Goal
Resolve TOOL-aLoweredFloor-3's fork F1 with option (b) and F2 with option (b). The reuse population of TOOL-aLoweredFloor-3 stays the legs that declare a `guard`. A new unit, TOOL-aLoweredFloor-7, adds a key-only path set for unguarded legs under the descriptors' `reads` key, which the guard pass never reads, declares it for a first population, and proves each declared set. The lineage mode takes no soundness sample.

### Items
1. TOOL-aLoweredFloor-3, section 8: F1 resolved (b) and F2 resolved (b), each with the owner's answer quoted; the section then holds no open fork. A revision-log line names this record by its file stem; rev bumped. Its hands-off edge to TOOL-aLoweredFloor-7 is declared.
2. TOOL-aLoweredFloor-7, a new Tier-2 spec, ordered after TOOL-aLoweredFloor-3 and TOOL-aLoweredFloor-6: the key-only path member of the `reads` key, its rendering by `tools/run-gates/leg_factory.py`, its conformance arm, the adopter row govkit writes, and the key composition of TOOL-aLoweredFloor-3 reading it for an unguarded leg in place of the whole-tree fingerprint.
3. TOOL-aLoweredFloor-7 names its first population by leg, chosen by measured seconds from aDietedBar's leg table, and for each leg a proof that the declared set covers what the leg reads: a test that a change to each declared input invalidates the verdict, and a test that an undeclared input the leg reads is detected or impossible. A leg with no proof stays keyed on the whole tree.
4. TOOL-aLoweredFloor-7 states its before-figure and expected after-figure, and what its check does not check.

### Acceptance
TOOL-aLoweredFloor-3's section 8 carries no unresolved fork. TOOL-aLoweredFloor-7 is a conforming spec whose every declared path set has a named proof, and a planted violation in a declared input still reds through a cache hit's absence.

### Gates
The spec writer's three gates. No suite run.

### Non-goals
No soundness sample under lineage. No path set for a leg whose reads are not proven. No guard added to any leg: the path member keys reuse and never scopes a run.

### Limitations
No bar, pass leg or suite runs while another bar holds the node. A too-narrow path set returns a stale green; the main-push tier re-running without reuse across a base move is the backstop.

### Reuse
The key composition TOOL-aLoweredFloor-3 extends in `tools/run-gates/run-gates.sh`; the `reads` key and `tools/run-gates/leg_factory.py`; `tools/run-gates/py_reads.py` for a python leg's import closure.

## Owner confirmation

Asked: Lever 3 (verdict reuse): only 11 of 128 default legs declare a guard (a path set), so reuse keyed on declared inputs saves at most ~39 s of wall, not the plan's ~180 s (PINNED). Extend it to unguarded legs by adding authored path sets?
Answer: Add path sets too

Asked: Lever 3: under lineage reuse (the push's full bar), nothing detects an undeclared non-import read until the post-merge full bar. Make lineage reuse re-run a random quarter of reusable legs as a soundness sample?
Answer: No sample (Recommended)

Asked: Lever 4 (spawn budget): the fix the spec proposes makes fork-count.sh strip CLAUDECODE from the commands it traces, so check-unattended.sh (which carries your slow-suite opt-in block) runs inside this default bar leg under an agent with no grant. Approve that?
Answer: Approve the scrub
