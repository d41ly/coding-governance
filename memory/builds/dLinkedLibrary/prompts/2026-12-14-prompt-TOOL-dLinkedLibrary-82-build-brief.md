**Serves:** journal TOOL-dLinkedLibrary-82
**Caused-by:** TOOL-dLinkedLibrary-82

# Build brief — TOOL-dLinkedLibrary-82

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-82` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-82.md` (rev-3) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Touch nothing outside your write set. Commit on your pass branch only.
- This unit is at rev-3 and INPROGRESS at this dispatch's records commit; it was DEFERRED only until its dispatch.
  Its spec says outright which rows stay to build: S1, S2 and S4, at the pipeline and stage levels, observed by AC1
  and AC2. S3, the job level, AC3 and AC4 carry no row.
- TOOL-dLinkedLibrary-79 and TOOL-dLinkedLibrary-81 are CLOSED, and 81 was merged after this spec's revision, so the
  spec's section 2 evidence predates it. 81 closed the nested `read_ci_credential` of
  `tools/memory-tree/adopt_program.py#read_ci_jobs` over every item form: it returns the whole reason, the first item
  in file order giving one winning, and it reads a `- template:` item as the interim reason
  `unreadable variables item template`. So at your pass base both of AC1's jobs and `publish_a` and `test_a` of AC2
  read that interim reason, not `importable`: still red against AC1 and AC2. S1 and S2 replace that interim reason at
  the pipeline and stage levels with `unreadable credentials template <path>`, in the same nested reader, never a
  second beside it. A job-level item keeps the reason the job's own lines give it, as S2 states. Every other
  `unreadable variables item <form>` reason 81 built stays as it is.
- S4's cases join `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` beside 81's four
  `TOOL-dLinkedLibrary-81` cases; reuse 81's `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS` for the plain
  `publish` and `test` job text where it fits, and name a stage tree's jobs per stage, since the plant keys each
  record by `<path>#<job>`.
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
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.


### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-82`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-82` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-82-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells, by probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-82, and any file outside its Files touched, the ledger and the generated renders.
- The rows the spec records as held, moved or retired (its section 2 table).
