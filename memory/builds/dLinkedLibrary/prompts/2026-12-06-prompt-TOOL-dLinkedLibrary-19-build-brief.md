**Serves:** journal TOOL-dLinkedLibrary-19
**Caused-by:** TOOL-dLinkedLibrary-19

# Build brief — TOOL-dLinkedLibrary-19

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-19` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md` (rev-8) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building in the build-order table's order. Commit directly in this working
  tree, on `branch/nifty-jennings-f8bf80`. TOOL-dLinkedLibrary-106 is merged and CLOSED; nothing else writes
  meanwhile.
- A first pass of this unit diverged against rev-7 and wrote nothing: its seam model, its kept block, the prose
  before a dossier's first section, AC3's count and AC2's probe did not match the 34 real dossiers (DERIVED: `git
  ls-files memory/map/features/ | grep -c "\.md$"`). Rev-8 settles each as §8 F6 to F9; build that, and its probes
  are under `C:/Temp/claude/s/585128233364/scratchpad/shape2.py` if you want them.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/codebase-map/...` or `tools/playbook/...`:
  a kit derives its own location, reaches a sibling kit through `resolve_kit_dir`, and a docstring cites a
  kit-local script as `<file>#symbol` with no `tools/<kit>/` prefix; no record or test cites a bare `path:line`,
  a fixture path included; no record cites a build-method or hygiene section by its number, only by its `doc.`
  alias tag; every count in a record you write, or a line a generator writes into a record, carries an id, a
  path#symbol, PINNED or DERIVED on its line; every new function name leads with a verb of the declared table
  (`python tools/lexicon/lexicon.py --suggest <name> --as py.function` before you write it).
- The seams are built: TOOL-dLinkedLibrary-1 and TOOL-dLinkedLibrary-60 are CLOSED, so `reuse_entries.py propose`
  takes the valued `--feature` and names its record through `derive_part_name`. A live `propose` refuses with the
  `ASK_F1` line while backlog row TOOL-dLinkedLibrary-27 is open, and §8 F5 says what `apply` does with that: S6's
  migration files no proposal and lists every seam `not proposed`.
- The moved-prose records are records: S6 writes one per dossier under `memory/builds/dLinkedLibrary/build/`.
  Their text is the dossiers' prose byte for byte; where a moved section trips the pinned-facts or positional
  check, that is the dossier's old text, so report it in your return rather than editing moved bytes.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone except the one S6 names; the lander mints the
  rest at landing. If you add a Python symbol, run `python tools/codebase-map/gen_map.py --write` and stage what
  it rewrites.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it.
- Keep logic in Python and call bash only as a thin shim.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-19`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-19` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass, since `--dispatch` stages rows in it.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` only in the pass commit, after every edit has
  landed; the card routes this unit, so the flip is yours. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.

### Gates

Run no gate leg, no suite, no bar. Verify with the fixture, `python tools/codebase-map/dossier_move.py --fixture`
and each `--plant`, the `plan` and `git grep` observations AC7 and AC8 spell, and `record_extract.py`'s feature
extractor over AC2's fixture. The pre-commit hook can run past two minutes: give every `git commit` a 600000 ms
tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path beyond
that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.
