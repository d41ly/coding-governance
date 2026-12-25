# TOOL-dMendedMail-14 — the review fold's `at-bound` route ends the program, so the dispose and fold cycle is gone

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 3 · advances TOOL-dPlacedRequest-110 TOOL-dLandedOwners-5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-14-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-14-acceptance-ledger.md) | journal | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-14-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-14-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-14-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-14-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-14-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-14-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-14-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-14-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

gov's loop definition says a review whose round bound is spent goes back to disposal, which may order a
fold again, forever. The unattended driver already refuses that second pass. This unit points the
`at-bound` route where the code goes, the program's end, so the definition states the bound the driver
enforces and the termination check reads no cycle there.

## 2. Scope (IN)

- **S1** — In `tools/loop/loop.toml`, the `item.review.fold` row routes `at-bound` to
  `stand-in:{prefix}/unattended/unattended.sh`, the target its `released` outcome already names. The
  row's outcomes, its other routes and its `draws` stay as they are. Observed by AC1, AC3.
- **S2** — A comment above that row states the bound and names the driver function that enforces it, in
  the words §4 "The change" gives. Observed by AC3.
- **S3** — The driver's one terminal round per subject, the bound S1 relies on, is observed as it stands
  and is not edited. Observed by AC2.

## 3. Non-goals (OUT)

- `tools/loop/termination.py`, its rules and its pending-list grading. No set-aside class is added.
- The pending row for this cycle in `tools/loop/termination-pending.txt`. TOOL-dMendedMail-6 owns that
  deletion.
- `tools/loop/budget.py`: no cause joins `CAUSES`, and `CONTENTION` is untouched.
- The driver and the harness. The bound is already in `tools/unattended/unattended.sh`.
- The four test cycles, which TOOL-dMendedMail-15 bounds. No mechanism serves both units. This one
  writes the `item.review.fold` row and the comment above it, and no `item.test.` row, so the two edits
  to `tools/loop/loop.toml` touch no common line and land in either order.
- The spec of TOOL-dDeclaredLoop-50, whose fork F10 chose today's route. It is CLOSED and stays frozen;
  this unit is the correction built on top of it.

### Edges

- **hands-off** `TOOL-dMendedMail-6` — the deletion of this cycle's pending row, safe once S1 lands

## 4. Design

Every claim about code below was read at `e0f261ed` on 2026-12-23.

### Can `at-bound` return `fold` again?

In the definition, yes. In the code, no.

**The definition.** `item.review.dispose` routes `fold` to `item.review.fold`, whose `at-bound` route
re-enters `item.review.dispose` (`tools/loop/loop.toml@e0f261ed:2297`,
`tools/loop/loop.toml@e0f261ed:2309`). Only `next-round` carries a draw, so
`tools/loop/termination.py#derive_counted_graphs` keeps both edges and the cycle is real there.

**The code.** `at-bound` stands for the driver's BOUNDED and CEILING states, by the outcome table of
TOOL-dDeclaredLoop-50's spec. No tool emits the word: in the shipped tools it is spelled in
`tools/loop/loop.toml` alone. Three facts of `tools/unattended/unattended.sh` close the way back:

1. **One terminal round per subject.** `review_state` answers BOUNDED at the subject's round bound and
   CEILING past `review.max-rounds`. `verb_review` writes that word on the round's row. From then on
   `check_review_ended` finds it, and both `verb_review` and `run_trigger` refuse the subject by check
   37 and write nothing. A second disposal of the same subject has no row to stand on.
2. **The terminal row disposes everything at once.** `check_spec_exit` refuses an exit whose folded and
   promoted counts fall short of its confirmed findings.
3. **A `fold` exit leaves nothing to promote.** The same function derives `promote` wherever one
   finding is promoted, and `fold` only where none is. Where the exit's rule folds nothing,
   `check_exit_fold` refuses `fold` outright. TOOL-dDeclaredLoop-50's F10 sent `at-bound` back to
   disposal to promote the new mechanism. That promotion is the `unit` outcome disposal already took in
   the same pass, through build row B10.

So the second pass is unreachable once the bound is spent, and the route is wrong rather than unbounded.

**What this does not cover.** An attended harness call reaches no driver and records no round. It
answers CONVERGING at any blocker count above zero and CONVERGED at zero
(`tools/workflows/unattended-build.template.js#writeRound`). It never reads BOUNDED or CEILING, so
`at-bound` does not arise there. Its repeat is `next-round`, a different cycle, which this unit leaves
as it is. A later generation of the spec-audit chain is a fresh subject that enters at
`item.review.trigger`, and `review.spec-audit.chain-ceiling` holds it for the owner.

