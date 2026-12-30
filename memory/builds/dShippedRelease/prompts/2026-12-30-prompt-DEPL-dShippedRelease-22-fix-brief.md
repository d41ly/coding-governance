# Fix brief: the closing review's round 1, the integrations half of area C

**Serves:** research DEPL-dShippedRelease-22
**Caused-by:** DEPL-dShippedRelease-22

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The closing review of the whole build confirmed findings in the release tick, the adapters and the emitted workflow, and this pass repairs them before the round is recorded.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-22`, built and merged into the run's branch. Repair the findings below in one commit. The review is `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md`: read each item named below whole, and build the Fix text it carries, the skeptic's where it replaces the finder's, with its Left shift.

### Items

1. **H4 with M4 and M5**, the adapter probe printed unredacted, the limit on which secret an adapter sees, and the refusals of the header check and of `new` that no case drives. One `--fixture` of `adapters.py` may hold the cases of M4 and M5.
2. **H5**, the emitted workflow that is always red where `currency.on-behind` is `red`. The record-only form is in `tools/run-gates/check_currency.py`, and `run_half` in `tools/run-gates/run-held-wsl.sh` takes the same step.
3. **H6, the page alone.** The registry a project would own is filed as an ask of this build and is not built here. `help/release.md` and the integrations README say that adding a verify adapter edits a file of the runtime kit, that `receipt sync` then reds, and that an update replaces the row, so it is added again after one.
4. **H7**, the daily release tick that cannot run on the node tick: the row's `host-key`, and the page corrected to match.
5. **M3**, the lease fence on writing a release record: the three cases, `record`, `promote` and the retry.
6. **M6 with M7**, the guards of the three held legs of the integrations kit, dropped with an `unguarded_why`, and the manifest rendered.
7. **L3**, the negative control of `stale-rollback` run by `--all` as a child.
8. **The records.** Write a record named `memory/builds/dShippedRelease/build/<today>-build-DEPL-dShippedRelease-22-fix-round1.md`, one line per finding: the arm, the break it was seen RED on and that it is GREEN again. Give each new arm its RED before its GREEN. A repair that departs from a unit's spec gets a deviation record, numbered from 1444.

### Acceptance

- Each item that changes code or adds a case has a case that is RED with its repair taken out and GREEN with it in, run alone.
- No output of a release tick holds a token that an adapter's probe printed.
- In a fresh scratch clone with `currency.on-behind = "red"`, the emitted workflow's measure step leaves a record the currency leg can grade.
- `bash -n` answers clean over each shell file you wrote, and `python -m py_compile` over each Python file.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no whole `--selftest`, no `--all`, and no kit's `adopt-*.sh --check`.

### Non-goals

- B1, H1, H2 and H3 of the same review: unit `DEPL-dShippedRelease-179` takes them, over `tools/integrations/ci_import.py` and `tools/run-gates/remote_verdict.py`'s `read_anchor`.
- M1, M2, M8, L1, L2 and L4: another pass takes them, over the run-gates kit and its pages.
- No spec edit, no push, no merge, no kit version line.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-22`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Write only the paths the pass declares. One more path you need is named in your return with the reason, and is not written.
- A generated file is rendered by its own program, never edited by hand: `tools/gate-legs.json` by `python tools/run-gates/leg_factory.py --write`, and `help/reference/` by the reference renderer.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- `python`'s own `bash` is WSL's on this node.
- Never `git stash`. Never kill a process you did not start.
