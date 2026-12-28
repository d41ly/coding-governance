# TOOL-aLeanOrder-1 — the last pass: the fork line, and two role texts trimmed to their old size

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

No review finding opens this pass. The main loop's replays and the leg `roles catalogue` do.

## The fork line

The six specs of the large held-out task written before rev-2 stated two to five forks each. The three written over the rev-2 and rev-3 texts stated none, and settled the same choices in the
design. The line says what a writer loses by raising a fork, and never that it has to. In `CLOSING_TEXT` the first line of the Open questions bullet becomes this one, and the four
lines under it stay:

```text
- **Open questions**: one bullet a fork, or `none`. A fork is a choice you cannot derive from the goal, the code or the records. State each one here, never in the design alone, its options ranked most feature-rich first. Before you settle any, run `python %(handoff)s owner-question --kind fork --build %(slug)s`, once.
```

The definition is the role text's own. A first wording, "a choice the brief leaves open and another writer could settle otherwise", brought the forks back and also raised one that the code
answers, so it was dropped.

Arm 79's `open` also requires "never in the design alone", seen red with it cut.

## The role texts

`check_roles.py` R5 refuses a role that is over its budget and has grown, and both roles this unit edits are and have. The budget is the owner's to raise, so the texts are
trimmed until neither has grown since the base, and both budgets go back to their values there, 29265 and 14019. No rule is dropped and none is added. The two trimmed sources are written by the
main loop and are taken as they are. `render_agents.py --write` renders them.
