# Build brief: unit 144, the round-5 spec audit's 32 MEDIUM and 11 LOW findings, batched

**Serves:** research DEPL-dShippedRelease-144
**Caused-by:** DEPL-dShippedRelease-144

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-144` from its spec, on this branch, and commit it, reading items 8 on before you start.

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
11. **What earlier passes left for this one.** S22 owes the arm of DEPL-dShippedRelease-122 AC3. DEPL-dShippedRelease-131 may already have built `test_report_names_landing(facts, verdict, sha, root)`, and DEPL-dShippedRelease-141 may have left the `deploy items` row unguarded with no code change: read both ledgers first.
12. **The last unit of the build.** Nothing after you repairs a gap. Name in your return each item whose proof is a read of text and not a run.
13. **The lander, the unattended kit and the walk are live.** This run lands through them. Drive a change to them in a clone under `%TEMP%/<short>` whose `origin` is a scratch bare remote; show the clone's remotes first, take no live lease, and send no mail or notice. A shell file that grows owes its shell-role row: name it in your return, with the lines it grew by.
14. **Say what is left.** If the pass cannot hold all that is owed, commit what is whole, never half an item, and list each unbuilt item by its S number in a deviation record and in your return.
15. **S17 against DEPL-dShippedRelease-127 AC2.** `check_answers_armed` reads `stream_ownership` alone, since that criterion admits no other answer; S17 widens it to every answer. Read that unit's deviation records and restate its criterion's observation in your own ledger. S22 gives the lander's own suite the arm for its AC3, which that pass drove by hand. And no clone may hold `.process-monitor.conf` when a lander runs in it: one pass started a real process watcher that way, since Git Bash rewrote its exclude pattern. List the clone's root before the first run.
16. **What the pass of DEPL-dShippedRelease-128 left, a lead to check.** S18's one clone per run stands. `mint-descriptors` stands with no gate leg and no call of `check_answers_armed`. `main` reaches `check_regenerate_tokens` through `MINT_CASES`, never by a direct call, and AC6 looks for one by `ast`.
17. **What the pass of DEPL-dShippedRelease-145 left, a lead to check.** S18, S20, S21 and S25, and the clone half of S26 and S31, find their code built. `mint-regenerate-kits` is back in the run with no argument, and also misses on a `FAILED` line of `mint`.
18. **Two small cases no unit holds, found by the fold of DEPL-dShippedRelease-78.** No planted case holds the `not installed` line `cadence.py#run_cadence_row` prints where a row's kit is absent, and none runs the attended recipe `kit_walk.py` prints to exit 0. Plant each in its own program's fixture, each seen to miss on a break, in a scratch copy with no live lease. Record both paths beyond the spec's list.
19. **What the pass of DEPL-dShippedRelease-125 left, a lead to check.** `test_report_names_landing(facts, verdict, sha, root)` stands, with every caller moved. Items of yours that restate the refused pin start from `review_pin.py` as that pass and DEPL-dShippedRelease-131 left it.
20. **One more unplanted answer, found by the last spec batch.** `ci_import.py#read_job_conclusion` leaves a `skipped` row out before it judges a matrix, so success beside skipped reads GREEN, and `neutral` reads RED: no case plants either. Plant both in that program's own table.
21. **What the pass of DEPL-dShippedRelease-138 left, a lead to check.** Its triage record under `build/` names a verdict for each item. `applies = "regenerate"` is on the integrations row `ci-not-declared` and on the row `mint-answer-dash` plants; `mint-no-descriptor` and `mint-memory-tree-stop` stand in `MINT_CASES`; `carry-forward` reads a landing with no readable unit row as a dead probe.
22. **Price your cases.** Each fixture leg is paid by every bar or by the close. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
23. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
24. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
