# Design brief — the three units of aPunctualBrief, from the replay to the specs

**Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

The evidence is `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-cause-census.md`. Candidates A, B, C
and D won there; E, F and G lost, each with its figure. The specs cite it and do not argue again what it settles.

## The step that owns the row

The main loop's records commit between two passes. It already holds the next unit's dispatch row and prompt files, and the
verbs guide already orders it before the pass starts. `--brief` keeps staging its row. What changes is that nothing starts
until that row is committed, and no pass commit is made without it.

## TOOL-aPunctualBrief-1 — one reader of a brief row, and the commit check that asks it

Order 1, Tier-2, consumes from nothing.

A new module `tools/unattended/brief_row.py`, standard library, beside `commit_trailers.py`. It is the one Python reader of the row
grammar `park()` writes: `<stamp> brief · item <unit> · reason <12 hex> <path>`.

- `read_rows(text, unit)` returns `(stamp, hash, path)` per row, in file order, the whole field matched so an id is never a prefix.
- `check_row(tree, run, unit)` returns None where the LAST row joins, else one reason: no row, a hash that is no twelve hex
  digits, a path that is no file there, a file whose blob moved. `tree` is a commit, or the empty string for the index, so
  objects are read as `<tree>:<path>` through one `git cat-file --batch`.
- `derive_owed(tree, slug)` says whether the row is owed there, as the leg decides it: `BRIEF_RECORDED_CUTOFF` is a date, the build
  README's `opened:` is not before it, the run record exists and its phase is not one of the driver's `PHASES_TERMINAL`, parsed
  from `unattended.sh` beside the module. Anything else is not owed, with the reason.
- The verb `brief_row.py at <slug> <unit> [--tree <commit>]`, the index by default: exit 0 and a line for a usable row or for
  one not owed, exit 1 and the reason for an unusable one, exit 2 where git or the conf could not be read.
- The verb `brief_row.py --fixture`, scratch-repository cases, each of which is seen both ways.

Git reads are pinned as the kit's `GIT` is (graft file and replace objects off). `GIT_INDEX_FILE` must be KEPT: under a
`git commit -- <paths>` or `--only` git hands the hook a temporary index, and that index is the tree being committed. This is what
makes one check see every way a row is left behind.

`check_commit_message` in `tools/unattended/unattended.sh` asks it once per unit a `Pass:` trailer names, after the unit's declaration is
found and before the undeclared-path walk's early `continue`. An unusable row refuses the commit under check 49. The refusal
says which of two repairs applies, by reading the run record in the work tree:

- the work tree's record holds the row and the commit leaves it out: stage `RUN.md` and commit without naming paths;
- no record holds it: run `--brief <slug> --unit <unit> --path <the brief>`, stage `RUN.md`, commit again.

Exit 2 of the reader says the check did not run and lets the commit through, as the hook's other arms do. The driver's refusal
ceiling in `.memory-tree.conf` `REFUSAL_CEILINGS` may not be raised by this run: where the count is at the ceiling, share a `fail 49`
site, as `check_fix_keeps` and the trailer arm do.

It must hold for a commit made through `close_pass.py` of `aStraightErrand`, which runs `git commit -F -` over the whole index and relays a
refusing hook's output.

Docs: the `--check-commit` entry of `VERBS.template.md` and its copy, `tools/unattended/README.md`, `help/commit-checks.md` or
`help/parallel-passes.md`, whichever owns the commit check's page.

Arms: cases in the module's own `--fixture`, which is quick, and in `tools/unattended/unattended.test.sh`, which is slow and will not be run
here, so the main loop observes its arm by a direct check.

## TOOL-aPunctualBrief-2 — no builder's work order before the row is committed

Order 2, Tier-1, consumes from unit 1's module.

`tools/roles/handoff.py` is on every route to a builder: a direct spawn renders it, the prompt writer's `frame` renders it, and a harness
call to a typed builder needs the list `facts` prints. One function there runs `brief_row.py at <slug> <unit> --tree HEAD`, found by
`lib.resolve_kit_dir("unattended", "brief_row.py", KIT_DIR)`, and refuses on exit 1.

- `render_handoff` asks it where the destination role, `for_role` or `role`, writes `product`, for its unit or each unit of a batch, before
  anything is written. With `--for gov-builder` the prompt writer's own render is refused too, so no agent is spent.
- The `facts` verb asks it where `--unit` is given.
- The refusal names the unit, the reason, and the two commands: `--brief`, then the records commit ending `Pass: none`.
- No unattended kit, one without the module, or exit 2 adds no refusal and one note. An attended build has no run record, so the row is
  not owed there.

HEAD and not the index, by the census: every late row was staged at the spawn. A pass built in a worktree of its own starts
from that same records commit, so its branch carries the row and the commit check's blind spot there
(`TOOL-aTwinnedPass-10`) costs nothing.

