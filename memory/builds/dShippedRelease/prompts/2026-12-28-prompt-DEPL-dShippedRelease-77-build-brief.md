# Build brief: unit 77, a first deployment, and what runs read before the file

**Serves:** research DEPL-dShippedRelease-77
**Caused-by:** DEPL-dShippedRelease-77

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-77` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **The spec was re-grounded for you at df598ba24d.** It is rev-8, written against the engine DEPL-dShippedRelease-6 landed. Its F1 and F3 are rulings of the run's driver: build them as they stand. What RUNS is read before the engine's file, so that a change made by hand is refused and never overwritten.
9. **Another unit may build beside you.** It holds `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py` and the unattended driver. Write none of them.
10. **The host script is the one part that touches somebody's machine.** Every value reaches it as a quoted positional argument and none is built into a command string, the policy's pattern being the second fence and not the first. Drive a value with a space, a quote, a `$(`, a newline and a leading dash through each argument and say which fence stopped each. The script is POSIX `sh`: no bash word in it, and `dash` or `sh -n` reads it. A kill between the lock and the swap strands the lock by design: say what the operator does, in the page.
11. **Two reads, and each verb takes the right one.** `read-current` and the comparison may answer what is configured, and `read-back`, `already there` and the check after a swap may not. Drive each verb over each row of the state table in section 4, under both host kinds, and give the count of cells you drove.
12. **This node has docker compose and no systemd.** The spec marks one sentence UNVERIFIED, `LoadState=not-found` for a missing unit. Keep it marked in the page or the header if nothing here can observe it, and say so in your return. Start no container of a real daemon beyond a throwaway project of your own, and take it down.
13. **The leg is held and its budget is an estimate.** `compose-systemd engine fixtures` was priced at 190 s, PINNED at 44bca6d045. You add cases: time the whole fixture alone, once, and raise its row in `tools/run-gates/selftest-budgets.txt` where the reading asks for it, as the row beside it is worded.
14. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as the attended landing and `cmd_land`, a repair to one is a repair to both.
15. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. DEPL-dShippedRelease-14's pass left it out. The ledger of DEPL-dShippedRelease-69 is the form.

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
