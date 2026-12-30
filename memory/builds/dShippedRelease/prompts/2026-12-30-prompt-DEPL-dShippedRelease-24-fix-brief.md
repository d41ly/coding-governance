# Fix brief: the closing review's round 1, the settings half of area B

**Serves:** research DEPL-dShippedRelease-24
**Caused-by:** DEPL-dShippedRelease-24

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The closing review of the whole build confirmed findings in the settings merge and its readers, and this pass repairs them before the round is recorded.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-24`, built and merged into the run's branch. Repair the findings below in one commit. The review is `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md`: read each item named below whole, and build the Fix text it carries, the skeptic's where it replaces the finder's, with its Left shift. The deployer's half of that review is already repaired and merged, by the fix pass of `DEPL-dShippedRelease-78`.

### Items

1. **H1**, an ordinary update that can write a project's hooks into the machine-wide managed settings. The refusal is in `run()` of `tools/settings-merge.py`, and a project file outside its tree still merges under `managed`.
2. **M1**, a guard's hook path that may point outside its repository: the writer `derive_guard_rows`, and the reader `checkRowHeld` in `tools/runtime/dispatch.js`.
3. **M5**, the marker for a runtime kit under another name, with no arm.
4. **M6 with L2**, `--check-guards` that crashes on a damaged managed file, the reader `check_guards` in `tools/check-wiring.sh`, and its two branches with no arm. One stub serves both. `print_guard_state` in `tools/govkit/govkit.py` is already repaired.
5. **A path joined from an adopter's value**, found by the writer of unit 178's spec at `071c59cf21` and read by code, not run. `tools/playbook/overlay_rows.py#read_schema_file` joins the adopter's `schema` value to the root unbounded, so an absolute path or a `..` has a TOML file of gov's machine parsed, and a refusal can quote a value of it into an offer's order. Reproduce it over a scratch tree, then refuse a value that leaves the root, by name. If it does not reproduce, say so and change nothing.
6. **Two arms of `tools/govkit/selftest.py` that are RED on the run's branch at `41b32cc438`**: `check_answers_parity`, and the last arm of `check_playbook_hole_modes`. Run each function alone, find whether the arm or the program is wrong, by the commit that parted them, and repair that side. An arm is never loosened to pass.
7. **The records.** Write a record named as `memory/builds/dShippedRelease/build/2026-12-30-build-DEPL-dShippedRelease-78-fix-round1.md` is, for this unit, one line per finding: the arm, the break it was seen RED on and that it is GREEN again. Give each new arm its RED before its GREEN. A repair that departs from a unit's spec gets a deviation record, numbered from 1424.

### Acceptance

- Each of items 1 to 5 has an arm that is RED with its repair taken out and GREEN with it in, the function run alone.
- After an install over a scratch managed directory, `run()` on the scratch managed file leaves both files byte-unchanged.
- `node --check` answers clean over `tools/runtime/dispatch.js`, `bash -n` over each shell file you wrote and `python -m py_compile` over each Python file.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no whole `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

- Every item of the review not named above.
- No spec edit, no push, no merge, no kit version line.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-24`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Write only the paths the pass declares. One more path you need is named in your return with the reason, and is not written.
- Every managed directory a test uses is a scratch one. Never write this machine's managed settings, under `C:\Program Files\ClaudeCode` or `C:\ProgramData\ClaudeCode`, and prove in your return that their listing is what it was before you started.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Never `git stash`. Never kill a process you did not start.
