**Serves:** journal TOOL-dLinkedLibrary-64
**Caused-by:** TOOL-dLinkedLibrary-64

# Build brief — TOOL-dLinkedLibrary-64

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-64` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-64.md` (rev-7) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Touch nothing outside your write set. Commit on your pass branch only.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location and a test suite reaching a sibling kit through `resolveKitDir` or
  `resolve_kit_dir`, as `tools/hooks/annotations-read.test.sh#read_kit_dir` now does; no record, test, fixture or
  expected-output string cites a bare `path:line`, a plant's `src/a.py` at line 1 included: spell such a want
  through a formatter, as `tools/memory-tree/annotations.py#derive_plants` does with its `site`; no record cites a
  build-method or hygiene section by its number, only by its `doc.` alias tag; every count in a record you write
  carries an id, a path#symbol, PINNED or DERIVED on its line, and a section sign before a digit reads as a count,
  so spell the section by name.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- This unit is at rev-7 and INPROGRESS at this dispatch's records commit; it was DEFERRED only until its dispatch.
  Its spec says outright which rows stay to build (spec section 2, the paragraph "Rows left to build at rev-7"):
  S2, S4, S5, S9, S12, S13, S14 and S17, observed by AC2, AC3, AC4, AC7, AC9, AC10, AC11 and AC14. Every other row
  is held by the built tree and carries no row; section 2's table names what holds each, so do not rebuild them.
- TOOL-dLinkedLibrary-52, -53, -67 and -70 are CLOSED. S13 is re-cited onto the seam unit 52 built, `set_region`,
  not rev-6's `splice_region`: the canonical is `tools/lib/region.py`, and every `region_py` copy Files touched lists
  moves in the same commit, so the inline-parity rows stay byte-identical.
- S14 follows section 8 F3 (a): `dossier_move.py apply` reads the memory-tree kit's `id_grammar.py` at call time
  through `resolve_kit_dir`, as `tools/branch-reconcile/branch_reconcile.py` reaches it, and imports no sibling kit at
  load. rev-6's `id_value_re` copy and its parity row are NOT built.
- S4 and S5 are records-only rows: S4 re-observes unit 53's AC1, AC3 and AC8 after unit 52 and writes the answers
  into unit 53's acceptance ledger beside its pass answers; S5 adds this instance to the gotcha record named in Files
  touched. The spec's probe of S14 ran `dossier_move.py apply` in the run tree and wrote nothing; run every probe
  of yours over a scratch map under `%TEMP%/<short>`, never over this repository's own map.
- Each `New arm:` line of section 7 is observed red first: stage its failing case at your pass base, see it red, then
  build and see it green, and say both in the ledger.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-64`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-64` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-64-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells, by probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-64, and any file outside its Files touched, the ledger and the generated renders.
- The fifteen rows the spec records as already held (DERIVED from its section 2 table), and rev-6's `id_value_re` block.
