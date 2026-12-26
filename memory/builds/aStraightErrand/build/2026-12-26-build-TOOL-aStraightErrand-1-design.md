# TOOL-aStraightErrand-1 — the design the replays picked

**Serves:** research TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3
**Caused-by:** TOOL-aStraightErrand-1

kind: research-return

The diagnosis and the replay results are the two records beside this one. This record holds what the specs are written from.

## Unit 1 — one command closes a pass

`python <prefix>/roles/close_pass.py <pass file> --build <slug> --unit <id>`, a new program of the roles kit, and the builder's role
text that sends it there in place of the checks, the records and the commit it orders today. The replays ran a prototype of it and the
wording below. Wording that the replays tested is kept as it is, since the first round showed that the command alone does not pay.

**The pass file** is one JSON object: `subject`, `body`, `files`, and optionally `grown`, `acceptance`, a list of `criterion`, `token` and
`observed`, and `deviations`, a list of `title`, `departs`, `before`, `after`, `reason`, `evidence` and `risk`. An unknown key, a missing one
and a `risk` outside the kind's closed set are each named, all of them at once, with nothing written.

**The acts, in order.** Stage `files` by name, and refuse a path that does not exist and is not a deletion git knows. Raise the ledger row of
each named shell file that grew, through `ratchet.py widen`, reading its "at or below" refusal as nothing owed. Write the acceptance
ledger where `acceptance` is given, in HYGIENE's grammar. Write one deviation record per entry through `gov_record.py new deviation`, which
answers `exists` for one already written, so a second run writes nothing twice. Stage what those tools wrote, by the paths they print. Run
`positional.py check` and `writing_practice.py check pinned-facts` over the staged files. Commit with the subject, the body, the `Pass:`
trailer and the charter's commit trailer last, through the hooks and never past them.

**The answer** is `committed <sha>` and the commit's files, exit 0, or every fault found so far, one line each, exit 1. The hook's own output
is cut to its last list of faults. The full output stays in a log beside the pass file.

**A run in flight is joined.** The commit hooks can take longer than the 180 s after which Claude Code moves a sub-agent's command to the (PINNED)
background, and an agent inside a `Workflow` gets no turn when it ends. So the first call holds a mark beside the pass file that it
refreshes while it works, and leaves its answer there. The same line run again while the mark is fresh starts nothing: it waits up to 150 s (PINNED)
for the answer, then prints it, or prints that the run is still going and that the same line is to be run again. A mark gone stale is a dead
run, and the call starts anew. Run again after a fault, it starts anew too.

**A kit that is not installed** is one note and its step is left out. The roles kit requires memory-tree. The playbook kit and the
`shell-role` population are optional.

**It is not a gate.** It holds no rule of its own: each check is the owning kit's program, and the hooks still judge the commit.

**The role text.** In `gov-builder.agent.md` the bullet that orders the two checks and the lexicon, and the bullet on the commit, go. In their
place stand the replayed rules: the command is the last act; before it run no renderer, checker, record writer, `git add` or `git commit`
and read no hook, guide or older record to learn one; where the tool moves it to the background, run the same line again, which joins it, and never poll or read a log; and
`committed` is the whole answer, so return without a look at the commit. The slice of M6 leaves the file, since what a builder needs of it is
what the command does, and the file then fits its budget. `unattended-unit.js` words the deviation record and the commit by hand today, and
its builder gets the same rules, so its two sections point at the pass file.

**What must not change.** The return template, the deviation kind, the hooks, and who writes a spec's status.

## Unit 2 — a record door says what it wants

`gov_record.py new <kind> --help` prints ten generic flags. It gains the kind's own fields, each closed set, and one command line that would
pass, all read from the kind's row and `build_records.KINDS`, so nothing is typed twice. A call that leaves a field out already names it.
53% of builders open that program's source to learn this, and spec writers and the main session use the same door.

## Unit 3 — a run's own commit is not refused

`prepare-commit-msg` appends the `Gov-*` trailers after the charter's, and the run's `--check-commit` refuses a message whose last line is not
the charter's. So a commit made inside a run is refused unless its author writes the `Gov-Session` line by hand. The hook writes its lines at
the start of the trailer block instead, `git interpret-trailers --where start`. This was met on this run's second commit.

## Left out, with why

- **Filling the `code` slot, or handing the spec as content.** It cut the reading before the first edit and nothing else: that reading is 4 to 9%
  of a builder's wall. Handing the spec as content is already the policy key `roles.handoff-inputs`, which is the owner's to set.
- **A rendered recipe of the exact commands.** It won one task and lost the other. The harness route already carries half of one, and its
  builders look the forms up as often as the others.
- **The spec writer.** It has its one command already, `check-spec-tokens.py --run-checks`, and still spends 25% of its wall learning procedures.
  That is an ask of its own, since no replay of a spec writer was run.
