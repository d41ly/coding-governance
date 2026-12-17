**Serves:** journal TOOL-dLinkedLibrary-106
**Caused-by:** TOOL-dLinkedLibrary-106

# Build brief — TOOL-dLinkedLibrary-106

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> speed this build up by: Parallel builds: build units in parallel whenever their write sets don't overlap.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-106` from its spec `memory/builds/dLinkedLibrary/spec/2026-12-05-spec-TOOL-dLinkedLibrary-106.md` (rev-2) and commit it as one pass, so its section 5 criteria hold at the pass tip.

### Items

- This pass builds in a worktree and on a branch of its own, beside other work on the run's branch. The main
  loop recorded this brief and declared your write set; you call neither recording verb, you never touch
  `memory/builds/dLinkedLibrary/RUN.md`, and you write no path outside the declared set. The main loop merges
  your branch with `pass-tree.sh --merge`.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...`; no record cites a bare
  `path:line`, a fixture path included; no record cites a build-method or hygiene section by its number, only by
  its `doc.` alias tag; every count in a record you write carries an id, a path#symbol, PINNED or DERIVED on its
  line.
- The precondition holds: TOOL-dLinkedLibrary-24, -49 and -61 are CLOSED, so `gotchas.py` carries the fields,
  `--observe`, `--check` and `--report`. The population is unchanged since the spec's pin `165108ea`: the same
  190 entries under `memory/gotchas/` (DERIVED at `c2e7969f7`), the only change `INDEX.md`'s header cell, and
  `tools/gate-legs.json` untouched. One record already carries a `gate:` line,
  `memory/gotchas/name-search-resolves-a-namesake.md`; reconcile it against S1 and S2 rather than adding a second.
- `--observe <class>` runs the class's leg against its plant. Where your role's hook refuses a run it needs,
  stop and return committed:false naming the refused command: never route around it.
- §3 forbids any change to `tools/memory-tree/gotchas.py`. Where a criterion cannot hold without one, return
  committed:false naming it.
- A first pass of this unit diverged and committed nothing: its plants sat in `memory/gotchas/planted/`, which
  the map's flat `gotcha-classes` inventory refuses. Rev-2 (§7 F1) moves every plant flat beside its record as
  `memory/gotchas/<class>.patch`, and adds the not-records entry in `tools/memory-tree/record-kinds.toml` and the
  `patch` extension in `.lexicon.conf`. That pass's whole staged diff is kept at
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-106-staged-work.patch`: apply what still holds under rev-2,
  re-pointing each `planted:` line and plant path, rather than re-deriving the classes' fields.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-106`, its FINAL trailer block carrying
  `Pass: TOOL-dLinkedLibrary-106` beside `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing
  after it. Stage explicit paths only, never `git add -A`.
- Leave the spec's status at `INPROGRESS`: the card routes another unit, so scratch-guard refuses a builder's
  flip here, and the main loop moves it to `CLOSED` when it merges your branch. Run
  `python tools/memory-tree/gen_build_index.py --write` after staging and commit every declared file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-106-acceptance-ledger.md`
  in the pass commit: one line per section 5 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify with `python tools/memory-tree/gotchas.py --check` and `--report`
(AC1 to AC3) and the `git grep` counts the criteria spell. The pre-commit hook can run past two minutes: give
every `git commit` a 600000 ms tool timeout.