### The designs compared

| Design | True in the definition | True in the code | Verdict |
|---|---|---|---|
| (a) `at-bound` routes to the program's end, as `released` does | the edge is gone, so the cycle is gone | yes: the subject is terminal and its row disposed every finding | picked |
| (b) `at-bound` draws `review-round` | the edge is set aside as counted | no: nothing draws there | rejected |
| (c) `at-bound` routes to `transition` | the edge is gone | no: a `fold` exit promoted nothing, so no state move is due | rejected |
| (d) `at-bound` folds into `released`, one outcome fewer | the edge is gone | yes | rejected |
| (e) a new set-aside class in `termination.py` for a terminal outcome | the edge is set aside | the mark would restate `check_review_ended` | rejected |

- **(b)** marks a draw no code makes. `verb_review` draws `review-round` for a round after a subject's
  first, or for a later chain generation, and under the default `review.design.rounds` of `one` the
  first round is already BOUNDED. A spec subject's exhausted draw is also let through, so the budget
  would not stop the pass even if it were drawn. `tools/loop/termination.py` says it cannot check that
  a `draws` mark is true, so the false mark would pass.
- **(c)** needs a second build row beside B10, since `tools/loop/loop_table.py` refuses a cross-step
  route no build row covers. It would move the build to `designing` for a promotion that did not happen.
- **(d)** loses a fact. `released` is a subject that met its target, and `at-bound` is one that ran out
  of rounds. A reader of the witness wants both.
- **(e)** adds a rule to the checker for one row, and weakens the check this build may not weaken.

The pick is derived from the code, so §8 holds no fork: (a) is the only design true in both places that
keeps the outcome set.

### The change

The comment and the one changed line of the row, in `tools/loop/loop.toml`:

```toml
# The dispose and fold pair runs once at a spent round bound. The unattended driver records one terminal
# round per subject, which disposes every finding, and its `check_review_ended` refuses another, so
# `at-bound` ends the program as `released` does and never re-enters item.review.dispose (TOOL-dMendedMail-14).
[[item]]
tag = "item.review.fold"
routes = { next-round = "item.review.trigger", released = "stand-in:{prefix}/unattended/unattended.sh", at-bound = "stand-in:{prefix}/unattended/unattended.sh", probe = "stand-in:{prefix}/loop/probe.py" }
```

The row's other keys sit between `tag` and `routes` unchanged. The target passes
`tools/loop/loop_lib.py#check_program`, which admits a stand-in, and it owes no build row, since it is no
cross-step route.

### What the check reads after it

Measured on 2026-12-23 at `e0f261ed`, with this cycle's row taken out of an in-memory pending list and
the route changed in memory: gov's counted graphs went from 14 cycles to 13, and the `counted` finding
naming this cycle went away. No new finding appeared, and `item.review.dispose` and `item.review.fold`
stay reachable, from `item.review.report` and from disposal's `fold`.

Between this unit and TOOL-dMendedMail-6, `python tools/loop/termination.py check` still exits 1 on the
row, which is stale already because its build landed. That is expected here.

### The second-pass probe

AC2 runs this script from the repository top, with an empty scratch directory as its argument. It copies
the four kits the driver reads, opens one run, and disposes one spec subject by `fold` at its bound.

```bash
k=$PWD/tools; t=$1; mkdir -p "$t/tools" "$t/memory/builds/tFix"
cp -r "$k/unattended" "$k/memory-tree" "$k/loop" "$k/policy" "$t/tools/"; cd "$t" || exit 2
unset GOV_REMOTE GOV_DEFAULT_BRANCH
printf 'MEMORY_ROOT=memory\nSPEC_FOLD_CUTOFF="2026-11-01"\n' > .unattended.conf
git init -q -b main .; git config user.email t@t.test; git config user.name t
git config core.autocrlf false; git add -A; git commit -q -m conf --no-verify
printf '# tFix\n\n## Run facts\nphase: RUNNING\nwitness: abc\nbase: %s\n\n## Parked\n\n' \
  "$(git rev-parse HEAD)" > memory/builds/tFix/RUN.md
git add memory; git commit -q -m record --no-verify
d=tools/unattended/unattended.sh
fold() { # folded · promoted
  bash $d --review tFix --subject S1 --verdict BLOCKED --blockers 2 --highs 0 --minors 0 \
    --folded "$1" --promoted "$2" --disposition fold; echo "exit $?"; }
fold 1 1; fold 2 0; fold 2 0
bash $d --trigger tFix --subject S1 --cause owed; echo "exit $?"
grep -c 'review · item S1' memory/builds/tFix/RUN.md
```

### Files touched (estimate)

