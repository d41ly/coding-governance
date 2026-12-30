# Build brief: unit 78, the round-1 spec audit's 77 minors, batched: the Readers of what unit 10 retires, the legs and rows each unit owes, honest failure states, and the observations that read the wrong thing

**Serves:** research DEPL-dShippedRelease-78
**Caused-by:** DEPL-dShippedRelease-78

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-78` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **Triage before code: most of these stand already.** The spec batches findings against specs, and the units they land on are all built since, many with the fix in them. Take the items in order, S1 to S77. For each, find the code it speaks of at HEAD and prove its criterion by the cheapest probe that can fail. Give each one verdict: SERVED with the file and the unit that built it, BUILT here, SUPERSEDED with the unit and record that decided otherwise, or NOT APPLICABLE with the reason. Write the table to a file under `memory/builds/dShippedRelease/build/` as you go, named like the build's other records, with its `**Serves:**` and `**Caused-by:**` lines. Build only after the whole table stands.
10. **What the driver knows of it, each a lead to check and not a verdict.** S38 was served by DEPL-dShippedRelease-26. S26, S28 and S72 say themselves that unit 10 served them. S51 and S53 are closed by DEPL-dShippedRelease-59 and DEPL-dShippedRelease-60. S54 to S57 and S64 land on DEPL-dShippedRelease-16, which built part of them. S61 is thought to be still owed. Of S12, what is left is that the leg `deploy items` also runs `deploy_items.py --selftest`, by the case `items-selftest` of `deploy_fixture.py` that AC7 names: AC24 fixes the argv. S1 and S2 read `ended-legs.txt` as it is at HEAD.
11. **A built unit's decision outranks a finding made before it.** Where the pass of a unit chose otherwise and recorded it, the record holds: the finding is SUPERSEDED, and you name the record. Where the code is wrong in the way the finding says, repair it in the owning file, never beside it. Change nothing a finding does not name.
12. **Never a second home.** S42 and S43 remove a duplicate rather than add one, and S36 and S59 each reuse a verb that stands: call it. S10 and S11 add rows to descriptors, so run the function behind `kit conformance` over them.
13. **Rendered files are rendered.** `tools/gate-legs.json`, `memory/HYGIENE.md`, `memory/guides/UNATTENDED-PROTOCOL.md` and `.claude/hook-packs.json` come from their sources by their own writers. `tools/unattended/PROTOCOL.template.md` may not grow: S76 is neutral or shorter. A shell file that grows owes its shell-role row: name it in your return, with the lines it grew by.
14. **The lander and the unattended kit are live.** This run lands through them. Drive a change to `tools/push-main.sh`, `tools/unattended/unattended.sh` or `tools/loop/deploy_items.py` in a clone under `%TEMP%/<short>` whose `origin` is a scratch bare remote; show the clone's remotes first, and take no live lease.
15. **Say what is left.** If the pass cannot hold all that is owed, commit what is whole, never half an item, and list each unbuilt item by its S number in a deviation record and in your return. An item left out silently is the one failure this unit cannot recover from.
16. **What the pass of DEPL-dShippedRelease-9 left, a lead to check.** S33 is answered there: the compare reads with the carriage returns taken out and the write keeps the file's line ending. S45's `PROBLEM_PIN` is drained by its rendered rows, and the two `[[runbook_exempt]]` rows of `tools/govkit/registry.toml`, `lib` and `govkit`, excuse nothing any more: take them out if the parity check stays green without them. Moving a descriptor field its table shows owes `python tools/playbook/render_playbook.py --render-scope runbook --target .`
17. **One red to repair first, made by DEPL-dShippedRelease-140.** `python tools/govkit/matrix.py --case mint-not-shipped`, run whole for the first time by the driver, exits 1: its row on the emitter's cases looks for `mint-` anywhere in the output, and the output prints the path of the scratch project, which is itself named `mint-not-shipped`. No case of `mint` is in that output. Read the case names off the emitter's own `fixture ·` lines instead of the whole text, so the folder's name cannot answer, and show the row red over one planted `mint-` case and green without it. Then run the case whole once and say what it took.
18. **Price your cases.** Each fixture leg is paid by every bar or by the close. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
19. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
20. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
