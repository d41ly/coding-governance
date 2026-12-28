# Build brief: unit 30, one red files one patch, and a chain of patches draws on its root's one budget

**Serves:** research DEPL-dShippedRelease-30
**Caused-by:** DEPL-dShippedRelease-30

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-30` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **It is large: five whole steps, one commit each.** S1 with S3, the root and its reader; S2 with S4 and S5, the draw on a closed, a live and an absent lease, and the driver's hold that goes; S6, the release retry; S7, one red and one patch; S8 with the page of S9. Build them in that order. Where a session of yours would end before the last, stop at a whole one, commit it, and return what is left by scope item. A draw that takes the root's lease and cannot give it back is the one outcome to avoid.
9. **What stands, and what moved since the spec was written.** The spec reads HEAD `04fefcde5c`. Since then DEPL-dShippedRelease-1, -4, -5, -13, -15 and -69 are built on this branch: compare each sentence of section 2 with HEAD first, read `resolve_budget_root`, `--lease draw`, `read_landing`, `derive_red_key` and `measure_keep_waiting` as they are, and give in your return each sentence you found answered. DEPL-dShippedRelease-95 and -123 changed how a lease's end and a hand-over are read: a draw's record atop the chain must leave both readings as they were, so drive `--lease status`, `read_lease_epoch` and `read_handovers` over a root that was handed over and then drawn on.
10. **The compare-and-swap is the only fence.** Two clones race through real subprocesses for AC2 and AC3, both orders of arrival and a third that loses twice. Kill the drawer between the acquisition and the push, and show that the next draw ends the hold and counts the row once or not at all, never twice.
11. **A lease somebody holds is not yours to take.** Every road that answers `contention` writes nothing. Show the refs before and after each.
12. **Two hands draw today.** S2 takes the hold and `check_patch_peers` out of `run_budget_draw`. Name every caller that relied on either, and give each new exit of the driver a suite row that asserts its whole message. Run no suite.
13. **The release runner draws from another folder.** S6 edits `tools/integrations/release.py`, where a second unit may be building: change `run_release_promote`'s retry alone, and nothing else there.
14. **The cases are slow here, and two are near their bound.** `engine-two-runs-queue` took 470 s alone at f7a09af21d and `core-routes` 305 s alone at 526759632c against a case bound of 950 s: put nothing more into either. Put a criterion into the world of an existing cheap case where that does not spoil its reading, plant what is only setup, and read a pure function in the case's own process. Run one case at a time with a bound of your own above the fixture's, and never read a run your own bound cut off as a miss or as a pass. Say what each new case took, and move no ceiling.
15. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message, and a call that exits on what its callee prints carries an `# arm-signature:` line. Where one behaviour lives on two paths, a repair to one is a repair to both.
16. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
