**Serves:** journal TOOL-dLinkedLibrary-61
**Caused-by:** TOOL-dLinkedLibrary-61

# Build brief — TOOL-dLinkedLibrary-61

You build ONE unit from its spec; the spec is the contract and this brief only adds what the spec cannot know.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Build `TOOL-dLinkedLibrary-61` from its spec `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md` and commit it as one pass, so its section 6 criteria hold at the pass tip.

### Items

- This is dLinkedLibrary's build run. Its spec run landed every spec DEFERRED, and this run builds them in the
  build-order table's order from base `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`. Nothing else is in flight in
  this working tree: commit directly here, on `branch/nifty-jennings-f8bf80`.
- Built so far: TOOL-dLinkedLibrary-25, -18, -12, -43, -45, -22, -48, -55, -24, -62, -65, -13, -49 and -6,
  each CLOSED with its pass commit named on its spec's status line. Retired: TOOL-dLinkedLibrary-54, -56 and
  -66 (WONTDO).
- The classes earlier passes went red on, so hold this pass to them: every Python text IO and `subprocess`
  call names `encoding="utf-8"` where it reads text (encoding posture); no shipped file spells a kit path
  such as `tools/memory-tree/...`, a kit deriving its paths from its own location (install-prefix); no
  record or test cites a bare `path:line` (positional); every count in a record you write carries an id, a
  path#symbol, PINNED or DERIVED on its line (writing practice); every new function or inner helper leads
  with a verb `.lexicon.conf` declares, checked with `python tools/lexicon/lexicon.py --suggest <name> --as
  py.function` (TOOL-dLinkedLibrary-6's red-fix 8 is the class).
- This spec is at rev-3 (`4d621e1a9`), re-grounded on `run_tree_kill_py` as TOOL-dDeclaredLoop-42 extracted
  it: S1 and S3 are built already and this pass writes neither. Only `tools/memory-tree/gotchas.py` changes:
  the `run_tree_kill_py` block copied byte for byte from `tools/lib/run_tree_kill.py` above `run_bounded`,
  a module-level `import signal`, and `run_bounded`'s body rewritten as S2 states, its signature and
  contract unchanged.
- AC1 is the new `observe-tree-hang` case of `gotchas.py --selftest`. Observe it by running that case
  alone, or by a direct probe of `cmd_observe` against the same stub, never by running the whole selftest
  suite. Stage the New arm's failing case by running the case against HEAD's `run_bounded`
  (`git stash`-free: a scratch copy of the pre-pass file) and record what it printed.
- AC2 is two commands, `git grep` and an `awk`/`tr`/`diff` slice compare; run both.
- New Python symbols owe `python tools/codebase-map/gen_map.py --write`; stage what it rewrites.
- Touch no `KIT_*_VERSION` constant and no `gov:kit` marker: the lander mints the kit version at landing.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-61`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-61` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass, since `--dispatch` stages rows in it.
- Move the spec's status from `INPROGRESS` to `CLOSED` only in the pass commit, after every edit has landed. Run
  `python tools/memory-tree/gen_build_index.py --write` after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-61-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.

### Gates

Run no gate leg, no suite, no bar. Verify with a fixture or a probe of the code you changed. The pre-commit hook
can run past two minutes: give every `git commit` a 600000 ms tool timeout. The main loop declared the spec's
Files touched in `--dispatch` before your spawn; a path beyond that list (the ledger excepted) needs its own
`--dispatch` with `--writes` before you stage it.

### Non-goals

- A change the spec did not state is a deviation record in `build/`, as the build README's rules say; its
  values are `report` and `author-recorded`.
- Return a divergence (your `why` opening `DIVERGENCE:`) when the spec cannot be built as written; save any draft
  as a patch under the scratch directory and name it.
