# TOOL-aLeanOrder-1 — the fix pass of closing review round 2

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

The review is `memory/builds/aLeanOrder/reviews/2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round2.md`: no blocker, H1, M1 to M5 and L1.
M5 is the ledger's, and the main loop mends it. This brief decides the others. Where it and the review name different fixes, this brief wins.

## H1 — the run's window comes from the door

The verb `owner-question` of `tools/roles/handoff.py` answers for the build it is handed, so it reads that build's run itself. The printed line of the order
stays as it is, and the role texts, `tools/runtime/owner_items.py` and the order all get the right answer from one place.

- With `--build` and no `--since`, the verb reads `phase`, `session` and `lease-utc` under `## Run facts` of `<memory root>/builds/<slug>/RUN.md`.
- It takes `lease-utc` as the start only where all of these hold: the file exists, the phase is none of `HELD`, `LANDING`, `LANDED` and `ABORTED`, `session` is the
  session that asks (`--session`, else this process's own), and `lease-utc` has the shape `--since` takes.
- In every other case the answer is what it is today. An explicit `--since` wins, and nothing is printed about the choice beyond the source line, which names the start already.
- One small helper in `handoff.py` holds this, with a docstring that says what it does not check: that a run whose record still reads live is running.
- `tools/unattended/unattended.sh#read_owner_question` keeps passing both flags and is not edited.
- `tools/roles/README.md`, "Who answers an owner question", gains one sentence for it.

Cases for arm 41, beside its attendance cases, each seen red first: a live run of the asking session whose newest turn is the owner prompt that launched it, older than the
lease, answers `resolve`; an owner turn after the lease answers `owner`; the same file at `HELD`, and the same file with another session, answer as with no file.

## M1 and M2 — the Readers clause

The clause in the Scope line becomes:

```text
  An item that retires, removes or replaces a backticked name adds `**Readers:** by name: <each file or name that spells it, in backticks, a path with no #symbol, or READER NOT IN TREE and why> by value: <each reader of its value, in backticks, or NO VALUE READERS and why>`.
```

Arm 79 fills it both ways: the first alternative of each half, with backticks only where the text asks for them, and the `NO VALUE READERS` escape.

## M3 — an open fork at the dispatcher

`help/roles.md` step 5 and `tools/roles/README.md` say this in place of the sentence that an open fork is never the dispatcher's:

```text
For a fork it left open, which `summary` names, ask `handoff.py owner-question --kind fork --build <slug>` again. On `resolve`, settle it by `principle.p18` with its record. On any other answer it is the owner's.
```

## M4 and L1 — the arm

- Arm 79 takes the `owner-question` command out of the Open questions line of the rendered order, runs it in the fixture, and requires exit 0 and `<answer> · <source>`. Seen red
  with a wrong `--kind` value and with `--build` misspelled.
- `blocked` also requires "with `authored` empty" and "`summary` still ends with the owed command". `open` requires "name it in `summary`". Each seen red with its phrase cut.

`FLOOR_ASSERTIONS`, the comments of both arms, the row in `memory/project/shell-role.txt` and a third widen record follow. No suite and no bar is run.
