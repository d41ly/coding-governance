**Serves:** journal TOOL-dLinkedLibrary-46
**Caused-by:** TOOL-dLinkedLibrary-46

# Build brief — TOOL-dLinkedLibrary-46

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-46` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-46.md` (rev-5) and commit it as one pass, so its section 6 criteria hold at the pass tip.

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
- TOOL-dLinkedLibrary-14 is CLOSED, merged at `1107cd967`, and TOOL-dLinkedLibrary-15 is CLOSED, merged at `925c05dcd` with its
  red fix at `779ada067`: `tools/playbook/gov_code.py --selftest` and `tools/playbook/code_enrich.py --selftest` are the
  tree's, and S1 runs both. Verify each module's `--selftest` exit at your pass base before wiring it, and hand back a
  module that exits non-zero there as a divergence rather than building around it.
- S3's precondition no longer holds as written: unit 15 landed its `code-purpose-pending` `[[ledger]]` table in
  `tools/playbook/kit.toml` with `leg = "playbook render selftest"` already, so there is nothing to re-point. Observe
  AC5 against that row and leave `tools/playbook/kit.toml` unwritten unless AC5's reading says otherwise.
- `tools/run-gates/selftest-budgets.txt` moves only when AC4's reading of the `playbook render selftest` leg exceeds its
  60 s row (PINNED, the `playbook render selftest` row of `tools/run-gates/selftest-budgets.txt`); time the aggregate by direct CLI (`bash tools/playbook/adopt-playbook.sh --selftest`) and write the reading
  into the row's reason only then.
- Units 15 and 16 taught three more: a row of `memory/project/docs-undocumented.txt` that your work anchors must leave
  that list in the same pass; a commit touching a path on `memory/guides/SESSION-KICKOFF.md`'s `watch:` list counts
  toward its ten-commit body check, so name any such path in your return; and a comment or docstring spelling a
  `<path>:<line>` shape reads as a positional producer, so describe such a format in words.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- Each `New arm:` line of section 7 is observed RED by staging the failing case it names, then green; record both
  in the ledger. Fixture repositories go under `%TEMP%/<short-name>`.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- The pass commits, each subject naming `TOOL-dLinkedLibrary-46`, each FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-46` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the last pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-46-acceptance-ledger.md`
  in the last pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells and each `New arm:` line's staged
failing case, by fixture or probe. The pre-commit hook can run past two minutes: give every `git commit` a
600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path
beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-46, and any file outside its Files touched, the ledger and the generated renders.
