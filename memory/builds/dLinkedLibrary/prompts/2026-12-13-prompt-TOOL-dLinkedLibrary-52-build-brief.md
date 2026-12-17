**Serves:** journal TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# Build brief — TOOL-dLinkedLibrary-52

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-52` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-11) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- A path the kickoff manifest lists under `watch:` (`memory/guides/SESSION-KICKOFF.md`, `tools/gate-legs.json` among
  them) refuses a commit until that manifest's `last-audit:` line is re-stamped in the same commit: re-stamp it and
  change nothing else in it, as TOOL-dLinkedLibrary-1 (`97e6a26f2`) did.
- A generated output such as `memory/map/generated/symbols.json` is admitted undeclared: run its generator and stage
  what it rewrites.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- This unit is at rev-11, INPROGRESS at this dispatch's records commit. Its 53 rows (DERIVED, section 2 of the
  spec) are 19 HELD, NOT OBSERVED as built by the unit and commit each names, S25 retired, S26 and S27 held for the
  owner save their catalogue rows, and 31 open (all DERIVED, section 2). Build the open rows only; a HELD row is
  neither built nor observed.
- Rev-11 answers the second pass's divergence (workflow run `wf_33ee177d-32d`, no commit) as section 8 F12: gov's
  `.governance/policy.toml` is owner-only, so S26 and S27 wait on the owner, save the two catalogue rows
  `memory.library-views` and `gotchas.fields` at `default = []`, which AC20 reads. Leave `.governance/policy.toml`,
  `.governance/policy.json`, `.memory-tree.conf`, `tools/memory-tree/.memory-tree.conf.example`,
  `tools/memory-tree/library_views.py` and `tools/memory-tree/tree_lib.py#read_policy_value` alone; S44 carries
  `many=True` in the codebase-map kit only. That pass built and plant-checked S1 to S3, S13 to S18, S21, S24 and
  the catalogue rows, and left its diff at
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-52-partial-build.patch`: reuse it with `git apply`,
  then drop any hunk rev-11 no longer asks for, the `tree_lib.py` `many=True` arm and the conf-key removals first.
- Rev-10 answers the six divergences D1 to D6 the first pass of this unit (workflow run `wf_a35d8858-ec8`)
  returned without a commit, as section 8 F6 to F11: S31 narrowed to one direction, S30 an observation, the two
  house-index keys a catalogue default with `help/reuse.md` and `tools/codebase-map/README.md` written, a list key
  read through `read_policy_value(..., many=True)`, S16's ordinal rule, and AC23 a direct probe of
  `tools/hooks/annotations-read.js` with its suite's `New arm:` line. Read section 8 before building S16, S26,
  S27, S30, S31, S44 or AC23.
- The spec cites names as they now stand: `tools/lib/region.py#set_region` (not `splice_region`),
  `check_marker_line` (not `is_marker_line`), and the paragraph key in
  `tools/playbook/instruction_units.py#derive_paragraph_key`. Read a cited name at source before editing around it.
- S7, S8 and section 8 F5 are not yours to write: `memory/DECISIONS.md` is a shared mutable record
  (`doc.build-method#m6-passes-commits-parallelism`, `parallel-when-disjoint` clause 3), and `--dispatch` refuses a
  pass claiming it. The main loop restores the log, runs `ratchet.py widen row-duplicates` and observes check 27 in
  the run tree at this pass's merge. Put in your acceptance ledger, under one `S7` line marked owed to the main loop,
  the exact rows to restore (each with its base bytes at `5fede642` and its position), the appended note (I26) for
  each misfiled row and duplicated id, and the three duplicate ids with the widen reason F5 names. Answer AC4 owed.
- S52 lands in `tools/lib/region.py` and every inline `region_py` copy the parity row of
  `tools/lib/resolve-python.test.sh` discovers: `tools/drift-audit/drift_report.py`, `tools/govkit/govkit.py`,
  `tools/govkit/selftest.py`, `tools/govkit/shims.py`, `tools/memory-tree/tree_lib.py`,
  `tools/playbook/render_playbook.py`, `tools/roles/roles_lib.py` and `tools/runlog/prose.py` (DERIVED,
  `git grep -l "^# >>> region_py" -- tools` at the pass base). Change each copy byte-identically.
- No open row edits a line `memory/project/dead-path-waivers.txt` keys (section 4 Files touched, and
  TOOL-dLinkedLibrary-53 at `7f712e138`). If an edit of yours to `tools/memory-tree/HYGIENE.template.md` or any
  other file moves a line that ledger keys, stop and say so in your return: the main loop dispatches the re-key.
- The asks of S6, S31 (two rows), S44 and F12's owner ask are rows in authored backlog shards, which are shared mutable records the same clause
  names: do not write them. Put each row's exact text, and the build it goes to (dOrderedCharter, dWitnessedBar,
  aScoutedSeam, and dLinkedLibrary's own `BACKLOG.md` for F12), in your acceptance ledger marked owed to the main loop, which files them at the merge.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-52`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-52` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-52-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg, or a `New arm:` line of section 7, is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells, by probe, fixture and plant. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-52, and any file outside its Files touched, the ledger and the generated renders.
- The rows section 2 marks HELD, NOT OBSERVED.
