# Fix pass — dIndexedDesign: the closing review's round 1, what the two halves left

**Serves:** research TOOL-dIndexedDesign-16
**Caused-by:** TOOL-dIndexedDesign-16

## The brief

### Goal

Finish what the two halves of the round's fix pass left between them. Both are merged. Their records are the two `-fix-round1.md` files of the build's `build/` folder.

### Items

1. `tools/unattended/check-playbook.test.sh` spells a run of one character by a command substitution over `printf`, which the spawn-idiom scan counts as a new site. Use `printf -v`.
2. `render_set_identity` in `tools/unattended/lib-unattended.sh` pipes a variable into `sed` and `sort`, another new site. Bring the scan back to its row with the same output.
3. The planner prompt `p2` of `plan-streams` in `tools/workflows/instructions.toml`, and its render, say `context` prints a `foreign` line per overlap. It prints one line per other build, with that build's overlaps and the unacknowledged ones counted.
4. The comment in `tools/lib/resolve-python.test.sh` that lists the carriers of `run_bounded_py` names `design_lib.py` too, and the suite's parity table reads both blocks that file now carries.
5. Finding M5's fix has a gap. `read_lens_readings` holds a unit a BLOCKED audit's blockers name until its spec's revision moves. Under a disposition that promotes the blocker, that spec takes no edit, so its revision stays, and a further reading at the same revision cannot clear it: with `design.coverage` at `refuse` the unit is never dispatched. The audited hand-out names each unit a promoted blocker is about, orders its spec bumped with a revision-log line naming the promoted unit that took the blocker, and lists it in the coverage-only review it already orders. Where the harness cannot tell which unit a promoted blocker is about, the hand-out says to read it from the audit's report.

### Acceptance

- `python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ':!*.test.sh' ':!memory/'` reports neither file above its row.
- An arm of the `unattended-build self-test` over a promoted blocker finds its named unit in the hand-out, seen red with item 5 taken out and green with it.
- Every template's render matches it.
- Record the observations in a new record of the build's `build/` folder, bound `log TOOL-dIndexedDesign-16`, one line per item.

### Gates

The naming check by the builder. No bar, no gate leg and no `*.test.sh` suite: a new arm of a suite is run alone, cut out. The pass legs run after the commit.

### Non-goals

Nothing the review or this brief does not name. No spec edit but the status flip in your own commit, no push, no merge, no kit version line, no `BACKLOG.md`.

### Limitations

- Write only under the declared write set. A gov-spec-writer edits specs of this build in the run's own tree meanwhile, so leave every spec but this unit's status header alone.
- Leave `memory/project/shell-role.txt` alone: name each shell file you grew with its measured count, and the main loop widens the rows once.
- The commit subject names `TOOL-dIndexedDesign-16` and no other unit id, and the message ends with `Pass: TOOL-dIndexedDesign-16`, the `Gov-Session:` line, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A departure from the review's Fix text takes a deviation record; its number starts at 680.
- No loop in a shell file is fed by a here-string or heredoc over a command substitution, or over a variable assigned from one; a literal backtick is set by `printf -v`.
- The ceiling of `tools/unattended/unattended.sh` holds: no edit adds a `fail` site to that file.
- A record states no bare figure: leave it out, or pin it on its line with a `path#symbol` or a unit id.
