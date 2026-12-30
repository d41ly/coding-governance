# DEPL-dShippedRelease-26 — the fix pass of the closing review's round 1, the run-gates half of area C

**Serves:** log DEPL-dShippedRelease-26
**Caused-by:** DEPL-dShippedRelease-26

The builder pass of 2026-12-30, node d, from `598c1a667a`, over the brief `2026-12-30-prompt-DEPL-dShippedRelease-26-fix-brief.md` and the
review `2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md`. It ran no merge bar, no self-test suite and no
gate leg but the naming lexicon. Each arm ran alone, first with its one repair taken out of this pass's own tree, then with it in. The
sections of the two suites were cut out of their files and run by a driver of their own, over scratch repositories under the temp folder.

One line per break: the finding, the arm, the break it was seen RED on, and that it is GREEN with the repair in.

- M1 — `platform_matrix.py bar --fixture --case ci`, the pin set from what `remote_verdict.py pin` printed — RED with the pin derived over the judged workflow alone: the verb named no `gov-bar.yml`, a project with that file alone read `no pin`, and beside `remote-ci.yml` each platform read `HELD` — GREEN, for the platforms and for the `remote-ci` backend, by one id.
- M8 — section 16b of `run-gates.test.sh`, `--native` — RED with its exit fixed at success: a red half and one with no verdict both passed — GREEN.
- M8 — the same section, `--half <S> <tree> <out> bar` — RED with the kind left `held`, which the record of `--bar` shows as well; RED with `GATE_FULL` and `GATE_SELFTESTS` not emptied; RED with the refusal beside a Windows system program out — GREEN.
- M8 — the same section, `--bar` from the Windows side — RED with the record's exit not relayed — GREEN.
- M8 — the same section, no argument — RED with the Windows half's record out; RED with the last record's exit in place of the combiner's — GREEN.
- M8 — the same section, the step that measures the install ahead of a plain bar — RED on a `check_currency.py` that can record alone and that `run_half` does not call; RED on a call whose failure ends the half; GREEN with the call planted as H5 asks. This tree has neither yet, so the arm says it is skipped, and it arms itself when either file changes.
- L1 — `kit_factory.py --fixture --plant undeclared-policy`, and `undeclared-policy-lib` for a kit marked not installable — RED on the arm that was there, which let a quoted and unlisted key pass — GREEN: each is red by name, and `declared-policy` is green beside a quoted key of one word.
- L2 — section 9 of `adopt-run-gates.test.sh`, `--kits` — RED with the filter out: the whole tree ran for each id; RED with the line about an absent kit out; RED on a descriptor whose id moved — GREEN.
- L4 — `selftest.py`, the arm `test_cadence_page` — RED on a page without `tracker-mirror` — GREEN.
- Item 7 — `intake.py fixture --case act-proposes`, and the cases `codex`, `intake` and `act-proposes` of `ratify.py fixture` — RED on this node, which names no `init.defaultBranch` and so makes `master` — GREEN with the branch named in the one class that both build their repository by, `tools/runtime/intake.py#Fixture`.

**M2, and `help/loop.md`,** are words, and no arm reads them. The text of M2 is the skeptic's, with the instruction of finding 25 after it.

**How item 7 was swept.** Each plant of `placement.py`, `probe.py`, `breakpoints.py`, `composition.py`, `splice.py` and `termination.py`
in the loop kit ran alone on this node, and so did the fixtures of `bindings.py`, `commit_queue.py`, `mirror.py`, `returns.py`, `step.py` and
`visual_capture.py` in the runtime kit, whose repositories name no branch. None but the four cases above met the policy kit's refusal.
`loop_items.py` and `position.py` of the loop kit and `supervise.py` and `workspace.py` of the runtime kit ran past their bound and were not
run again, and `session_binding.py` asks for the owner's opt-in. Those five are not known, and no fixture of
another kit was run for this.

**The keys found undeclared.** The check over the tree at `598c1a667a` named keys in nine kits. Those of `run-gates`, `govkit` and
`memory-tree` are declared here. The other six descriptors are no path this pass declares: `gate-lint` owes `retrofit.unseeded`; `improve`
owes `improve.close` and `improve.gates`; `lib` owes `retrofit.unseeded`, `tests.fixture-templates` and `tests.history-verdicts`; `loop` owes
`core.exceptions`; `playbook` owes `roles.effort.default`; and `unattended` owes `tests.history-verdicts`. Until they are listed the leg
`kit conformance` is red, by those names.

**The classes.** Each of the seven has an entry of its own, and none was found covered. `tree-removal-path-from-an-unvalidated-input`
says a removal and not a write, by its name and by the review that named the new one. Four dossiers claim them.

**Where a repair departs from a spec:** the deviation records 1464 and 1465 of this unit.

**What is not done here.** `adopt-playbook.sh` holds the table that runs the plants of `kit_factory.py`, and it owes a row for each of the three
new ones. The purpose of `point.runtime.cadence` in `tools/runtime/points.toml` leaves the copy of the asks out, and the fix pass of
DEPL-dShippedRelease-22 holds that file. `help/verdict-backends.md` and `tools/run-gates/README.md` say that the scope `workflow` pins one file.
The runtime page says which items ship and gives no count, so the count that L4 found wrong has nowhere to go wrong again. What the page
says of each item is read by nobody.
