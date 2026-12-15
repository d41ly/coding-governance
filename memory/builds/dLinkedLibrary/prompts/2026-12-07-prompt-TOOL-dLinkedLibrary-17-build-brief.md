**Serves:** journal TOOL-dLinkedLibrary-17
**Caused-by:** TOOL-dLinkedLibrary-17

# Build brief — TOOL-dLinkedLibrary-17

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-17` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-17.md` (rev-6) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
  `check_feature_anchors`, `scan_comment_lines` and plant table of `tools/memory-tree/annotations.py` are the tree's,
  and the spec's preconditions name them by symbol.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- A first attempt of this pass, at `59d405b56`, wrote and probed S1 to S7 and committed nothing: the pre-commit hook
  found `memory/map/generated/symbols.json` stale, and the builder read it as outside the write set. It is not:
  `--dispatch` names it an effective generated output, which every pass may rewrite and `--check-commit` admits
  undeclared, and declaring it beside `tools/codebase-map/gen_map.py` is the pairing `--dispatch` refuses. Start
  from that attempt's staged diff, `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-17-pass.patch`
  (`git apply --check` it first, and re-verify each claim it makes against the spec), run
  `python tools/codebase-map/gen_map.py --write`, and stage every generated file it rewrites with the pass.
- That attempt found the live `memory/DECISIONS.md` row TOOL-dLinkedLibrary-1 carrying `decides=record-kind.decision`,
  a namespace no registry holds, which the decision site now reads: leave `memory/DECISIONS.md` alone, since it is
  a shared record outside the write set, and name the row in your return; the main loop owns its fix.
- Each `New arm:` line of section 7 is observed RED by staging the failing case it names, then green; record both
  in the ledger. Fixture repositories go under `%TEMP%/<short-name>`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-17`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-17` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-17-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-17, and any file outside its Files touched, the ledger and the generated renders.