The harness child's own order to run `--brief` stays: it is a no-op once the row stands, and an untyped caller still needs it.

Docs: the verbs guide's "Record what each build pass was handed" bullet and its copy, `tools/roles/README.md`, `help/roles.md`.

Arms: `tools/roles/adopt-roles.test.sh` is slow; the quick half is a fixture of `handoff.py`'s own kit, by the kit's present pattern.

## TOOL-aPunctualBrief-3 — the leg stops refusing what history already answers

Order 2, Tier-2, consumes from unit 1's module. Its write set is disjoint from unit 2's but for generated outputs.

`tools/unattended/check-brief-recorded.sh` keeps its pick, its store and its verdict words. What changes comes after a unit is found in
violation and before the exception list is consulted. All the violations go to one `brief_row.py settle` call, on stdin as
`<unit> TAB <build folder> TAB <base> TAB <build commit>`, so passing units cost nothing and no stored verdict moves.

- **Late row.** Of every row for the unit, in `RUN.md` at HEAD and in the build's retired records, take the newest one stamped at or
  before the build commit's committer time. Where it joins at the build commit, the unit is settled `late`. A row stamped
  after the commit never settles anything: that is candidate E, and it lost.
- **Misread pick.** Where the build commit carries no `Pass:` trailer and wrote nothing outside the memory root, and a later
  commit in the run's range carries `Pass: <unit>` and writes a path outside the build's folder, the unit is graded at the
  earliest such commit: its own row there, or the late rule there. It is announced naming both commits. A pick that wrote a product
  path is never given up.

The library's `build_commit` and the `pass-order` leg do not change. The summary line gains a count for each, the late units are listed
on one line, and a settled unit that the exception list still names is STALE, so the leg reds until its row goes. The stale message
says that the row may be deleted. A `settle` call that fails is exit 2, never a pass.

Then the list shrinks (PINNED 2027-01-01): 90 rows leave `memory/project/brief-recorded-waiver.txt`, 84 late and 6 misread, and 41 stay. The list is
shrink-only, so a deleted row needs no door; check what `tools/memory-tree/ratchet.py never-gains` and the ledger's own grammar ask.

An adopter's list holds such rows too, and its leg would red after the update. Give it what it needs: the message above, and an
`[[upgrade]]` row or the kit's existing upgrade note, whichever the govkit contract asks for a moved verdict.

Docs: the leg's header (what it checks, and that a late row is taken), the protocol's `BRIEF_RECORDED_CUTOFF` row and its copy,
`.unattended.conf.example`, a page under `help/`.

Arms in `tools/unattended/check-brief-recorded.test.sh`, slow: a late row passes, a row stamped after the commit reds, a never-written one reds, a
late row whose file moved reds, a misread pick with a trailered pass commit passes, one that wrote a product path reds.

Asks it answers: `TOOL-dLinkedLibrary-127`, whose accept clause names `--dispatch`; this build refuses at the work order and at the commit
instead, since the guide's order is dispatch, then brief. `TOOL-aRepatriatedFork-48` stays open for its `pass-order` half.

## For all three

- Kit versions are not raised by a pass: the lander does it at the push.
- No slow suite runs. Name each one owed.
- `aStraightErrand` is landing beside this build and edits `tools/roles/`; keep unit 2's edit to `handoff.py`, `README.md` and `help/roles.md` small.

## What the reuse scout settled

Its record is `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-reuse-scout-a.md`; cite it in each spec's reuse section.

- Objects are read through `BatchReader` of `tools/unattended/history_store.py`, beside the module. It drops `GIT_INDEX_FILE`, so `brief_row.py` keeps
  that one name for an index read, as `tools/memory-tree/tree_lib.py` does, and sets the graft and replace pins itself. The class sits in a
  block copied byte for byte elsewhere and is not edited. It answers None for an absent object and for a failed git alike, so exit 2
  rests on a check of its own that the repository and the tree read.
- The phase is read by `read_run_fact` of `tools/policy/guard.py`; the unattended kit already requires the policy kit.
- The trailered pass commit comes from `read_commits` of `tools/unattended/commit_trailers.py`, with its paths and its date.
- `handoff.py` calls the module through `lib.run_slot_reader` with its `refusal=` argument.
- `PHASES_TERMINAL` and a `.unattended.conf` key at a tree have no Python seam, so the module reads both.
- `read_brief_paths` of `tools/unattended/lib-unattended.sh` is the bash join over the same rows. It answers another question, which paths a pass may
  leave undeclared, and accepts any joining row. It stays, and a fixture case holds the two to one grammar.
- No upgrade step: the contract asks for one only where a named member goes, and the nearest past change of this same leg shipped none. The leg's
  stale message carries the adopter instead: it names each row that may be deleted, and the list's path.
