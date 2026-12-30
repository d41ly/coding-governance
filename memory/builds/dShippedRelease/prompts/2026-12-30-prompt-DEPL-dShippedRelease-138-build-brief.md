# Build brief: unit 138, the round-4 spec audit's 41 MEDIUM and 10 LOW findings, one batch

**Serves:** research DEPL-dShippedRelease-138
**Caused-by:** DEPL-dShippedRelease-138

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-138` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **Triage before code.** The units this spec lands on are built since, some with its text already in them. Take the scope items in order. For each, find the code it speaks of at HEAD and prove its criterion by the cheapest probe that can fail. Give each one verdict: SERVED with the file and the unit that built it, BUILT here, SUPERSEDED with the unit and record that decided otherwise, or NOT APPLICABLE with the reason. Write the table to a file under `memory/builds/dShippedRelease/build/` as you go, named like the build's other records, with its `**Serves:**` and `**Caused-by:**` lines. Build only after the whole table stands.
10. **A built unit's decision outranks a finding made before it.** Where the pass of a unit chose otherwise and recorded it, the record holds: the item is SUPERSEDED, and you name the record. Where the code is wrong in the way the item says, repair it in the owning file, never beside it.
11. **The mint cases live in `tools/govkit/matrix.py`.** `MINT_CASES`, `--case <name>`, `build_mint_clone` and `check_moved_kit` are there since DEPL-dShippedRelease-122, and nowhere else: S30 and S31 add to them.
12. **S31 is the one that holds up the landing.** Since DEPL-dShippedRelease-122, `cmd_mint` reads `classify_outcome` and `outcome_accepted`, which also accept memory-tree's `not-rendered-here` and the roles kit's `no-governing-doc` in this repository's own root, where neither may pass. Show both accepted at HEAD, then show both refused, and show the one row that carries the key still accepted.
13. **S27 is undone by DEPL-dShippedRelease-141, so do not build it.** That unit takes the guard off the `deploy items` row and restates AC15. Leave the row with no guard, record S27 as SUPERSEDED in a deviation record, and answer AC15 with what the row reads.
14. **S14 in part, and S15.** The row `ci-file-not-ours` stands since DEPL-dShippedRelease-89: it reads code 4 with both probes, so nothing of S14 is known to be left. S8, S9 and S10 are served by DEPL-dShippedRelease-121's rule over every case; AC4 owes the planted row only.
15. **The lander, the unattended kit and the walk are live.** This run lands through them. Drive a change to them in a clone under `%TEMP%/<short>` whose `origin` is a scratch bare remote; show the clone's remotes first, take no live lease, and send no mail or notice. A shell file that grows owes its shell-role row: name it in your return, with the lines it grew by.
16. **Say what is left.** If the pass cannot hold all that is owed, commit what is whole, never half an item, and list each unbuilt item by its S number in a deviation record and in your return.
17. **One fixture row gains the key too.** S31's `applies = "regenerate"` also goes on the outcome row the case `mint-answer-dash` of `tools/govkit/matrix.py` plants, or that case misses.
18. **Two cases are yours.** `mint-no-descriptor` and `mint-memory-tree-stop` do not stand yet: DEPL-dShippedRelease-140 S2 left them to this unit.
19. **Known leads, each to check and not a verdict.** S43's two planted spawns and the sentence S29 and S50 give the Skill's `## Land` section were built by DEPL-dShippedRelease-106. The refused pin that S34 and S35 speak of stands as DEPL-dShippedRelease-125 and -131 left it: `review_pin.py` names a class where it refuses, and a shallow clone is a dead read, exit 2.
20. **Price your cases.** Each fixture leg is paid by every bar or by the close. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
21. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
22. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
