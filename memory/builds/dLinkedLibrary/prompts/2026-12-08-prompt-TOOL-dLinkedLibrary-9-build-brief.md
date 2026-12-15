**Serves:** journal TOOL-dLinkedLibrary-9
**Caused-by:** TOOL-dLinkedLibrary-9

# Build brief — TOOL-dLinkedLibrary-9

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-9` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-9.md` (rev-6) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Another unit's pass runs beside yours over a disjoint write set; touch nothing outside yours. Commit on your pass branch only.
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
- Rev-5 re-aligned this spec to `507f1fa94`, after TOOL-dLinkedLibrary-8 landed the door's origin
  (`tools/memory-tree/build_records.py#write_new_record`). `tools/gate-legs.json` is rendered by
  `python tools/run-gates/leg_factory.py --write`, never by hand, and it is on the `watch:` list of
  `memory/guides/SESSION-KICKOFF.md`, so re-stamp that manifest's `last-audit:` line in the same commit.
  TOOL-dLinkedLibrary-51 builds beside you over a disjoint write set and owns `help/adopt.md`; your help page
  links it and never edits it.

- Rev-6 follows this unit's first pass, run `wf_b74b1be7-3a5`, which built and verified every rev-5 S-item but
  committed nothing: the hook's codebase-map coverage step refused two legs no dossier claimed. Its whole staged diff
  is `C:/Temp/p9/TOOL-dLinkedLibrary-9-pass.patch`, cut at `92225639a`; replay it with `git apply --index` and keep what
  still holds rather than rebuilding it. Rev-6 then adds D1 to D3 of
  `memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief.md`: the dossier claim in
  `memory/map/features/memory-tree-hygiene.md`, the rank spelled `derive_origin_rank` (as the patch already spells it),
  the check leg's chunk `records`, and the subject-pin, self-test budget and ceiling rows S4 names. A ceiling is taken
  from a direct timed run of the leg's own command, never from the bar. Run the patch's re-renders again over the
  records commit you are cut from, since it moved `memory/builds/dLinkedLibrary/`.
- On this node `python` is 3.12, under which `record find`/`show` and `docs_leg.py --fingerprints` crash at base;
  run them under `python3` (3.15), as the first pass did, and do not fix that crash here.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-9`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-9` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-9-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-9, and any file outside its Files touched, the ledger and the generated renders.
