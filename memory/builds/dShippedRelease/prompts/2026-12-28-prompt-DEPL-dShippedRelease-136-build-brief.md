# Build brief: unit 136, a table with no confirmed row disposes nothing under a verdict that says findings

**Serves:** research DEPL-dShippedRelease-136
**Caused-by:** DEPL-dShippedRelease-136

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-136` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **Your cases ride a leg that every full bar pays for.** `tools/loop/deploy_fixture.py --all` runs its cases `CASE_JOBS` at a time, and DEPL-dShippedRelease-56 cut it to about a third at 350a7e0cfe by planting setup records on the hub and folding whole cases together. Keep it so: put your criteria into the world of an existing case where that does not spoil its reading, each check named by its criterion, plant what is only setup, and read a pure function in the case's own process. A walk through the driver is the dear step. Say what each new case took, and move no ceiling.
9. **Two askers, one rule.** `dispose-landing` refuses before it files anything, and `check_review_field` fails the same report at the close: both ask one function, as the terms of units 83 to 90 do. Drive the function in the case's own process over a table of reports, and the two askers once each.
10. **What stands.** `check_report_table` is DEPL-dShippedRelease-115's, and DEPL-dShippedRelease-118 has the rows nobody judged. Say in one table which of the three rules answers each pair of verdict and rows, and drive that table in the case's own process.
11. **Read the real reports.** Run the rule over every review record under `memory/builds/` and say how many it would refuse, by verdict, and whether each deserves it.
12. **Another unit may build beside you.** It holds `tools/integrations/` and the policy catalogue. Write none of them.
13. **The worst case is near its bound.** `engine-two-runs-queue` took 470 s alone at f7a09af21d against a case bound of 950 s, and longer beside others. Put nothing more into it: `engine-walk` holds reviews too and is cheap, while `core-routes` took 305 s alone at 526759632c and has little room left, and a pure function is read in the case's own process.
14. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as the attended landing and `cmd_land`, a repair to one is a repair to both.
15. **The cases are slow here.** Several cases of this fixture took from 90 s to beyond 590 s on this machine at c36aeb1b33, and slower beside each other. Run one at a time, give each its own bound above the fixture's, and never read a run your own bound cut off as a miss or as a pass.
16. **One ask rides with this unit: DEPL-dShippedRelease-165.** `read_landing` and the reader of a core verdict answer any failed `git log` as a commit that `is not here` and drop what git wrote; two cases missed on it once each, a moment after the fetch that brought the commit. Make both lines carry git's exit and its own last line, and try the read once more where the same call's fetch named the commit. One helper for both. Drive it with a git that fails once and then answers, and with one that fails twice. Say in your return that it closes the ask.
17. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. DEPL-dShippedRelease-14's pass left it out. The ledger of DEPL-dShippedRelease-69 is the form.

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
