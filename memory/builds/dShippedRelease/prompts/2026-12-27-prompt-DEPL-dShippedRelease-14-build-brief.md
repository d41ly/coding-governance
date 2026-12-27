# Build brief: unit 14, with the late road its record must miss and the parts later units take over

**Serves:** research DEPL-dShippedRelease-14
**Caused-by:** DEPL-dShippedRelease-14

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-14` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **Your cases ride a leg that every full bar pays for.** `tools/loop/deploy_fixture.py --all` runs its cases `CASE_JOBS` at a time, and DEPL-dShippedRelease-56 cut it to about a third at 350a7e0cfe by planting setup records on the hub and folding whole cases together. Keep it so: put your criteria into the world of an existing case where that does not spoil its reading, each check named by its criterion, plant what is only setup, and read a pure function in the case's own process. A walk through the driver is the dear step. Say what each new case took, and move no ceiling.
9. **What the units before you built, at the tip you are cut from, DEPL-dShippedRelease-69 in it.** Read these at HEAD before you write. `run_deploy_items` walks the items of the loop table, `DEPLOY_SLUG_VERBS` and `DEPLOY_SHA_VERBS` in `tools/unattended/unattended.sh` name the verbs, each verb has one adapter row, and `deploy_items.py check-wired` joins item to verb to row (DEPL-dShippedRelease-58): a breakpoint is no item, so say in your return how `--deploy review` reads to that join. `run_records_landing` lands the records from the run's own tree, and every `--deploy close` lands late, from a worktree of its own on `records/<slug>` (DEPL-dShippedRelease-68): S5's review record must ride the first, and nothing of it may be left for the second. `test_records_landing` reads every commit of the range and admits only paths under the build's folder (DEPL-dShippedRelease-59). `test_carry_forward_landing` gives a lease back in place of ending it (DEPL-dShippedRelease-69).
10. **Later units take over parts of this one, on purpose.** The spec's hands-off edges name them: DEPL-dShippedRelease-51 and -52 the pin's base, -60 the first step of the verb, -73 the pass, -79 the value table, -80 the row read, -83 and -85 the disposal's path and count, -90 the stamp, -108 the walk's step. Build this unit's own scope and none of theirs. Keep each of those in one named place, so the later unit edits one function and no copy.
11. **`--trigger` on a finished run is a loosened refusal.** S8 passes the guard for the one subject form alone, and only where the record names this build. Drive the subject `closing`, a `landing:` SHA of another build, a SHA that is no landing, and a record that does not read: each stays refused.
12. **An absent, empty or unknown `review` field holds the close.** That is the term's whole point. Name the reading for each: the field absent, the record unread, the value `lgtm`, and `disposed` with no count.
13. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder joined to its file in one string. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as the attended landing and `cmd_land`, a repair to one is a repair to both.
14. **The cases are slow here.** Several cases of this fixture took from 90 s to beyond 590 s on this machine at c36aeb1b33, and slower beside each other. Run one at a time, give each its own bound above the fixture's, and never read a run your own bound cut off as a miss or as a pass.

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
