# Brief — aLighterUnit: four changes to how a build is run

**Serves:** research TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4
**Caused-by:** TOOL-aCountedHours-25

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-22, after the review aCountedHours. The session that holds that conversation gave this build its four asks.

## The brief

### Goal

Four changes to how a build is run, so that a unit pays for one spec when it is due and for at most two commits. The first two
carry out owner rulings of 2026-12-22. The rows named below are in
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.

### Items

They share the method text, so they build in this order, one after another.

1. **TOOL-aLighterUnit-1, order 1, Tier-2, closes TOOL-aCountedHours-17** (rows 15 and 47, RULED). A repair of a just-built unit,
   or a closing-review finding below a blocker, is a fix pass with a short record and no spec. A blocker still gets a unit.
   Scope that lands on main later joins a later build. The charter's `[spec]` practice and
   `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` say the same thing, and so does every
   other live text that states what becomes of a finding.
2. **TOOL-aLighterUnit-2, order 2, Tier-2, closes TOOL-aCountedHours-16** (row 14, RULED). Only units whose parents are built or
   being built are specced in full. A later unit keeps a short scope. The method and the harness follow it.
3. **TOOL-aLighterUnit-3, order 3, Tier-2, closes TOOL-aCountedHours-6** (row 3). One records commit per unit. The method, the
   verbs and the harness ask for at most two commits a unit outside its fix passes, and no gate forces a third.
4. **TOOL-aLighterUnit-4, order 4, Tier-2, closes TOOL-aCountedHours-20** (rows 25, 26, 27 and 36, the text part). One line in
   each role's Return section says that the answer is JSON. One co-author line everywhere. The status change the write guard
   refuses leaves the builder prompt. The kickoff note names the worktree route the harness uses. Each is checked against the
   tree first, because aCountedHours changed some of these texts this week, and a text already right is left alone.

### Acceptance

- Each unit's ask in `memory/builds/aCountedHours/BACKLOG.md` states its own observable end, and each is met.
- 1: a search of the live texts finds none that orders a unit or a spec for a finding below a blocker, or for a repair of a
  just-built unit.
- 2: over a fixture roster, the harness orders a spec for a unit whose parents are built or being built, orders none for a
  later unit, and still hands out the units that are ready.
- 3: every commit the texts order for one unit is listed, with the gate that needs it, and the list has two entries.
- 4: each corrected text is shown before and after, and each claim that a text was already right names the line.

### Gates

The legs over the files each unit touches run after each unit. The full bar runs once, at the end.

### Non-goals

- Reopening either ruling.
- `--check-specs` naming forked and deferred specs, which fix-driver builds, and `check-spec-tokens.py --help`, which
  fix-text-checks builds. The spec of unit 4 says that both are left to them.
- A new policy key, a new gate or a new record kind, unless a ruling cannot be carried out without one.
- The commits a fix pass makes, and the commits a landing makes.

### Limitations

- Owned by sibling sessions: `tools/workflows/tier2-review.js`, `tools/roles/handoff.py`, `tools/hooks/scratch-guard.js` and
  `tools/unattended/unattended.sh`. A change there is made only where a ruling fails without it, is kept to the lines it needs
  and is named in the report.
- The live build dFurnishedOrders also edits the method template, the charter and the role agents. Edits stay local to the
  lines that must change, and no text moves that does not have to.
- `AGENTS.md` is generated. The practice catalogue, the deploy answers or the kit it comes from changes, and it is re-rendered.
- The method, the protocol and the role files stand close under their size budgets. A longer sentence is paid for beside it.
- Suites run only on the owner's typed opt-in, so no pass runs one. The ones owed are named.
- The shipped kits spell no install path of this repository.

### Reuse

- The fix pass exists: aCountedHours ran its closing-review repairs that way, with a `red-fix` or `deviation` record and no spec.
- `--plan` already derives which units may start, from order, edges and declared files.
- The fold verb of the memory-tree kit and the `fold` field of the unit harness's return.

## Owner confirmation

Asked: the findings of the review aCountedHours, each with a fix.
Answer: Start all fixes that can run in parallel, dont wait
