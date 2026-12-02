# the two costliest legs: cost profiles, alternatives and recommendations

**Serves:** research TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 TOOL-aHonedLegs-5
**Made-by:** owner
**Caused-by:** TOOL-aHonedLegs-1


Every reading below was taken on node `a` on 2026-12-02 beside the measurement session's running
bar, so each is a contended reading and no quiet reading exists. The wrapper is a read-only timing
script that patches `subprocess.run` and sets `GIT_TRACE2_EVENT`; it is not tracked.

## The worst news first

- No figure here is a quiet-node wall. Each expected wall is a ratio applied to aDietedBar's quiet baseline, and is an estimate until the bar is re-measured.
- The acceptance matrix exits 1 under an agent: its installed `micro-format gate selftest` prints `owner opt-in absent`. The matrix's verdict with that suite running was not measured.
- The two sibling legs, `pass-order history` and `brief-recorded`, do not share the mechanism and got no fix.

## Subject 1 — `routed commits name a specced unit`

Command: `python tools/memory-tree/routed_commits.py`, at `d10208f4a`.

| Phase | Count | Seconds | Source |
|---|---|---|---|
| whole run, whole history | 17321 processes | 1635.0 s | PINNED, the wrapper's `routed-whole.json` |
| whole run, `GATE_PUSH_BASE` five commits back | 17323 processes | 1447.7 s | PINNED, `routed-range.json` |
| awk, one process per distinct text | 16182 processes | 963.9 s | PINNED, `routed-whole.json` |
| `git log -S`, one per rescope row and ledger line | 1102 processes | 529.7 s | PINNED, `routed-whole.json` |
| the deviation join's `read_population` | 1 call | 1583 s | PINNED, the cProfile table in `routed-whole.json` |
| the leg's own grading | — | about 30 s | DERIVED, the wall less the join |

The join the leg hosts, `tools/memory-tree/deviation_join.py`, is report-only: it never moves the
exit, and it repeats whole-history work on every push whatever the pushed range is.

### Alternatives

1. **Batch and concurrency, no cache — BUILT as TOOL-aHonedLegs-3.** One awk process strips every
   text, the kit's program unchanged behind a state-reset rule; the same pickaxe commands run under
   a bounded worker count.
   - Equivalence: the same child commands produce the same bytes, consumed in the old order. Test: `cmp` of old and new output over whole history and a pushed range, and two parity arms in the self-test.
   - Invalidation: none, nothing is stored.
   - Parallel-safety: each pickaxe is a read-only git process; the spawn counter is behind a lock.
   - Test it could lose: a text containing the sentinel, or awk state leaking across texts; the parity arm plants both.
   - Files: `tools/memory-tree/deviation_join.py`, `tools/memory-tree/routed_commits.py`, `tools/memory-tree/README.md`.
   - Smallest losing probe: remove the reset from the wrapper rule and the strip-parity arm reds.
2. **One history walk in place of the pickaxes.** One `git log --raw` per record folder and one
   `git cat-file --batch` answer every row's first-appearance question in process.
   - Equivalence: must reproduce the pickaxe's answer under history simplification and renames. Test: the two answers compared for every row of the live population.
   - Invalidation: none.
   - Parallel-safety: one process, no shared state.
   - Test it could lose: a row whose text left and re-entered a file, or a renamed file.
   - Files: `tools/memory-tree/deviation_join.py`.
   - Smallest losing probe: a fixture row added, removed and re-added across a merge.
3. **Cache the answers in the history verdict store.** `tools/memory-tree/history_store.py` keyed
   by row text and head.
   - Equivalence: holds only while the key captures everything the pickaxe reads.
   - Invalidation: any new commit touching the path, and any change to simplification; no cheap sound key was found.
   - Parallel-safety: the store's own lock.
   - Test it could lose: a stale answer after a history rewrite of a record folder.
   - Files: `tools/memory-tree/deviation_join.py`, `tools/memory-tree/history_store.py`.
   - Smallest losing probe: amend a commit that introduced a row and read the cached commit id.
4. **Reimplement the strip or the pickaxe in Python.** Set aside: a second copy of the kit's awk
   program and of git's rename detection, with nothing to hold the two in step but a parity gate.

### Recommendation

Alternative 1, already built at `d54ccc397`. Measured: whole history 1635.0 s to 330.5 s and the
pushed range 1447.7 s to 288.8 s, with 1102 pickaxes before and after and 17321 processes down to
1138. (PINNED, `new-whole.json` and `new-range.json`) Applied to the quiet baseline of 707.3 s
(PINNED, TOOL-aDietedBar-1) the same ratio gives an expected wall near 145 s. (DERIVED) The
pickaxes are now about four fifths of what remains, so alternative 2 is the next step if the leg is
still too slow on a quiet node.

## Subject 2 — `govkit acceptance matrix`

Command: `python tools/govkit/matrix.py`, at `958edb8a0`.

| Phase | Seconds | Source |
|---|---|---|
| whole run, exit 1 | 5874.9 s | PINNED, the wrapper's `matrix-2.json` |
| shapes 1 to 4 and the role-move arms | 48.4 s | PINNED, `matrix-2.live.jsonl` |
| scratch install shape | 5076.2 s | PINNED, `matrix-2.live.jsonl` |
| of which `bash adopt-playbook.sh --selftest` | 5028.6 s | PINNED, `matrix-2.live.jsonl` |
| default install shape | 205.9 s | PINNED, `matrix-2.live.jsonl` |
| aged install shape | 118.4 s | PINNED, `matrix-2.live.jsonl` |
| aged update shape | 420.9 s | PINNED, `matrix-2.live.jsonl` |

