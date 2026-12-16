**Serves:** journal TOOL-dLinkedLibrary-60
**Caused-by:** TOOL-dLinkedLibrary-60

# Build brief — TOOL-dLinkedLibrary-60

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-60` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-60.md` and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run. Its spec run landed every spec DEFERRED, and this run builds them in the
  build-order table's order from base `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`. Nothing else is in flight in
  this working tree: commit directly here, on `branch/nifty-jennings-f8bf80`.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location; no record or test cites a bare `path:line`, a fixture path included;
  no record cites a build-method or hygiene section by its number, only by its `doc.` alias tag; every count in a
  record you write, or a line a generator writes into a record, carries an id, a path#symbol, PINNED or DERIVED on
  its line; every new function name leads with a verb of the declared table
  (`python tools/lexicon/lexicon.py --suggest <name> --as py.function` before you write it).
- The seam this unit widens is built: TOOL-dLinkedLibrary-1 is CLOSED, and
  `tools/memory-tree/reuse_entries.py#build_parser` still declares `--feature` and `--convention` as bare
  `store_true` flags in one exclusive group; `propose` composes the record name from `--name` alone. The
  `--fixture` harness is `tools/memory-tree/reuse_entries.py#run_fixture` over its `PLANTS` tuple; `seam-call`
  joins that tuple.
- §4 Evidence cites `REC_TAIL` by a bare line number that has since moved; it is
  `tools/memory-tree/check-memory-hygiene.sh#REC_TAIL`. Cite it that way in anything you write.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints the kit version at landing.
  No `help/` page and no `[[usage]]` row is owed (§5); the module's usage line names the valued form. If you add
  a Python symbol, run `python tools/codebase-map/gen_map.py --write` and stage what it rewrites.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- Keep logic in Python and call bash only as a thin shim.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-60`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-60` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass, since `--dispatch` stages rows in it.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` only in the pass commit, after every edit has
  landed; the card routes this unit, so the flip is yours. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-60-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.

### Gates

Run no gate leg, no suite, no bar. Verify with the module's fixture: `python tools/memory-tree/reuse_entries.py
--fixture --plant seam-call` for AC1 to AC3, and `python tools/memory-tree/reuse_entries.py --fixture` for every
existing plant. The pre-commit hook can run past two minutes: give every `git commit` a 600000 ms tool timeout.
The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path beyond that list (the
ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.
