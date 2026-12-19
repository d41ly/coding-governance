**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Build brief — TOOL-dLinkedLibrary-11

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-11` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-8) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Commit on your pass branch only.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location; no record, test, fixture or expected-output string cites a bare
  `path:line`, a plant's `src/a.py` at line 1 included: spell such a want through a formatter, as
  `tools/memory-tree/annotations.py#derive_plants` now does with its `site`; no record cites a build-method or
  hygiene section by its number, only by its `doc.` alias tag; every count in a record you write carries an id, a
  path#symbol, PINNED or DERIVED on its line, and a section sign before a digit (`§3 records`) reads as a count, so
  spell it `§3 (OUT)` or by name.
- TOOL-dLinkedLibrary-4's pass taught two more: one help page anchors each `policy:` key and each `script:` verb
  (`python tools/govkit/docs_leg.py` refuses an anchor TWICE), so a page that mentions one another page anchors
  points at that page; and a new function name is verb-led (`python tools/lexicon/lexicon.py --suggest <name>`),
  so the verb-offender pin in `.lexicon.conf` does not move. Where a name cannot be verb-led, re-measure the pin
  with a comment naming this unit, as the file's earlier re-measures are written.
- TOOL-dLinkedLibrary-4 is CLOSED at `f0246739a` with its red fixes at `cf3ced2f3` and `df0d1d1ac`: the
  `check_resolve`, `scan_annotations` and plant table of `tools/memory-tree/annotations.py` are the tree's, and the
  spec's preconditions name them by symbol.
- TOOL-dLinkedLibrary-44 is CLOSED at `fbd9c860f`, merged at `f61d22393`: `scan_comment_lines(root)` and the
  `every-comment-ref` population of `check_resolve` are the tree's, and its `comment-ref-no-note` plant stands. Its
  pass re-pointed the `scope-values` plant's `notes` variant to expect `resolve: 0 rows · 0 findings`; leave both
  plants as they stand. Its pass read 46 dangling comment citations at its tip (DERIVED, TOOL-dLinkedLibrary-44
  AC3): the seed of this unit's S5 is what holds them.
- Section 8 F3 was resolved under the delegated mandate at rev-4 (`verbatim = ["anchor"]`); build it as the spec
  records it.
- The first build pass (run `wf_83275f5f-b0a`) diverged at `c125e99c2` and wrote nothing; rev-5 folds its three
  findings, by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-brief: AC3 reads through gov's own
  `tools/lib/legacy_ledger.py`, the carry verb is gov's own, an adopter re-keys a renamed row by hand (section 8 F4),
  and `scan_comment_lines` is a landed precondition. S6's self-test arm re-points at `shrink_only_lists_not_shrinking`.
- The second build pass (run `wf_eaf4a1dd-0b0`) diverged at `518c96e70` and wrote nothing; rev-6 folds its one
  finding, by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-2-brief: the ledger compare S4 extracts
  is named `check_ledger_rows` (section 8 F5), which the lexicon answers OK, and `.lexicon.conf` stays untouched.
- The third build pass (run `wf_c1eeab85-dbc`) diverged at `9e014c1b2` and committed nothing; rev-7 folds its two
  findings, by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-3-brief: a registered ledger home is its
  population's input, never a citation, so check 14 of `tools/memory-tree/corpus_ids.py` and the `ids:` derivation of
  `tools/memory-tree/gen_build_index.py` leave it out (S9, section 8 F6), `memory/builds/dUnstalledConvoy/README.md` and
  `memory/project/id-orphan-waiver.txt` stay untouched; and every comment block the pass's own hunks touch is cut to
  the cap before the seed (S10, section 8 F7). That pass kept its built work as a patch,
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-11-pass3/tracked.patch`, made at `9e014c1b2`: apply
  it with `git apply --3way`, then build S9 and S10 on top, and re-seed both homes and re-run every generator at
  your own base rather than keep the patch's seeded or generated bytes.
- rev-8 folds the fourth dispatch's refusal, by the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief: this pass may not write
  `tools/memory-tree/gen_build_index.py` (check 49, section 8 F8), so S9 changes `tools/memory-tree/corpus_ids.py` alone;
  drop any hunk of the patch that touches the generator.
- The fourth build pass (run `wf_fa6e5616-a5e`) built every section and committed nothing at `8ef458f2f`: the
  kickoff-manifest ratchet of the pre-commit hook refused it (`MANIFEST check 5`), because
  `memory/guides/SESSION-KICKOFF.md` lists `tools/memory-tree/check-memory-hygiene.sh` under `watch:` and S5 edits that
  file. The main loop has declared `memory/guides/SESSION-KICKOFF.md` with its own `--dispatch --writes`: re-stamp its
  `last-audit:` line in the pass commit with a delta line in the commit message, as TOOL-dLinkedLibrary-1 (`97e6a26f2`)
  and TOOL-dLinkedLibrary-6 (`68bc8e3d5`) did, and touch nothing else in it. That pass kept its built work as a patch,
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-11-pass4/tracked.patch`, made at `8ef458f2f`: apply it
  with `git apply --3way`, then re-seed both homes and re-run every generator at your own base rather than keep the
  patch's seeded or generated bytes. It supersedes the third pass's patch.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- TOOL-dLinkedLibrary-17 is CLOSED at `cc1c23b17`, merged at `6eceed2a8`: its pass taught that a generated output
  such as `memory/map/generated/symbols.json` is admitted undeclared, so run its generator and stage what it
  rewrites, and that a new `exit` site in a selftest script with no test file is pinned by the main loop, so name
  each new refusal site in your return.
- TOOL-dLinkedLibrary-39 is CLOSED at `7ce99e386`, merged at `edb2e9894`: it narrowed `check_feature_anchors` in
  `tools/memory-tree/annotations.py` and its `feature` bullet in `help/annotations.md`, two files this unit
  touches. Build on the tree as merged; leave the feature arm and its two plants as they stand.
- Each `New arm:` line of section 7 is observed RED by staging the failing case it names, then green; record both
  in the ledger. Fixture repositories go under `%TEMP%/<short-name>`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-11`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-11` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-11, and any file outside its Files touched, the ledger and the generated renders.
