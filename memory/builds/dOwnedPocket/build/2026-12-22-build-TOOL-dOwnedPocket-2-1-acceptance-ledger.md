# TOOL-dOwnedPocket-2 — acceptance ledger

**Serves:** log TOOL-dOwnedPocket-2
**Made-by:** lease-dOwnedPocket
**Caused-by:** TOOL-dOwnedPocket-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which exited 0. Every
observation below is the builder's pass-time probe of this unit's own code on 2026-12-22, node d, in the worktree
of branch `branch/vigilant-swartz-f81614` at `a41518b9`, the spec's base `7f73595e` plus two records commits that
leave `tools/memory-tree/record_kinds.py` at blob `99b9cabf5d8e`. Each fixture run is
`python tools/memory-tree/record_kinds.py --fixture --plant <plant>` from the repository root in Git Bash. A staged
break is a source replacement made in memory: the module's text read, one literal replaced, and the result
executed as `record_kinds` with its real `__file__`, then `run_fixture(<plant>)` called; no file was edited to
stage it. The cited lines of the spec held at their pinned blobs: `record_kinds.py@99b9cabf5d8e:301`, `:1264`,
`:1284` and `:2805`. Two deviations are recorded: deviation 1, the selftest chain's `shows` reach and the
deduplicated run list; deviation 2, two nested helpers outside the inventory.

**Evidences:** TOOL-dOwnedPocket-2
- Rollout, before the fixes — with the eight plants, `build_git_fault`, the fault swap in `run_fixture` and the
  table rows written, and `run_git` and `read_branch_pockets` at blob `99b9cabf5d8e`, each plant was run once in
  the working tree. `pocket-base-absent`, `pocket-base-not-utf8`, `pocket-base-not-blob` and `pocket-orphan` each
  exited 0 and printed `record-kinds: pocket · foreign · another branch's · b row foreign`.
  `pocket-base-not-toml` and `pocket-base-refused` each exited 1 with `record-kinds: RED pocket foreign`.
  `pocket-refs-unstartable` ended in a traceback, `OSError: planted: for-each-ref --format=%(refname) refs/heads
  could not start`. `pocket-base-timeout` ended in a traceback, `subprocess.TimeoutExpired: Command '['git', '-C',
  ..., 'merge-base', 'HEAD', 'refs/heads/b']' timed out after 120 seconds` (PINNED in tools/memory-tree/record_kinds.py@ae4be7f9:304). Each fixture's temp directory was
  removed after the traceback (no `rk-*` directory left under the temp root, a count of 0, PINNED at the pass).
- AC1 — `--plant pocket-base-not-utf8` — at the fix it exited 1 with `record-kinds: RED pocket foreign`, the one
  red line, after `pocket · branches · 2 read · 1 merge-base(s)`. Before the fix it exited 0 with the
  `another branch's` line (Rollout above).
- AC2 — `--plant pocket-base-not-blob` — exited 1 with `record-kinds: RED pocket foreign`, the one red line. Before
  the fix it exited 0 with the `another branch's` line.
- AC3 — `--plant pocket-base-not-toml` — exited 1 with `record-kinds: RED pocket foreign`, the one red line. It was
  red before the fix too, since a parse failure already returned None. Staged break: the nested
  `derive_blob_segments` returning `[]` on `UnicodeDecodeError` or `RecordKindsError` made it exit 0 and print
  `pocket · foreign · another branch's · b row foreign`.
- AC4 — `--plant pocket-base-absent` — exited 0, printed `record-kinds: pocket · foreign · another branch's · b row
  foreign` and counted `1 another branch's · 0 unmatched`. Staged break: `kind is None` returning None in place of
  `[]` made it exit 1 with `RED pocket foreign`.
- AC5 — `--plant pocket-orphan` — exited 0, printed `record-kinds: pocket · foreign · another branch's · b row
  foreign` and `record-kinds: pocket · branches · 2 read · 1 merge-base(s)`. Staged break: `(0, 1)` narrowed to
  `(0,)` made it exit 1 with `RED pocket foreign`.