The run started 183 direct children and 8905 git processes. (PINNED, `matrix-2.json`) One installed
leg is the matrix: the playbook self-test, whose Python half ran 2291.6 s alone and whose shell
plant tables take the rest. (PINNED, `render-selftest.json`)

### Alternatives

1. **Concurrent fixture children inside the self-test — the Python half BUILT as TOOL-aHonedLegs-4, the shell half SPECCED as TOOL-aHonedLegs-5.** The
   Python half starts its fixture children together and each arm reads its own result; the shell
   half starts the rows of a table together and grades them in table order.
   - Equivalence: the same children, the same argv, results consumed in the old order. Test: `cmp` of old and new self-test output in one scratch copy, exit included.
   - Invalidation: none, nothing is stored.
   - Parallel-safety: each child builds its fixture in a directory of its own.
   - Test it could lose: an arm reading a neighbour's result; the reversed-results break reds it.
   - Files: `tools/playbook/render_playbook.py`, `tools/playbook/adopt-playbook.sh`.
   - Smallest losing probe: hand the results back reversed.
2. **Run the matrix's install shapes concurrently.** Shapes 5, 6 and 7 each build a scratch
   install of their own and share nothing.
   - Equivalence: each shape's checks are unchanged; only the order of printed lines must be restored. Test: `cmp` of the matrix's output against a serial run.
   - Invalidation: none.
   - Parallel-safety: needs each shape's scratch root and ports proven disjoint.
   - Test it could lose: two shapes writing one path under the user's home.
   - Files: `tools/govkit/matrix.py`.
   - Smallest losing probe: run two shapes at once and diff each one's scratch tree against a serial run's.
3. **Cache the installed self-test's verdict.** Keyed on the tree hash of the installed kit, since
   the scratch install's content is a function of the tree.
   - Equivalence: holds only if the key covers every input, the interpreter and git included.
   - Invalidation: any change under the kit, its dependencies or the toolchain; `GATE_FULL` must bypass it.
   - Parallel-safety: needs a store with a lock.
   - Test it could lose: a kit edit outside the keyed paths.
   - Files: `tools/govkit/matrix.py`, a store.
   - Smallest losing probe: change a file the key omits and read a green verdict.
4. **Fewer processes per fixture.** A fixture child starts about ten git processes; an in-process
   fixture builder would start none. Set aside: it changes what the arms exercise.

### Recommendation

Alternative 1. Measured for the Python half: 2291.6 s to 457.4 s with 621 children before and
after and identical output. (PINNED, `render-selftest-new.json`) The shell half is specced and not built: its spec holds one open question for the owner, the
script's shrink-only row in `memory/project/shell-role.txt`, so no wall is measured for it.
After both, shapes 6 and 7 are the matrix's largest part, about 745 s contended (DERIVED), so
alternative 2 is the next step. No expected quiet wall is stated for the matrix: the shell half is
unmeasured, and the Python half alone moves only part of the leg.

## The sibling legs

| Leg | Wall | Processes | Source |
|---|---|---|---|
| `pass-order history` | 165.5 s | 169 git | PINNED, the wrapper's `pass-order.json` |
| `brief-recorded` | 125.4 s | 31 git | PINNED, `brief-recorded.json` |

Both are bound by a bash loop around one long-lived `git cat-file`, not by awk or pickaxe spawns.
Neither shares the mechanism, and no fix was designed.

## What becomes the longest leg

With both subjects at their expected walls, `memory hygiene` at 316.3 s is the longest quiet leg.
(PINNED, TOOL-aDietedBar-1)

## Coverage trades, listed and not recommended

- Holding either leg off the push floor, or re-tiering it.
- Making the deviation join run only at the close: it is report-only, but its lines leave the push.
- Narrowing the join's population to the pushed range.
- Raising either leg's ceiling.

## Not measured

- Any quiet-node wall.
- The matrix whole, after the fixes.
- The matrix with the micro-format suite running, and the bar's own `routed-commits selftest` and `playbook render selftest` legs: each is a slow suite and waits on the owner's typed opt-in.
- The whole bar.

## Open owner decisions

- TOOL-aHonedLegs-5 waits on its open question: widen the script's row in `memory/project/shell-role.txt`, or hold the script at its present size. Its builder returned without a commit.
- Re-measure both legs on a quiet node before any ceiling is restated.
- Give or withhold the slow-suite opt-in for the three suites above.
- Build the single history walk, alternative 2 of subject 1.
- Build concurrent install shapes, alternative 2 of subject 2.
- The worker bound is eight in all three units; the bar's own pool width may call for less.
- The builders' commits carry the charter's trailer and the main loop's carry the harness's; one of the two is to be made the rule.

## Note of 2026-12-03

- TOOL-aHonedLegs-5 is built at `7980fdfe5`, the owner having answered its open question with a widen of the size-ledger row. The whole installed self-test printed identical output before and after and went from 2463.8 s to 612.6 s in one scratch copy, contended. (PINNED, the unit's acceptance ledger) The lines above that call the shell half specced and unmeasured describe 2026-12-02.
- The same command took 5028.6 s inside the matrix profile before any fix. (PINNED, `matrix-2.live.jsonl`) The matrix has not been re-run whole.
- A correction to subject 1, alternative 1: the strip-parity arm plants the texts that leak awk state and plants no text holding the sentinel. Such a text is stripped by its own process, and no arm observes that path.
- The closing review of 2026-12-03 confirmed no blocker; its medium and low items are filed as one ask in the build's backlog.
