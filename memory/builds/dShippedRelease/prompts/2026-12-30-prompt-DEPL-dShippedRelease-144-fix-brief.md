# Fix brief: the closing review's round 1, the landing program's half of area A

**Serves:** research DEPL-dShippedRelease-144
**Caused-by:** DEPL-dShippedRelease-144

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The closing review of the whole build confirmed findings in the landing program, and this pass repairs them before the round is recorded.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-144`, built and merged into the run's branch. Repair the findings below in one commit. The review is `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md`: read each item named below whole, and build the Fix text it carries, the skeptic's where it replaces the finder's, with its Left shift.

### Items

1. **H3**, any session's mail reply read as the owner's decision. The proof travels with the answer and is checked at the read, by one shared reader for `read_build_items` and `print_item_rows`. The fixtures that post an owner's option through the plain mail verb move to the proven form in this commit, those of `kit_release.py`, `deploy_fixture.py`, `release_fixture.py` and `owner_fixture.py`.
2. **M1**, a remote landing record that steers a report write outside the repository.
3. **M3**, a remote that did not answer read as a refused landing. Closing ask DEPL-dShippedRelease-149 is part of it: the read case takes containment, not equality. Say in your return whether that ask is answered whole.
4. **M4**, a failed git read taken as an empty answer: the one helper, at all five sites the item names, and its static check.
5. **M5**, one unreadable item that stops the landing queue for every build. A failed git read stays fatal, by item 4.
6. **M6**, a deploy walk stopped at exit 4 that never writes the landing record.
7. **M8**, a disposed landing review that leaves its wait open for good, at the three entry points.
8. **The stale plant `admission-refused`** in `tools/loop/deploy_items.py#check_admission_refused`. It queues a build while the refused `landing.order` is the only policy revision, and `write_queue_entry` now asks `test_parents_admit`, which reads `deps.landing` and raises. The plant fails on the run's branch today. Repair the plant so that it reaches each of its three checks, and change no product code for it.
9. **The unbuilt clause of S29** in the spec of `DEPL-dShippedRelease-144`: `tools/integrations/release.py#read_release_line` bounds its `git rev-list --first-parent`, and a timeout or an empty output raises `ReleaseReadDead`. Give it a case in `release_fixture.py`.
10. **The records.** Write `memory/builds/dShippedRelease/build/2026-12-30-build-DEPL-dShippedRelease-144-fix-round1.md`, one line per finding: the arm, the break it was seen RED on and that it is GREEN again. Give each new arm its RED before its GREEN. A repair that departs from a unit's spec gets a deviation record, numbered from 1364.

### Acceptance

- Each of items 1 to 9 has a case that is RED with its repair taken out and GREEN with it in, run alone by `--fixture --plant <case>` or `--case <case>`.
- The nine plants or cases that touch what you changed most still hold, run one at a time.
- `python -m py_compile` answers clean over each Python file you wrote, and `bash -n` over each shell file.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no whole `--selftest`, no `--all`, and no kit's `adopt-*.sh --check`.

### Non-goals

- H1, H2, M2, M7, M9, M10, M11 and M12 of the same review: another pass takes them, over `tools/runtime/waits.py`, `intake.py`, `cadence.py`, `kits_cut.py` and `tools/push-main.sh`. Write none of those files.
- No spec edit, no push, no merge, no kit version line.
- Findings of the installer review, area B.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-144`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Write only the paths the pass declares. One more path you need is named in your return with the reason, and is not written.
- Never write this machine's managed settings, under `C:\Program Files\ClaudeCode` or `C:\ProgramData\ClaudeCode`.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- `python`'s own `bash` is WSL's on this node, so a program that starts bash uses `tools/loop/loop_witness.py#resolve_bash`.
- Never `git stash`. Never kill a process you did not start.