- `tools/loop/loop.toml`

## 5. Production-readiness checklist

- security — N/A: a route value and a comment; no input, write path or grant moves.
- perf / scale — N/A: the definition keeps its rows, and the check walks one edge fewer.
- error / empty / loading states — a mistyped target is refused by `check_program` when the definition
  is read, naming the item and the route.
- observability — the BOUNDED or CEILING word stays on the driver's review row, and `at-bound` stays an
  outcome of its own.
- risks — the definition relies on a driver function it cannot call. If `check_review_ended` stopped
  refusing, no loop check would notice. The driver's own suite, `tools/unattended/unattended.test.sh`,
  already holds that refusal for a spec subject and for the build slug.
- testing — AC1 to AC3 are direct probes. No arm is added: if the cycle came back, the `counted` rule
  would name it once TOOL-dMendedMail-6 has deleted the row.
- migration — a build pinned to an older composition still reads the old route at its pin, and after
  TOOL-dMendedMail-6 its step boundary would name the cycle. No live build is recorded:
  `tools/loop/termination.py#read_live_builds` answered an empty list on 2026-12-23 at `e0f261ed`.
  Reverting the one line restores today's definition.
- user docs — N/A: `help/loop.md` lists the review program's items and the check's rules, and names no
  route of the fold.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import termination as t; c=t.read_termination_inputs('.'); s='item.review.dispose -> item.review.fold -> item.review.dispose'; c['pending']=[p for p in c['pending'] if p['subject']!=s]; print(s in [t.render_cycle(x) for e in t.derive_counted_graphs(c) for x in t.scan_cycles(e)], [f[:2] for f in t.check_termination(c) if f[1]==s or f[0]=='reachable'])"`
  runs at the unit's tip, with the change committed because the composed items are read at HEAD, it
  prints `False []`: the cycle is gone with its row out of the in-memory pending list, and every item is
  still reached.
  Red when: `at-bound` still names `item.review.dispose`. At `e0f261ed` the same command printed `True`
  and one `counted` pair naming the cycle, read on 2026-12-23.
- **AC2** — When the script of §4 "The second-pass probe" runs, its `--review` and `--trigger` calls
  print in order: exit 1 with `derive --disposition promote, and this call names fold`; exit 0 with
  `BOUNDED` and `disposition fold`; exit 1 with `this subject already carries a terminal review round`;
  exit 1 with `--trigger takes no subject whose review loop already ended`; and a row count of `1`.
  Red when: `check_review_ended` stops answering for an ended subject. With its body replaced by
  `return 1` in the scratch copy, the trigger call exited 0 and printed a pin line, and the terminal
  refusal was gone, observed on 2026-12-23.
  cost: about 35 s, PINNED, measured on 2026-12-23 on node d at `e0f261ed`.
  fixture: the script builds its own scratch repository; nothing in the tree is written.
- **AC3** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import loop_lib as l, pathlib; r={x['tag']:x for x in l.read_definition(pathlib.Path('tools/loop'))[0]['item']}; f=r['item.review.fold']; print(f['outcomes'], f['routes']['at-bound']==f['routes']['released'], f['draws'], r['item.review.dispose']['routes']['fold'])"`
  runs, it prints `['next-round', 'released', 'at-bound', 'probe'] True {'next-round': 'review-round'} item.review.fold`;
  and `grep -c "check_review_ended" tools/loop/loop.toml` prints `1`.
  Red when: the outcome is dropped, a draw is added to it, disposal's `fold` route is cut to break the
  cycle instead, or the comment does not name the enforcing function.

## 7. Gates

`loop definition` · `loop transition tables` · `loop termination`

The `loop termination` leg is held, so it runs only on the owner's typed opt-in, else it is named OWED.
It stays red until TOOL-dMendedMail-6 deletes the rows. No arm is added or moved.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

The seam is the `item.review.fold` row's own `released` route and the driver's `check_review_ended`. The
scout's record `memory/builds/dDeclaredLoop/build/2026-10-24-build-TOOL-dDeclaredLoop-1-reuse-scout-c.md`
names the second for the review program: the driver's refusal of another round on a terminal subject. No
scout record of dMendedMail names this unit. The query below returned TOOL-dLandedOwners-5,
TOOL-dDeclaredLoop-33 and TOOL-dDeclaredLoop-50, and no other bound on this cycle. Nothing is added
beside the seam.

Recall terms used: `python tools/memory-recall/query.py "is the review fold's at-bound route a counted
cycle back into disposal" --terms "at-bound item.review.fold item.review.dispose BOUNDED CEILING terminal
round review-round draw counted cycle termination-pending set-aside edge"`
