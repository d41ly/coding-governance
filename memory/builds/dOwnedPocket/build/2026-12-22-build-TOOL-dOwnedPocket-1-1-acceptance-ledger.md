# TOOL-dOwnedPocket-1 — acceptance ledger

**Serves:** log TOOL-dOwnedPocket-1
**Made-by:** lease-dOwnedPocket
**Caused-by:** TOOL-dOwnedPocket-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-22, node d, in the worktree of branch
`branch/vigilant-swartz-f81614` at `af391894`, the run branch after its merge of main at `5e16e090`. Each
fixture run is `python tools/memory-tree/record_kinds.py --fixture --plant <plant>` from the repository root
in Git Bash; each staged break is a monkeypatch in one `python -c` process over `tools/memory-tree/`, and no
file was edited to stage it. The cited lines of the spec were probed at their pinned blobs and each held:
`record_kinds.py@88adb94dab72:88` and `:158`, `README.md@a42944323424:369` and `:397`,
`push-main.sh@a997008885a5:27` and `:36`, `check-memory-hygiene.sh@f498724c94cb:85` and
`2026-12-14-spec-TOOL-dLinkedLibrary-116.md@16a2a36a9aa7:80`; at the pass each of the first four sits one line
lower. The `record-kinds` leg's ceiling read 122 in `tools/gate-legs.json`. Three deviations are recorded:
deviation 1, the one pass commit in place of the two-pass rollout; deviation 2, AC7's pinned figure; deviation
3, two identifiers the inventory does not list.

**Evidences:** TOOL-dOwnedPocket-1
- AC1 — `--plant pocket-foreign` — at the rule it exited 0 and printed
  `record-kinds: pocket · foreign · another branch's · b row foreign`, `record-kinds: pocket · branches · 2 read · 1 merge-base(s)`
  and a count line of `0 matched · 1 another branch's · 0 unmatched`. Against BASE's `check_pockets`, with the
  plants and table rows written and the rule not yet, it exited 1 with
  `record-kinds: RED pocket foreign: no row's ...`, the only red. That red-at-BASE run was in the working tree,
  not at a commit (deviation 1). Staged break: `read_branch_pockets` returning no pair made it exit 1 with
  `RED pocket foreign`.
- AC2 — `--plant pocket-owned` — exited 1 with `RED pocket owned: ... and no local branch adds one since its
  merge-base with HEAD; ...`, still printed `pocket · foreign · another branch's · b row foreign`, and counted
  `1 another branch's · 1 unmatched`. Against BASE it exited 1 with both `foreign` and `owned` red.
- AC3 — `--plant pocket-lingering` — exited 1 with `RED pocket gone`, after `pocket · branches · 2 read · 1
  merge-base(s)`. That line shows branch `b`'s registry declares `gone`, so the merge-base subtraction is what
  reds the entry. Staged break: the merge-base batch answered with every registry absent, so nothing was
  subtracted, and the plant exited 0 printing `pocket · gone · another branch's · b row gone`.
- AC4 — `--plant pocket-stray` exited 1 with `RED pocket stray` after `pocket · branches · 1 read · 0
  merge-base(s)`, so the lone `main` was read and dropped. `--plant pocket-registered` exited 0 and printed
  `record-kinds: pocket · stray · stray`, with no `pocket · branches` line. `--fixture` with no plant exited 0,
  and its count line read `10 entries ... · 10 git's own · 0 matched · 0 another branch's · 0 unmatched`, with
  no `pocket · branches` line.
- AC5 — owed at the close: `seen_red.py --build dOwnedPocket` reads the `memory-hygiene self-test` line the main
  loop records. Under deviation 1 no commit holds the plants beside BASE's `check_pockets`, so the red sha
  this criterion names does not exist. The new arm's RED-first observation, `record_kinds.py --selftest` with
  the branch read returning no pair, is the close's, run under the owner's `slow suites:` opt-in.
- seen-red — `memory-hygiene self-test` — red `e2ef995bf9` — green `e2ef995bf9` — `read_branch_pockets` patched to return no pair, so the arm's `--plant pocket-foreign` exited 1 with `RED pocket foreign`, and exited 0 printing `foreign · another branch's · b row foreign` once restored
- AC6 — `grep -n "another branch" tools/memory-tree/record_kinds.py tools/memory-tree/README.md` named
  `record_kinds.py:92`, the module docstring's pocket-arm sentence; `:164` to `:166`, its WHAT IT DOES NOT
  CHECK paragraph, naming a row another branch has not committed; and `:1298`, the `check_pockets` docstring.
  It also named `README.md:370`, the `--check` row, and `:400` and `:402`, the "What it does not check" sentence.
- AC7 — owed to the lander's mint. `KIT_MEMORY_TREE_VERSION` is untouched by the pass and reads 2.202 at the
  pass, already above the pinned 2.201 (deviation 2).
- AC8 — `check_pockets(root, read_record_kinds(root, 'tools/memory-tree'), 'tools/memory-tree')` was called
  by a `python -c` probe over this repository's live common dir. It returned no red and the count line
  `pocket · 76 entries of C:/projects/coding-governance/.git · 15 git's own · 61 matched · 0 another branch's ·
  0 unmatched` in 0.02 s, with no branch read. The `--check` leg's own run is the close's. The parse split
  kept every row: `read_record_kinds` returned the 74 rows a direct `tomllib` read of the registry returns, DERIVED by that read at the pass.
  It kept the three refusal texts too: `does not parse` for bad TOML and for bytes that are not UTF-8, and
  `` `record-kind` is not an array `` for a scalar. An absent registry read `None`.
- S2 — fail closed, NOT OBSERVED by any fixture. A monkeypatched `run_git` refused `for-each-ref`, and
  `pocket-foreign` printed `pocket · branches unread: git for-each-ref refused: fatal: planted refusal` and exited
  1 with `RED pocket foreign`. A refused `merge-base` printed `branches · 2 read · 1 merge-base(s)` and
  exited 1 with the same red.

What this does not check: no fixture reaches `git merge-base` exiting 1 for unrelated history, nor a merge-base
registry that does not parse; and no arm asserts the `0 merge-base(s)` count, so the dropping of a branch
none of whose segments matches can be removed with every arm green. Its only effect is the count, a cost.
