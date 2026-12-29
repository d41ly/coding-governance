# Build brief: unit 57, `ci_emit.py check`'s fixture states its green baseline, so unit 8's row criteria can fail

**Serves:** research DEPL-dShippedRelease-57
**Caused-by:** DEPL-dShippedRelease-57

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-57` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **Its parent may have served it.** DEPL-dShippedRelease-8 was told of this unit before it built. Read its acceptance ledger and its deviation records first, prove section 6 over what stands, and build only what is left. A criterion that a landed case already observes is named in the ledger, not observed twice.
10. **A plant that was red before it was planted proves nothing.** List every in-file case of `ci_emit.py` with what its unplanted command answers, and show a case whose baseline is red failing by that reason and not by its plant's.
11. **Its own work is mostly served.** DEPL-dShippedRelease-8 built `check_fixture_baseline`, the printed baseline and the `--workflow` plants. What is left is AC1's `baseline-red` case and whatever items 8 to 10 find. The rest of this pass repairs reds this build made that no pass leg runs; each is green on main but for item 14, and each is a leg of the closing bar.
12. **`python reads`, the guard arm (`python tools/run-gates/py_reads.py`): one import pulls three kits into thirty-odd legs.** `--guards "<leg>"` prints a leg's closure. `tools/loop/deploy_items.py` near 2174 imports `verdict_backends` of the run-gates kit and near 2424 imports `points` of the runtime kit, and those reach `leg_factory`, `govkit`, `measure_legs` and `reap`. `tools/loop/budget.py`, `claim.py` and `placement.py` import `deploy_items`, so every kit that imports the loop kit now loads all of it, where on main the closure of `gen_build_index.py` stops at the run log. Cut it there and widen no guard for it: read the two answers from those kits' own verbs in a process, as `run_kit_verb` in the same file already does, or move the few names those three modules want out of `deploy_items` into a module with no such import. Keep every exit and printed line. What is still named after the cut is a leg whose own suite imports a module its guard leaves out (`kit walk selftest`, `offer selftest`, `record door fixtures`): add that module's path to its guard, the file and not the folder, in `tools/govkit/registry.toml` or its `kit.toml`, render with `leg_factory.py --write`, and NAME EACH WIDENED GUARD in your return, because unbuilt specs owe those legs.
13. **The params arm of the same leg.** Nine parameters no body reads: `kit_release.py` `check_cadence_case(watch)`, `kit_walk.py` `write_attended_row(root)` and `write_install_order(root)`, `tools/integrations/release.py` `check_halt_over(fields)`, `tools/loop/deploy_fixture.py` `read_lease_word(w)` and `write_green_tree(w)`, `tools/loop/deploy_items.py` `check_core_settled(slug)` and `run_deploy_current(slug)`, `tools/settings-merge.py` `check_refused(name)`. Say for each whether it is dead, and then drop it from the signature and every call, or whether the body forgot it, which is a defect to repair. One row of the `unread-params` ledger, `govkit.py` `run_hole_probes(eid)`, is stale: take it out.
14. **Two ledgers with a stale row.** `core meta-check`: `tools/playbook/core-pending.txt` still holds `practice.security`, which the leg `emitted ci pins` enforces now; delete the row. `loop termination`: `tools/loop/termination-pending.txt` holds six `cycle` rows of `dIndexedDesign`, which has landed; the leg says to delete each. That red is on main too.
15. **Prove each by the function its leg runs.** Say what each printed before and after: `py_reads.py` with no argument, `core.py meta-check`, `termination.py check`. Where the hook refuses the leg's own argv, call its function by `python -c`. Paths you write past the spec's Files touched go in one deviation record that names them all.
16. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
17. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
18. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

### Acceptance

Each criterion in the spec's section 6, observed by a probe of your own code. Record the observations in the unit's acceptance ledger where the spec or the hook asks for one.

### Gates

The spec's section 7 is the close's list, not yours. Run no bar, no gate leg and no `*.test.sh` suite; no slow suite has the owner's opt-in. A new arm is written, and its RED-first reading is the main loop's.

### Non-goals

The spec's section 3. No spec edit, no push, no merge. No file of the build dIndexedDesign, which another session is running.

### Limitations

- Write only under the declared write set. A path you need beyond it is named in your return and in the commit, never one another open pass holds.
- A kit version line is the lander's to mint: do not bump one, except the constants a unit's own scope creates.
- The commit message ends, in this order and with nothing after it: `Pass: <unit-id>`, the `Gov-Session:` line your hook writes if any, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. If the hook appends `Gov-Session:` last and check 49 refuses, write that line yourself above the co-author line.
- Never `git stash`. Never kill a process you did not start.
- Before you commit, clear four classes the fast legs refuse. A tracked file under `tools/` never spells another kit's path, `tools / "<kit>" / "<file>"` included: glob for the file, `next(tools.glob("*/<file>"))`, or use `resolve_kit_dir`.
- A record states no bare figure such as a count or a size: leave it out, or pin it on its line with a `path#symbol` or a unit id.
- A record or a shipped text cites a method section by its tag, `doc.build-method#<anchor>`, and code as `path#symbol`, never `path:line` or a section number.
- Python's `bash` resolves to WSL's on this machine: a program that launches bash uses the kit's own resolver.
- Run `python tools/roles/check_roles.py` only at the main loop: the hook refuses it to you. Say in your return that it is owed, and do not work around it.
