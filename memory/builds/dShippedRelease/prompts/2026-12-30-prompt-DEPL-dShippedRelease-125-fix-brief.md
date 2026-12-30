# Fix brief: the closing review's round 1, the runtime and lander half of area A

**Serves:** research DEPL-dShippedRelease-125
**Caused-by:** DEPL-dShippedRelease-125

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The closing review of the whole build confirmed findings in the runtime kit and the lander, and this pass repairs them before the round is recorded.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-125`, built and merged into the run's branch. Repair the findings below in one commit. The review is `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md`: read each item named below whole, and build the Fix text it carries, the skeptic's where it replaces the finder's, with its Left shift. The other half of that review is already repaired and merged, by the fix pass of `DEPL-dShippedRelease-144`.

### Items

1. **H1**, a `core-settled` wake whose close failed, recorded as done. The done or not-done contract holds for every row of `WAIT_KINDS`, `run_request_wake` included.
2. **H2**, any text filed under a past landing ratified as a build request. The form is checked at filing, and the finding id only at the read.
3. **M2 with M7**, the lander that records a landing it never made, and the repeated records landing that removes the next run's place. Both change `write_queue_leave`.
4. **M10, then M9**, the cadence plants no leg runs, and the `landed` wake that tests the tip where it means containment. M9's plant guards nothing until M10 is in.
5. **M11**, the session-start cut's decision, never tested.
6. **M12**, the unattended suite's floors. Count by a direct run of the changed blocks alone, and never by running the suite.
7. **Three pages the landing half of this review left behind**, each read against the code merged at `41b32cc438`. `tools/loop/README.md` still says that only exits 3 and 2 of the core write the record, that a disposal answering 2 leaves its file, and that an answer is read by its two words, and it does not say that the queue passes over an entry nobody can read. `tools/runtime/README.md` and `help/runtime.md` do not say that an owner's answer carries its proof, or that a reply without one reads `-`.
8. **The records.** Write a record named as `memory/builds/dShippedRelease/build/2026-12-30-build-DEPL-dShippedRelease-144-fix-round1.md` is, for this unit, one line per finding: the arm, the break it was seen RED on and that it is GREEN again. Give each new arm its RED before its GREEN. A repair that departs from a unit's spec gets a deviation record, numbered from 1404.

### Acceptance

- Each of items 1 to 5 has a case that is RED with its repair taken out and GREEN with it in, run alone.
- A table-driven case runs every wake of `WAIT_KINDS` over a stub that exits 2 and requires `not done`.
- `bash -n` answers clean over each shell file you wrote, and `python -m py_compile` over each Python file.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no whole `--selftest`, no `--all`, and no kit's `adopt-*.sh --check`.

### Non-goals

- Every item of the review not named above.
- No spec edit, no push, no merge, no kit version line.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-125`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Write only the paths the pass declares. One more path you need is named in your return with the reason, and is not written.
- Never start the process watcher of `tools/process-monitor`, and never write this machine's managed settings, under `C:\Program Files\ClaudeCode` or `C:\ProgramData\ClaudeCode`.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- `python`'s own `bash` is WSL's on this node, so a program that starts bash uses `tools/loop/loop_witness.py#resolve_bash`.
- Never `git stash`. Never kill a process you did not start.
