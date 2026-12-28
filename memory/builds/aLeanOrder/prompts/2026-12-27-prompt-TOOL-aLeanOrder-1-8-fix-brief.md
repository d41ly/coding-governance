# TOOL-aLeanOrder-1 — the fix pass of closing review round 1

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

The review is `memory/builds/aLeanOrder/reviews/2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round1.md`: no blocker, H1, M1 to M5 and
L1 to L5. L4 and L5 are miscounts of the results record, and the main loop has mended them. This brief decides every other one. Where it and
the review name different fixes, this brief wins.

## The texts of `tools/roles/handoff.py`

Each line below replaces the line of `CLOSING_TEXT` or `BUDGET_TEXT` it names. The rest of both texts stays byte for byte.

L1, the Header line:

```text
- **Header**: the status OPEN becomes SPECCED and the date becomes today's. Nothing else on that line changes.
```

M3, added to the end of the Scope line, as a second line of the bullet:

```text
  An item that retires, removes or replaces a backticked name adds `**Readers:** by name: <what spells it, or READER NOT IN TREE and why> by value: <what derives from its value, or NO VALUE READERS and why>`.
```

M2, added to the Gates line after its first sentence. `%(legs)s` is the gate manifest beside the kit, `lib.GATE_MANIFEST`, rendered as the checker's path is:

```text
Where it prints none, or refuses because every path is new, name one leg of `%(legs)s` that grades the change. A leg with no guard will do, and the line is never empty.
```

H1, in place of the Open questions line and its shape. `%(handoff)s` is this file's own path, rendered as the checker's is, and `%(slug)s` the build:

```text
- **Open questions**: `none`, or one bullet a fork, its options ranked most feature-rich first. Before you settle one, run `python %(handoff)s owner-question --kind fork --build %(slug)s`.
  Where it prints `resolve`, the first option is the pick:
  `- **F1** — <question> (a) <option>. (b) <option>. RESOLVED (agent, <date>, delegated): (a) — <why>. options: (a) > (b) · pick: (a) · admitted-by: principle.p18`
  On any other answer, a refusal too, the fork is not yours: leave it open, and name it in `summary`:
  `- **F1** — <question> (a) <option>. (b) <option>. Recommended: (a) — <why>.`
```

The answer is asked for by the writer and not read at render, for two reasons. The owner can attend or leave between the two, and both routes
of a framed order have to render one text. The call is owed only where a fork exists.

M4, the return object: `"establishes": []` becomes `"establishes": [<rows by the schema below, or none>]`, and this sentence follows the object on its own line:

```text
A handed fact you found false and worked past is a `repair` row there.
```

M1, the second sentence of `BUDGET_TEXT`:

```text
At call 30 stop, leave what stands in the file, and return with `authored` empty and the unit in `refused` as `<unit> · blocked: <what is missing and what it needs>`. `summary` still ends with the owed command.
```

## The helper

L3's untested clause: take `not unit` out of the condition. `resolve_unit_spec` finds nothing for None, which gives the same answer. Arm 79 gains a
`no-unit` case that renders with the unit None and compares as the other cases do.

## The tests

- M5: `fill` in arm 79 reads all six form lines and fails where one is absent. The Files touched bullet comes from its line. For the Gates line the arm
  runs the command the text prints over a tracked path of the fixture and requires exit 0, takes a leg by the text's rule, and places the `New arm:` shape with
  `AC1` as its id. One touched file has no guarded leg, so the empty case is the one that is graded, or both are.
- H1: the open shape, filled, passes check 12 at SPECCED and is refused at CLOSED. The settled shape passes at CLOSED, as today.
- M3: a scope item that retires a backticked name, with the clause the text gives, passes `check-memory-hygiene.sh --only 25 --spec`, and without it is refused.
- M1, M4: one assertion that the budget text names `refused`, and one that the return object does not fix `establishes` as empty.
- L1: the scaffold's header date is moved to an earlier day before the fill, and the filled header carries today's.
- L2: one assertion that the shipped role source holds both sentences that hand the decision to a complete order.
- Every new case is seen red on its staged break, run as the arm alone. Do not run the suite: the owner has not opted in.
- `FLOOR_ASSERTIONS`, the arm's comment, its "WHAT IT DOES NOT CHECK" list and the suite's row in `memory/project/shell-role.txt` follow, with a second widen record.

## The pages

`help/roles.md` step 5 and `tools/roles/README.md` say in one sentence each what the dispatcher does with a unit returned in `refused` as blocked: it
reads what is missing, supplies it, and sends the same agent on. They also say that an open fork in `summary` is the owner's to settle.
