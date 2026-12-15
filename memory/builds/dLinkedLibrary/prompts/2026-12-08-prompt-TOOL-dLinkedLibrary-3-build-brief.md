**Serves:** journal TOOL-dLinkedLibrary-3
**Caused-by:** TOOL-dLinkedLibrary-3

# Build brief — TOOL-dLinkedLibrary-3

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-3` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md` (rev-6) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- Rev-6 re-aligned this spec at `831576fee`, before TOOL-dLinkedLibrary-2 built. Unit 2 has since landed at `557404e20`
  (merged `d983fb2f6`, CLOSED `6dd00fb2f`): `load_corpus` and `seed_affordances` moved into
  `tools/codebase-map/map_lib.py` and `reuse_lookup.py` imports them back; `tools/codebase-map/house_index.py`,
  `help/reuse.md`, `tools/workflows/reuse-bench.js` and the `codebase-map` dossier's claim on it are new; and
  `rank_harness.py`, `replay-phrases.py` and `selftest.py` read the moved names. Verify every claim your spec makes
  about unit 2's names, paths and behaviour against that landed code before you build on it: where they differ, the
  landed code wins and the claim is a divergence, handed back. TOOL-dLinkedLibrary-71 and -72 regenerated
  `memory/project/code-purpose-pending.txt`; re-render it with `python tools/playbook/code_enrich.py --write` after
  your edits rather than editing it by hand. `tools/codebase-map/gen_map.py` is in your Files touched, so the
  dispatch declares none of `memory/map/generated/`: run the generator and commit what it rewrites. Several of your
  paths are watched by the kickoff manifest (`memory/guides/SESSION-KICKOFF.md` among them): re-stamp its
  `last-audit:` line in the same commit, as the item above says.
- The run's pass checks read one inherited red in `tools/run-gates/selftest-budgets.txt`: the
  `loop definition fixtures` row carries `plants=59`, and `tools/loop/loop_lib.py#PLANTS` holds 61 (DERIVED by the
  `every held leg is budgeted, every budget row resolves` leg). It is not yours; leave that row alone.
- On this node `python` is 3.12; where a kit tool crashes under it at base, run it under `python3` (3.15) and do not
  fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-3`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-3` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-3-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-3, and any file outside its Files touched, the ledger and the generated renders.
