# TOOL-dWellOiledMachine-1010 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1010

No merge bar, no self-test suite and no command carrying a `--selftest` flag ran in this pass, and none of the sixteen
legs is claimed green here. The rest was observed on 2026-12-20 over base `e5bbc4e3f` with this pass's change applied,
on node a.

**Evidences:** TOOL-dWellOiledMachine-1010
**Caused-by:** TOOL-dWellOiledMachine-1010
- AC1 — the grep for the branch name over `AGENTS.md` and `.claude/agents` printed nothing, and
  `tools/roles/render_agents.py --write` printed `unchanged`. The tree already held the render, so S1 changed no file.
- AC2 — the counts were 2, 0 and 0, and all four gotcha citations spell `.md` (PINNED 2026-12-20).
- AC3 — no key of the role schema is missing from the row schema. At the base `hardware` was.
- AC4 — the count was 2 (PINNED 2026-12-20), and `lease` and `quiesce` stand in the `_rf_matrix=` line with one case
  each. This is the text alone: the suite did not run.
- AC5 — `tools/runtime/kit.toml` loads with the one optional row the criterion states. A probe of the layer edges found
  none red, the `tools/runtime/journal.py` one among the allowed.
- AC6 — no unit of the three files lacks a `help` or an `owner`, and the 612 of them hold no repeated `help` and none
  contained in its own text. At the base 603 had no `help` and 403 no `owner` (PINNED 2026-12-20), the spec's figures.
- AC7 — `extract_citations` over the four pages returned none of the seven spans, the grep over `tools` printed
  nothing, and a second `shrink` left the ledger file byte for byte as it was.
- AC8 — over `tools/loop/loop.toml` and `tools/playbook/core-pending.txt`, the counts were 2 and 0 (PINNED 2026-12-20). The part join of `tools/loop/stage_coverage.py`, called as a
  function, returned no unclaimed part.
- AC9 — `tools/run-gates/leg_factory.py --check` exited 0 with `fresh` over 258 legs (PINNED 2026-12-20). No exempt leg's
  purpose passes 60 characters, and the `unguarded_why` is there.
- AC10 — the compare printed six `undeclared site` lines before the rows (PINNED 2026-12-20), and nothing with exit 0
  after them.
- AC11 — each of its five facts held on a `tomllib` load and a read of the two Python files.
- AC12 — over `tools/memory-tree/record-kinds.toml`, `help/runtime.md` and the three writers, the counts were 2, none, 1, 1 and 1 (PINNED 2026-12-20). A replay record written into a scratch folder carried
  the new line.
- AC13 — `scan_reader_keys` returned a result holding all three keys. The absence before the change is the spec's
  reading, and this pass did not repeat it.
- AC14 — over `.githooks/straggler-guard.test.sh`, the counts were 1 and 2 (PINNED 2026-12-20). Two scratch repositories held the behaviour the arms now want: a
  linked worktree whose own config names its own hooks committed, and was refused by the shared hooks once that value was
  unset; and the shipped `pre-push` with no library beside it printed the secret-scan line alone and pushed.

`tools/policy/check_policy.py --fixture reader-coverage` held its 128 assertions, 0 wrong. With the reader shape put back
to its old spelling, the `reader-shim` case alone went red and the run exited 1 (PINNED 2026-12-20). The shape was then
restored.

**Observed by the main loop at the landing:** the `last-audit` line of `memory/guides/SESSION-KICKOFF.md` that S13 needs
over the moved `tools/gate-legs.json`, the spec's Status line, and the four items of the spec's section 4 under "For the
main loop".

**Owed to the close (M6):** the legs of the spec's section 7. Also the RED-first observation of the two
`.githooks/straggler-guard.test.sh` arms as that suite runs them, and of the two parity rows and two hostile verbs of
`tools/unattended/unattended.test.sh` through `check-driver-populations.sh`; the unattended suite itself runs only on the
owner's opt-in. The leg `help reference pages` was refused to this role by the scratch guard, so it is owed too. No unit
of the three instruction files carries a `usage`.

## Deviation — the hygiene guide's kind region is rendered

The spec's files-touched list does not name `tools/memory-tree/HYGIENE.template.md` or `memory/HYGIENE.md`. Both hold a
region rendered from `tools/memory-tree/record-kinds.toml`, and S15 moves the homes of the `health-logs` kind, so one row
of each was stale. `record_kinds.py --write` and then `adopt-memory-tree.sh --render` wrote them, one line in each.

## Deviation — the policy kit's README names the shim reader

`tools/policy/README.md` lists the spellings the reader scan reads and its green fixture cases. It is not in the
files-touched list. S19 adds one of each, so the page gained the shim's spelling and the `reader-shim` case.

## Deviation — the shrink dropped nothing

The spec expects `positional.py shrink` to drop 77 stale rows. Commit `59319a51e`, unit 1001's convergence, had already
dropped 78 (PINNED 2026-12-20). Here it dropped none and only put three rows of dBlankedReceipt, which the merge
`34fc39b85` had appended at the end, into sorted order.

## Deviation — one reworded phrase in the roles page

The spec words the model cell of `tools/roles/README.md` as the `model` of "its last `message`". The cell has no earlier
noun for "its", so it reads "the `model` of the transcript's last `message`".
