**Serves:** journal TOOL-dLinkedLibrary-25
**Caused-by:** TOOL-dLinkedLibrary-25

# Revision brief — TOOL-dLinkedLibrary-25, after its builder's divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

DIVERGENCE: memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md cannot be built as written at HEAD 2c43aa99. Three things in it disagree with the tree:

(1) §2 S9, §6 and §4 Files touched. S9 bumps KIT_MEMORY_TREE_VERSION and KIT_CODEBASE_MAP_VERSION on the branch. The repo's rule says otherwise: `tools/push-main.sh` (head comment, TOOL-aMendedFleet-65) says "KIT VERSIONS ARE MINTED HERE, NOT ON A BRANCH … A branch therefore owes no bump", and `tools/govkit/govkit.py#cmd_mint` writes the bump at landing. The precedent commit is 63f049dd6, "mint: kit versions onto origin/main …". Even taken as written, S9's carriers that `tools/check-kit-versions.sh` grades include `tools/memory-tree/BUILD-METHOD.template.md` and `memory/guides/BUILD-METHOD.md`. Every `*.template.md` marker and its dogfood render must agree. Neither file is in Files touched, and BUILD-METHOD is a governance carrier that no F4 grant names. The spec needs to drop S9, since the lander mints it, or name both BUILD-METHOD paths and the grant.

(2) §6 AC5. The criterion diffs against `5fede642:memory/DECISIONS.md` and expects "exactly five pairs". Since 5fede642, 45 rows have landed in memory/DECISIONS.md, all additions with none removed (measured with the AC5 command at HEAD). So after S3 and S4 the diff prints those 45 additions as well as the five re-keyed pairs, and the criterion cannot hold. DECISIONS.md is unchanged between the build base 1f80ac23 and HEAD, so AC5 needs that base, or the records commit's parent, in place of 5fede642. Its `figure: PINNED` line should be re-pinned to match.

(3) §2 S8 Readers and Files touched. The Readers line says an adopter's `kind: note` record is READER NOT IN TREE. But `tools/memory-tree/check-memory-hygiene.test.sh` has a fixture, the one placed before case 217 (`printf … kind: note … > memory/gotchas/treader-quote.md`), that writes a `kind: note` gotcha and then runs `gotchas.py --write` with its output silenced. Once `note` is refused, that fixture's INDEX write fails silently and the fixture tree changes under the hygiene suite. The spec needs to name that file as a reader, add it to Files touched, and say what its fixture becomes, for example `kind: class` with a `No machine gate.` body.

Two smaller points for the same revision:
- `.memory-tree.conf`'s check-20 comment says "the three are rows of `memory/project/row-duplicates.txt`". F5(a)'s drain makes that false, and F5 took `.memory-tree.conf` out of Files touched. It is the same stale-record class this unit corrects.
- §4 Evidence says the rendered map README differs from the copy "in exactly the `codebase-map/` spellings". At HEAD it also differs on lines 9 and 10 (the "a ledger population" wording). S1's `--write` covers this either way.

Nothing was written or committed. The only change in the tree is the staged RUN.md row that was there before this pass. No draft patch exists.

### Items

- This is dLinkedLibrary's build run. Its spec run landed every spec DEFERRED, and this run builds them in the
  build-order table's order from base `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`. Nothing else is in flight in
  this working tree: commit directly here, on `branch/nifty-jennings-f8bf80`.
- Built so far: nothing of this build; this is build order 1.
- This spec's section 8 carries forks the run resolved on 2026-12-04 under the mandate (marks reading
  `RESOLVED (agent, 2026-12-04, delegated)`, the brief `2026-12-04-prompt-TOOL-dLinkedLibrary-25-fork-sweep-brief`).
  Each pick was the spec's own recommendation and its fork text says what that option builds: build the pick,
  and where a Scope step, Files touched or a criterion still describes the state before the fork, the resolved
  fork governs. If the two cannot both hold, return a DIVERGENCE naming the sections rather than choosing.
- `memory/DECISIONS.md` is in `.unattended.conf`'s `SHARED_RECORDS`, which no `--dispatch` may declare. So S3 and
  S4, with F5's drain of `memory/project/row-duplicates.txt`, land in ONE commit of their own BEFORE the pass
  commit: subject `records(dLinkedLibrary): TOOL-dLinkedLibrary-25 S3 and S4 — the decision log's strays and
  duplicate ids corrected`, final trailer block `Pass: none` beside the `Co-Authored-By:` line. Every other item
  lands in the pass commit, and the acceptance ledger names that records commit's sha for AC4 to AC6.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line.
- `tools/gate-legs.json` is GENERATED by `leg_factory.py --write`, never hand-edited. Keep logic in Python and
  call bash only as a thin shim.

### Acceptance

- One pass commit, its subject naming `TOOL-dLinkedLibrary-25`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-25` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass, since `--dispatch` stages rows in it.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` only in the pass commit, after every edit has
  landed. Run `python tools/memory-tree/gen_build_index.py --write` after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.

### Gates

Run no gate leg, no suite, no bar. Verify with a fixture or a probe of the code you changed; a new suite's own
file may be run directly to stage its refusals RED. The pre-commit hook can run past two minutes: give every
`git commit` a 600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before
your spawn; a path beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you
stage it. A staged file on the kickoff manifest's `watch:` list needs `memory/guides/SESSION-KICKOFF.md`
re-stamped in the same commit; new Python symbols owe `python tools/codebase-map/gen_map.py --write`.

### Non-goals

- A change the spec did not state is a deviation record in `build/`, as the build README's rules say; its
  values are `report` and `author-recorded`.
- Return a divergence (your `why` opening `DIVERGENCE:`) when the spec cannot be built as written; save any draft
  as a patch under the scratch directory and name it.
