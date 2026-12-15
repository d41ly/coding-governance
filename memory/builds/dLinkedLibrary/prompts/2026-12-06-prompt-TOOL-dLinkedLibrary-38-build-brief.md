**Serves:** journal TOOL-dLinkedLibrary-38
**Caused-by:** TOOL-dLinkedLibrary-38

# Build brief — TOOL-dLinkedLibrary-38

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-38` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-38.md` (rev-3) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; unit 50 builds at the same time in another pass tree, its write set (`tools/codebase-map/`) disjoint from yours. Commit on your pass branch only.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location; no record or test cites a bare `path:line`, a fixture path included;
  no record cites a build-method or hygiene section by its number, only by its `doc.` alias tag; every count in a
  record you write, or a line a generator writes into a record, carries an id, a path#symbol, PINNED or DERIVED on
  its line; every new function name leads with a verb of the declared table
  (`python tools/lexicon/lexicon.py --suggest <name> --as py.function` before you write it).
- The seam is built: `tools/memory-tree/reuse_entries.py#check_reuse_entries`, `#derive_part_name` (unit 60, CLOSED), `#check_seam_plant` and `#PLANTS`; unit 19's `tools/codebase-map/dossier_move.py` calls `propose --feature <feature> --name <feature>-<n>`, which this unit does not edit.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing. If you add a Python symbol, run `python tools/codebase-map/gen_map.py --write` and stage what it rewrites.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- Keep logic in Python and call bash only as a thin shim.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-38`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-38` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass where `--dispatch` staged rows in it.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-38-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.

### Gates

Run no gate leg, no suite, no bar. Verify with the module's fixture: `python tools/memory-tree/reuse_entries.py --fixture` over every plant, and `--plant feature-parts`, `--plant part-ordinal`, `--plant part-tag` and `--plant seam-call` for AC1 to AC3.
The pre-commit hook can run past two minutes: give every `git commit` a 600000 ms tool timeout.
The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path beyond that list (the
ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-38, and any file outside its Files touched, the ledger and the generated renders.
