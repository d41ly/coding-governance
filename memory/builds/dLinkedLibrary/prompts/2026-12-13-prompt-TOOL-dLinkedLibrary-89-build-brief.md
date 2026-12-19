**Serves:** journal TOOL-dLinkedLibrary-89
**Caused-by:** TOOL-dLinkedLibrary-89

# Build brief — TOOL-dLinkedLibrary-89

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-89` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-89.md` (rev-3) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- One help page anchors each `policy:` key and each `script:` verb (`python tools/govkit/docs_leg.py` refuses an
  anchor TWICE), and a command a help page shows in a fence or a code span needs its `[[usage]]` verb row in
  `tools/govkit/usage.toml` with the fingerprint `docs_leg.py --fingerprints` prints. A new function name is
  verb-led (`python tools/lexicon/lexicon.py --suggest <name> --as <cell>`), so the verb-offender pin in
  `.lexicon.conf` does not move; a name that cannot be verb-led is named in your return for the main loop.
- A path the kickoff manifest lists under `watch:` (`memory/guides/SESSION-KICKOFF.md`, `tools/gate-legs.json` among
  them) refuses a commit until that manifest's `last-audit:` line is re-stamped in the same commit: re-stamp it and
  change nothing else in it, as TOOL-dLinkedLibrary-1 (`97e6a26f2`) did.
- A generated output such as `memory/map/generated/symbols.json` is admitted undeclared: run its generator
  (`python tools/codebase-map/gen_map.py --write`) and stage what it rewrites. Name each new `exit` site of a
  selftest script in your return.
- TOOL-dLinkedLibrary-7's pass taught: an Edit replacement can drop a trailing space and glue two arguments
  (`build_payload Bash command` read back as `build_payloadBash`), so read back every call you split; and a probe
  that passes by finding nothing proves nothing, so each silence check stages a case that would speak.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Each `New arm:` line of section 7 is observed RED by staging the failing case it names, then green; record both
  in the ledger. Fixture repositories go under `%TEMP%/<short-name>`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.
- This unit is at rev-3 (base `5fede642`), INPROGRESS at this dispatch's records commit, and nothing of it is built at the run branch's head `31eb055e7`: a grep of
  `tools/memory-tree/adopt_program.py` for `$[[` and `opaque step inputs`, and of `help/adopt.md` for
  `interpolation refuses`, prints nothing. The seams the spec names stand: `GITLAB_JOB_WIDE_KEYS` (84 S1's class),
  the one file-wide function TOOL-dLinkedLibrary-71 S2 added beside `read_ci_jobs`, and the `inherited` hit that
  routes 84 S2's job-wide refusal to every job. Where the built code already covers a clause, hand it back as a
  divergence.
- TOOL-dLinkedLibrary-83, -84 and -85 are merged on this file. 85 (`ee72d0ec2`) ends a `- <key>:` step header's
  block at the key's column inside `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `derive_block_lines`,
  and its builder found that `read_job_refusal` scans every line of a job's block: check S2's per-job test
  against that scan rather than adding a second one. S6 makes each plant a scratch tree of its own, since a `spec:` header opens its file and a file-wide
  refusal reaches every job of a shared tree: build them as `FX_CI_JOB_WIDE`'s whole-file trees are, the header
  written first.
- S5 writes one sentence into `help/adopt.md`'s census section and no command: no `usage.toml` row is owed unless
  you add a fence or a code span showing one.
- A pass that adds a function owes the generated `memory/project/code-purpose-pending.txt` its new sites: run
  `python3 tools/playbook/code_enrich.py --write` after your last code edit, nested functions included, and stage
  what it rewrites, as TOOL-dLinkedLibrary-83's pass (`6ab0475d1`) had to for `read_flow_step`.
- A path your section 4 Files touched names that guards a gate leg needs that leg on your section 7 leg line:
  `python3 tools/check-spec-tokens.py --pass-spec <passBase>..HEAD TOOL-dLinkedLibrary-89 <spec>` reds the omission
  (its guards join), as it did for TOOL-dLinkedLibrary-23 (`244b1fb9d`); add the leg there if it reds.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-89`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-89` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-89-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-89, and any file outside its Files touched, the ledger and the generated renders.
