# Build brief: unit 68, with the seams that already stand and the refusals its new flag owes

**Serves:** research DEPL-dShippedRelease-68
**Caused-by:** DEPL-dShippedRelease-68

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-68` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **Your cases ride a leg that every full bar pays for.** `tools/loop/deploy_fixture.py --all` runs its cases `CASE_JOBS` at a time, and DEPL-dShippedRelease-56 cut it to about a third at 350a7e0cfe by planting setup records on the hub and folding whole cases together. Keep it so: put your criteria into the world of an existing case where that does not spoil its reading, each check named by its criterion, plant what is only setup, and read a pure function in the case's own process. A walk through the driver is the dear step. Say what each new case took, and move no ceiling.
9. **What the units before you built, at 76eaa8316d.** `test_records_landing(slug, root)` in `tools/loop/deploy_items.py` reads the whole range, not one commit, and has a verb, `records-landing --slug`, exit 0 true and 1 false (DEPL-dShippedRelease-59). Ask that verb from the lander rather than write the test again. `run_records_landing` in `tools/unattended/unattended.sh` already spells `records — held · landing queue` on exit 5 and `records — held · landing turn` on exit 6, and gives the ticket back on any other failure: share its body with `run_late_records_landing` where the two do the same thing.
10. **The spec's "a second records commit" now means a second records LANDING.** DEPL-dShippedRelease-4 at rev-9 may put more than one commit in one records landing, and `landing-records` leaves the transition to the caller under `--closing`. Read `run_unlease`, `--deploy close` and `cmd_landed` at HEAD before you decide which call lands late, and record as a deviation whatever already stands.
11. **The lander's new flag is a new way past a fence, so its refusals are the unit.** `--records-after-close` admits only a TERMINAL build lease and a records-only range, both read at the moment of the landing: an unread lease, a remote that does not answer and a loop kit that is absent each refuse, exit 1, nothing pushed. A flag that is given twice, without `--land`, or without `--slug` is a usage refusal. DEPL-dShippedRelease-93 and -103 put the queue and the parents into the same landing road, the attended push and `cmd_land` alike: say in your return which of the two roads the flag reaches.
12. **The worktree S2 makes is under the shared git directory.** Another session's worktree stands beside it. Remove only the one this call made, on every exit, and refuse rather than reuse a path that already exists there, unless it is plainly this slug's own leftover of a killed run: say which you chose.
13. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder joined to its file in one string. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as the attended landing and `cmd_land`, a repair to one is a repair to both.
14. **One check owed from the unit before you.** `test_queue_entry_owed` in `tools/loop/deploy_items.py` puts a build that LEFT the queue back in it when it asks again, and no check drives that branch. Your cases edit `tools/loop/deploy_fixture.py`: add that one reading to `check_unqueued_ask`, or to the world it stands in, at the price of the reads alone. Say in your return that it held.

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
