**Serves:** journal TOOL-dLinkedLibrary-14
**Caused-by:** TOOL-dLinkedLibrary-14

# Build brief — TOOL-dLinkedLibrary-14

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-14` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md` (rev-6) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Another unit's pass may run beside yours over a disjoint write set; touch nothing outside yours. Commit on your pass branch only.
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
  `check_feature_anchors`, `scan_comment_lines` and plant table of `tools/memory-tree/annotations.py` are the tree's,
  and the spec's preconditions name them by symbol.
- TOOL-dLinkedLibrary-11 is CLOSED, merged at `de531c465` with its red fix at `4dbe6079b`: its pass taught that a
  command a help page shows in a fence or a code span is tested against a `[[usage]]` verb row of
  `tools/govkit/usage.toml` (`python tools/govkit/docs_leg.py` names an UNROWED page command), so a command you
  show needs its row, and a row needs one anchor with the fingerprint `docs_leg.py --fingerprints` prints; and that a
  path a kickoff manifest lists under `watch:` (`memory/guides/SESSION-KICKOFF.md`) refuses a commit until that
  manifest is re-stamped, so name any such path in your return before you write it.
- TOOL-dLinkedLibrary-21 is CLOSED, merged at `e4651fef9`: the record's `code_meta` `languages` cell carries its
  `none:<ext>` entries, which this unit's floor reads; read them through
  `tools/playbook/code_record.py#derive_code_record`, never a second reader.
- `help/code.md` is new: every command it shows in a fence or a code span needs its `[[usage]]` row in
  `tools/govkit/usage.toml` and one anchor, anchoring no `policy:` key or `script:` verb another page under `help/`
  anchors (`python tools/govkit/docs_leg.py` names a TWICE); `help/code-languages.md` is unit 21's page to link from,
  outside your write set, so name the link in your return if it is owed.
- No path in your Files touched is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`.
- TOOL-dLinkedLibrary-107 is CLOSED, merged at `21c46230f`: `tools/drift-audit/drift_report.py` now carries the
  `kit_stamp_re` inline block, its `ESCAPE_STAMP_PATTERNS` opening with `*KIT_STAMP_RES`, and
  `tools/lib/resolve-python.test.sh` carries its `kit_stamp_re` row in `PARITY_ROWS`; your `scan_words` copy and row
  sit beside those, never in place of them. Its `budget` arm keys a long comment block by its first comment line
  holding text and no kit stamp, so a block you lengthen past the cap in a file you touch needs its row in
  `memory/project/untouched-long-blocks.txt` raised through `python tools/memory-tree/ratchet.py widen`, or the block
  cut; `python tools/memory-tree/annotations.py check --only budget` reads it by hand.
- The deviation from cl-dClosedLoop-0251 that S8 and section 8 F1 owe is written: the main loop recorded it through
  `python tools/memory-tree/gov_record.py new deviation` as
  `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-14-deviation-1022.md`. Write no deviation
  record of your own, and cite that one in your ledger for S8.
- This unit's first pass (workflow run `wf_704c727e-fd6`) built every S-item, probed AC1 to AC8 and committed nothing,
  only because the deviation record lay outside its write set. Its staged work is the patch
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-14-pass.patch`, which applies with
  `git apply --index` at the pass base. Read it, verify it against the spec, apply what holds, re-run
  `python tools/codebase-map/gen_map.py --write`, and observe each criterion and each `New arm:` red again before you
  commit.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- TOOL-dLinkedLibrary-17 is CLOSED at `cc1c23b17`, merged at `6eceed2a8`: its pass taught that a generated output
  such as `memory/map/generated/symbols.json` is admitted undeclared, so run its generator and stage what it
  rewrites, and that a new `exit` site in a selftest script with no test file is pinned by the main loop, so name
  each new refusal site in your return.
- Each `New arm:` line of section 7 is observed RED by staging the failing case it names, then green; record both
  in the ledger. Fixture repositories go under `%TEMP%/<short-name>`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-14`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-14` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-14-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-14, and any file outside its Files touched, the ledger and the generated renders.
