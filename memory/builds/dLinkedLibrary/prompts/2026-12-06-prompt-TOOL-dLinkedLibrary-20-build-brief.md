**Serves:** journal TOOL-dLinkedLibrary-20
**Caused-by:** TOOL-dLinkedLibrary-20

# Build brief — TOOL-dLinkedLibrary-20

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-20` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-20.md` (rev-4) and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run, building its specs in the build-order table's order. You build in a pass tree of your own, on the branch the harness gives you, cut from the records commit `passBase` names; the main loop writes spec records in the run's own tree meanwhile, never under your write set. Commit on your pass branch only.
- Built so far, and the classes their reds taught: every Python text IO and `subprocess` call names
  `encoding="utf-8"`; no shipped file spells a kit path such as `tools/memory-tree/...` or `tools/policy/...`, a
  kit deriving a path from its own location; no record or test cites a bare `path:line`, a fixture path included;
  no record cites a build-method or hygiene section by its number, only by its `doc.` alias tag; every count in a
  record you write, or a line a generator writes into a record, carries an id, a path#symbol, PINNED or DERIVED on
  its line, and a section sign before a digit (`§3 records`) reads as a count, so spell it `§3 (OUT)` or by name.
- The unit is data and prose: S1 edits two fields of one row of `tools/playbook/namespaces.toml`, S4 and S5 edit
  prose. AC2 requires the pass to leave every reader it names untouched; a reader that refuses the arming is a
  divergence to hand back, never an edit.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker alone: the lander mints at landing.
- AC3's probe is slow on a cold index (minutes); bound it at ten minutes and say so if it overruns.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-20`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-20` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` in the pass commit, after every edit has
  landed. If the write gate refuses that flip from the pass tree, leave the status and say so in your return: the main
  loop flips it at the merge. Run `python tools/memory-tree/gen_build_index.py --write`
  after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-20-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg is owed to the close.

### Gates

Run no gate leg, no suite, no bar. Verify by the observations section 6 spells: AC1's `tomllib` one-liner, AC2's
`edge_grammar.py --parse` over a scratch `site.md` and its `git diff --stat`, AC3's probe, and AC4's and AC5's greps.
The pre-commit hook can run past two minutes: give every `git commit` a 600000 ms tool timeout.
The main loop declared the spec's Files touched in `--dispatch` before your spawn; a path beyond that list (the
ledger excepted) needs its own `--dispatch` with `--writes` before you stage it.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-20, and any file outside its Files touched, the ledger and the generated renders.