- AC6 — `--plant pocket-refs-unstartable` — exited 1 with `record-kinds: RED pocket foreign`, the one red line, and
  printed `record-kinds: pocket · branches unread: planted: for-each-ref --format=%(refname) refs/heads could not
  start`. Before the fix it ended in the `OSError` traceback (Rollout above). Staged break: the `OSError` handler
  returning the pair `foreign: b row foreign` made it exit 0.
- AC7 — `--plant pocket-base-refused` — exited 1 with `record-kinds: RED pocket foreign`, the one red line. Staged
  break: `if mb.returncode in (0, 1):` replaced by `if True:` made it exit 0 with the `another branch's` line.
- AC8 — `--plant pocket-base-timeout` — exited 1 with `record-kinds: RED pocket foreign`, the one red line, after
  `pocket · branches · 2 read · 1 merge-base(s)`. Before the fix it ended in the `TimeoutExpired` traceback
  (Rollout above). Staged breaks: `run_git`'s exit 124 replaced by 1, and by 0, each made it exit 0 with the
  `another branch's` line.
- AC9 — the probe the criterion names printed `124 True` on its last line.
- AC10 — owed at the close: the two `python tools/memory-tree/record_kinds.py --selftest` runs, under the three
  staged breaks and restored, are the `memory-hygiene self-test` leg's, which a builder does not run; the
  seen-red line is the main loop's to record. What the pass observed instead, with the three breaks staged in
  memory together (the `if unmatched` guard removed, `(0, 1)` narrowed to `(0,)`, and `foreign` emptied where
  more than one entry is unmatched): `run_fixture(None)` and `run_fixture('pocket-registered')` each exited 0 and
  printed `pocket · branches · 1 read · 0 merge-base(s)`, which the new `test_no_branch_read` term refuses;
  `pocket-owned` exited 1 with `RED pocket owned` and `RED pocket foreign`, no `another branch's` line and a count
  of `0 another branch's · 2 unmatched`, which its new `shows` row refuses; `pocket-orphan` exited 1, which its
  exit-0 check refuses. Unbroken, `--fixture` and `--plant pocket-registered` each printed one line holding
  `· 0 another branch's ·` and none holding ` pocket · branches`; `pocket-owned` printed the
  `foreign · another branch's · b row foreign` line and `1 another branch's · 1 unmatched`. `pocket-foreign`,
  `pocket-lingering` and `pocket-stray` kept their exits (0, 1 with `RED pocket gone`, 1 with `RED pocket stray`).
- AC11 — the probe the criterion names printed `run_git`'s docstring naming "A timeout is exit 124 with the
  timeout named on stderr and no output", and `read_branch_pockets`' naming "none where it is not a blob, is not
  UTF-8 or does not parse" and "only a registry the merge-base does not hold counts as absent".
- AC12 — owed at the close: `record_kinds.py --check` is the `record-kinds` leg, which the role's hook refused to
  the builder. What the pass observed instead: `check_pockets('.', read_record_kinds('.', 'tools/memory-tree'),
  'tools/memory-tree')`, called by a `python -c` probe over this repository's live common dir, returned no red and
  the count line `pocket · 76 entries of C:/projects/coding-governance/.git · 15 git's own · 61 matched · 0 another
  branch's · 0 unmatched` (figures PINNED at the pass, the live common dir) with no branch read. A direct
  `read_branch_pockets('.', 'tools/memory-tree', ['no-such-entry'])` read this repository's branches through the
  new `read_batch_objects` batch and returned no pair and `pocket · branches · 24 read · 0 merge-base(s)` (PINNED at
  the pass). The same call with a line feed in `kit_rel` returned no pair and `pocket · branches unread: the
  registry's path ... holds a line break`.
- seen-red — `memory-hygiene self-test` — red `1dcd3f8476` — green `1dcd3f8476` — `run_git` mapping a timeout to exit 1 in place of 124, so the arm's `--plant pocket-base-timeout` exited 0 reading `foreign` as another branch's, and exited 1 with `RED pocket foreign` once restored; the `--selftest` runs AC10 names stay owed under the owner's `slow suites:` opt-in

What this does not check: a real slow git or a real missing binary, since every fault is planted beneath
`run_git` in-process; the `0 merge-base(s)` count; which exit a timeout maps to beyond its being neither 0 nor 1;
and the `--selftest` predicates themselves, which only the owed AC10 runs execute.
