# Brief — aScoutedSeam: candidate-side tables and a divergence verdict, tested on a fresh visual and convention held-out set

**Serves:** research TOOL-aScoutedSeam-3

## The prompt

> Now, let's tackle the two unsolved cases. What is the hypothesis for the improvements to have them solved?

> yes, start it. One important note - out larger goal with this and previous tests is to develop a SYSTEM for running deterministic workflows, hand-off work between them, and keep agents oriented to help me solve their work better. So the end result is better understanding how to shape agent workflows better and principles of handing off work.

## The brief

### Goal
Test two workflow-shaping principles that the two unsolved tuning cases point to. The aim is to
confirm, refute or bound each principle for the workflow system, not to solve two cases.

- **H1, candidate-side enumeration.** A deterministic table of the tree's existing candidates for a unit,
  grouped by kind (here, field controls by value type), turns the agent's lookup into a join.
- **H2, the verdict vocabulary bounds what is found.** A closed verdict set with no slot for a defect
  class hides that class. Add a `diverges` verdict, fed by a deterministic census of sibling
  conventions: value distributions across siblings, and repeated style recipes.

Both principles are P2 and P3 of `2026-10-19-build-TOOL-aScoutedSeam-3-3-agent-prompt-principles.md`,
applied to the candidate side and to the verdict set.

### Items
1. **A held-out visual and convention set, mined and frozen first.** It holds 6 to 8 cases from the
   inCMS and NicoCares repositories, each with objective evidence and ground truth verified at the
   parent. The classes are:
   - a typed value given a generic control;
   - a new instance departing from its siblings' convention;
   - a style recipe or design value rebuilt rather than reused.
   
   The set is committed before any instrument or prompt changes. No outcome on it is read to change
   anything.
2. **Two deterministic instruments.**
   - The per-type control table.
   - The sibling-distribution census and recipe matcher.
   
   Before any agent runs, each is checked for whether it surfaces its target seam on the two tuning
   cases (c02, c11). The check is recorded either way.
3. **Three arms, each changing one thing,** all at `medium` with the card:
   - T1 plus the control table;
   - T1 plus `diverges` and the census;
   - T1 plus both.
   
   They run on the tuning set, the first held-out set and the new held-out set. One blind judge pass
   grades them. The strict figure and a looser "covers an item that alone undoes the reinvention"
   figure are both computed uniformly for every case.
4. **A record that states the result as principle findings first** (P2 and P3 confirmed, refuted or
   bounded, and any new principle), with case scores second. Confirmed principles are folded into the
   principles record and the gov-session handoff.

### Acceptance
- The new set is frozen and committed before item 2.
- Each instrument's surfacing check is recorded.
- One judged table covers every arm on all three sets.
- The principle findings are recorded and folded.

### Gates
memory hygiene · spec tokens · build README slot contract · lexicon naming predicates (for any `.py`)

### Non-goals
- No writes to the inCMS or NicoCares repositories.
- No product code under `tools/`.
- No tuning against either held-out set.

## Owner confirmation

Asked: "Shall I start with step 1, mining and freezing the visual held-out set?" after H1 and H2 and the
four-step test plan were laid out.
Answer: "yes, start it", with the larger goal quoted above.
