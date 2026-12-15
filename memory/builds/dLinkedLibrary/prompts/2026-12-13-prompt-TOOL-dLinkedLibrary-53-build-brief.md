**Serves:** journal TOOL-dLinkedLibrary-53
**Caused-by:** TOOL-dLinkedLibrary-53

# Build brief — TOOL-dLinkedLibrary-53

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-53` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-53.md` (rev-5) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- This unit is at rev-5 (base `e550e0966`), INPROGRESS at this dispatch's records commit. It writes no product code:
  S6 and S8 are its two builds, and S1 to S5, S7 and S9 to S11 are observations AC1 to AC9 record. At the run
  branch's head `bash tools/check-dead-paths.sh` exits 1 (DERIVED, the leg's run over TOOL-dLinkedLibrary-89's pass)
  and `grep -c code-purpose .gitattributes` prints 0.
- S6 closes every hit `bash tools/check-dead-paths.sh --list` prints by one of its three rules. Rule (a)'s rows go
  through `python3 tools/memory-tree/ratchet.py widen dead-path-waivers --key ... --reason ... --unit TOOL-dLinkedLibrary-53`,
  one call per reason; read the keying `memory/project/dead-path-waivers.txt`'s existing rows use before the first
  call. A line holding a backtick is refused by that door: append its row by hand under the record its reason's
  call wrote (section 8 F5), as `memory/builds/dBoundRoles/build/2026-11-23-build-TOOL-dBoundRoles-42-widen-8.md`'s
  rows are.
- The widen records are dispatched as `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-widen-21.md`
  to `-widen-24.md`: `ratchet.py widen` numbers its records across the build folder, and the highest there is 20
  (DERIVED, a listing of that folder at the pass base). If it writes another number, or a fifth record, say so in
  your return rather than staging it: the main loop dispatches it.
- Rule (b), section 8 F4: run `python3 tools/govkit/govkit.py update --target .` read-only first, then with `--write`.
  Stage `.governance/install.json` only. If the walk rewrites any other tracked file, restore that file with
  `git checkout -- <path>` and name it in your return as a divergence.
- Rule (c) rewrites the `why` of the `[[exempt_leg]]` row `leg ceilings clear their evidenced maximum` in
  `tools/govkit/registry.toml` so it names no `scen-adversarial.json`; keep the row's meaning and change nothing else
  in that file.
- AC2's first half wants the `rm -rf` command `tools/memory-recall/README.md` states run over the common dir's
  `recall/cache`. On this node that directory holds 1.9G (DERIVED, `du -sh` at dispatch). Do NOT run it: record the
  `git grep` half and the `ls` listing in the ledger, and mark the removal and the `dbstat` size half owed to the main
  loop.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-53`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-53` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar, save the read-only `bash tools/check-dead-paths.sh` and its `--list`, which AC5 names. Verify by the observations section 6 spells, by probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-53, and any file outside its Files touched, the ledger and the generated renders.
