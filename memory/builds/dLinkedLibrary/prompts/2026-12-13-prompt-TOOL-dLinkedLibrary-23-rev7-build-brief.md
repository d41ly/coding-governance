**Serves:** journal TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

# Build brief — TOOL-dLinkedLibrary-23

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-23` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md` (rev-7) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- Rev-6 re-aligned this spec on 2026-12-08 at `43ee97fd2`, against `tools/playbook/render_playbook.py` as
  dOrderedCharter left it: the `entry-files` scope refuses an existing harness file without `--force` and
  overwrites it with `--force`, so the gap stays open, and forks F4 to F6 are settled in section 8. Since then
  TOOL-dLinkedLibrary-77 and -78 touched only `tools/memory-tree/adopt_program.py`, outside your write set
  (DERIVED, `git diff --stat 43ee97fd2 HEAD -- tools/`). Your S8 row carries `step = "none"` under the `adopt`
  segment `tools/loop/loop_lib.py#PROGRAM_SEGMENTS` already holds. A claim of your spec the code no longer holds
  is a divergence, handed back.
- Rev-7 (`6a7b7103e`) answers the first pass's DIVERGENCE (workflow run `wf_2cc37dd4-1bf`): S8 re-renders the
  `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md` by `record_kinds.py --write`, then
  `memory/HYGIENE.md` by `kit-dogfood-parity.test.sh --render`, and S10 moves `help/loop.md`'s adopt items table
  and count. All three are in your write set now, with `tools/govkit/subject-pins.tsv`.
- The first pass's work is saved as `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-23-pass.patch`
  (17 files DERIVED by `git apply --check`, clean at `1795274d6`). Apply it first if it still applies, verify each hunk
  against rev-7, then add what rev-7 adds; still owed from that pass: the SESSION-KICKOFF re-stamp, the ledger and
  the CLOSED flip.
- `origin/main` carries a different rev-6 of this spec from dClosedLoop's ask fold (`ca279c19a`); the run branch's
  rev-6 is the contract, and the reconcile with main is the close's, not yours.
- `tools/gate-legs.json` is under the kickoff manifest's `watch:`, so the commit that re-renders it re-stamps
  `memory/guides/SESSION-KICKOFF.md`'s `last-audit:` line, declared in your write set for that line alone.
- Your new leg needs a budget row: S11's `[[gate_leg]]` is held by `tools/run-gates/selftest-budgets.txt`, declared in
  your write set; add the one row your leg needs and edit no other.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-23`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-23` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-23-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-23, and any file outside its Files touched, the ledger and the generated renders.
