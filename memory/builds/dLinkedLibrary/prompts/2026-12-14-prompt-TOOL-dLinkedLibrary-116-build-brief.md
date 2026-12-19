**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# Build brief — TOOL-dLinkedLibrary-116

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-116` from its spec `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` (rev-4) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This unit is promoted from dLinkedLibrary's closing diff review, which exited NON-CONVERGENT at round 2; its spec
  names the finding it closes and the mechanism that closes it as a class. You build in a pass tree of your own, on the
  branch the harness gives you, cut from the records commit `passBase` names.
- Units 112 to 115 merge before you; re-read every line you pin at your base, since 114 edits `tools/unattended/unattended.sh` and 115 edits `tools/run-gates/selftest-budgets.txt`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- Each `New arm:` line of section 7 is observed red first: stage its failing case at your pass base, see it red, then
  build and see it green, and say both in the ledger. A red fix's whole leg is never claimed green from arms run by
  hand: where a held leg cannot run inside the pass, the ledger says it is OWED to VERIFYING.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location and a test suite reaching a sibling kit through `resolveKitDir` or
  `resolve_kit_dir`, as `tools/hooks/annotations-read.test.sh#read_kit_dir` now does; no record, test, fixture or
  expected-output string cites a bare `path:line`, a plant's `src/a.py` at line 1 included: spell such a want
  through a formatter, as `tools/memory-tree/annotations.py#derive_plants` does with its `site`; no record cites a
  build-method or hygiene section by its number, only by its `doc.` alias tag; every count in a record you write
  carries an id, a path#symbol, PINNED or DERIVED on its line, and a section sign before a digit reads as a count,
  so spell the section by name.
- Unit 64's pass legs taught two more: a new import between memory-tree modules makes the imported module a
  delegate, so it joins `DELEGATES` in `tools/memory-tree/check-verdict-epoch.sh`, and a README or help line cites a
  symbol as `<full tracked path>#<symbol>`, never `<file>.py#<symbol>`. A gotcha record you edit leaves
  `memory/gotchas/INDEX.md` stale: run `python tools/memory-tree/gotchas.py --write` and commit it with the record.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- Each `New arm:` line of section 7 is observed red first: stage its failing case at your pass base, see it red, then
  build and see it green, and say both in the ledger.
- Unit 79's pass legs taught one: a nested function added to a kit counts as a definition site of the code record,
  so `memory/project/code-purpose-pending.txt` goes stale and the pass legs refuse before any leg runs. Run
  `python tools/playbook/code_enrich.py --write` after the last code edit and commit what it moves, with the
  pass's last commit.
- The run's pass checks may read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.
- This is the unit's third pass; the spec is rev-3. The second pass (run `wf_ea09c674-13f`) built S1, S2, S3, S4, S5,
  S7 and S9, probed them green, and saved its work as a patch at
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip.patch` (616 lines). Apply it with
  `git apply --3way` and re-probe it at your base before building on it; where it no longer applies, build from the
  spec. Rev-3's F4 leaves the pocket `<git-common-dir>/codebase-map/` in place: move and delete nothing outside the
  tree, and observe AC11's pass half only.
- This is the unit's fourth pass. The third pass (run `wf_3730774c-48a`) built every item but S8 and probed it
  green, then handed back because S10's new gotcha key reaches three paths no dispatch declared. They are now
  dispatched (`--dispatch` at `1e53b90b`): `memory/map/generated/MAP.md` and `memory/map/generated/inventories.json`,
  rewritten by `gen_map.py --write`, and `memory/map/features/codebase-map.md`, whose `gotcha-classes` list claims the
  new key. Start from its patch `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip-pass3.patch`
  (835 lines, `git apply --check` clean at `1e53b90b2`), add those three paths, take S8's whole reading, and commit.
- This is the unit's fifth pass. The fourth pass (run `wf_1f9264c4-084`) built every item but S8 and saved it as
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip-pass4.patch` (894 lines, `git apply --check`
  clean at `319e4ba91`); start from it. It handed back on `memory/map/generated/CARDS.md`. The dispatch now also
  declares every generated render a pass of this build commits: `memory/map/generated/CARDS.md`,
  `memory/map/generated/annotations.json`, `memory/LIVE.md`, `memory/backlog/TOOL.md` and
  `memory/builds/dLinkedLibrary/README.md`. A render a generator rewrites beyond these is committed with the pass and
  named in your return, not handed back. S8: the fourth pass read eight plants under `python` (sum 341.0 s) and
  `ci-census` hung past 300 s under 3.12; take the whole reading one plant at a time under `python3`, and name the
  interpreter in the row's text. Leave the spec's status `INPROGRESS`: the write gate refuses the flip from a pass
  tree, and the main loop flips it at the merge.
- This is the unit's sixth pass; the spec is rev-4. Its F5 moved S8 to TOOL-dLinkedLibrary-117: run no
  `adopt_program.py` plant, and leave `tools/run-gates/selftest-budgets.txt`, `tools/memory-tree/adopt_program.py` and
  `tools/gate-legs.json` as they are (AC7). Its AC8 now keeps the sentinel at `<top>/x/kept`. Start from the fifth
  pass's patch `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip-pass5.patch` (1002 lines, `git
  apply --check` clean at `e8319f496`): it holds every other item; re-probe it against rev-4, drop its draft AC7
  slot, write the ledger, and commit.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-116`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-116` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-116-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells, by probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-116, and any file outside its Files touched, the ledger and the generated renders.
