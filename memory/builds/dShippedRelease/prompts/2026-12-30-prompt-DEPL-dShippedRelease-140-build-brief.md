# Build brief: unit 140, the `mint-` cases move to `tools/govkit/matrix.py`, so no gov-only fact sits in a shipped kit file

**Serves:** research DEPL-dShippedRelease-140
**Caused-by:** DEPL-dShippedRelease-140

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-140` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **A chain of six, and the earlier one may hold the later one's work.** DEPL-dShippedRelease-122, -126, -127, -128, -140 and -145 all shape one route and its proof. The units before this one were told to build a later unit's final shape where nothing between needs the first. Read their ledgers and deviation records before the spec, prove section 6 over what stands, and build only what is left. Read section 2 of the units after this one too, and do the same.
10. **Never run a mint or a lander over this repository.** Every clone goes under `%TEMP%/<short>`, its `origin` a scratch bare remote made for it, `.process-monitor.conf` left out of its work tree, and no push reaches the real one: show the clone's remotes before the first run. Main put its mint rounds into the same function on the 29th, so the lander's prepare step now mints more than once: read it at HEAD.
11. **What is left to move.** The units before you were told to write each `mint-` case in `tools/govkit/matrix.py` from the start. List what stands in each of the two files, move what does not stand where S2 puts it, and show `ci_emit.py` with no `mint-` case, no import of the deployer beyond what its `apply` cases need and no spawn of the lander. S4's words are wider than that since DEPL-dShippedRelease-74 gave that file its `apply` cases: say in a deviation record what stays and why it is no gov-only fact.
12. **An adopter's own run is the proof.** Install the integrations kit into a scratch target, run its `--fixture` there, and show it exits 0 with no `mint-` line and with each case that needs the deployer saying NOT DRIVEN.
13. **Two bars, one cost.** `matrix.py` with no argument is the leg `govkit acceptance matrix`: say what it took before and after, and where a case takes minutes make it one the leg does not run by default, named in the output.
14. **What the pass of DEPL-dShippedRelease-126 left, a lead to check.** The door and two of the four cases stand. `mint-regenerate-kits`, `mint-no-outcome-kit` and `check_answers_armed` did not stand then; DEPL-dShippedRelease-127 and -128 ran since.
15. **What the pass of DEPL-dShippedRelease-127 left, a lead to check.** `check_answers_armed(deploy, descs)` stands under the name and arguments S3 states, but plants nothing itself: a caller with no clone passes a descriptor that already carries the plant. That unit's own case runs through `mint-moved-kit`. And no clone may hold `.process-monitor.conf` when a lander runs in it: one pass started a real process watcher that way, since Git Bash rewrote its exclude pattern. List the clone's root before the first run.
16. **What the pass of DEPL-dShippedRelease-128 left, a lead to check.** `mint-regenerate-kits` and `mint-no-outcome-kit` stand in `MINT_CASES` of `tools/govkit/matrix.py`, so S2 has nothing left to move. `build_mint_clone` builds one clone per run and resets it between cases, with no push URL and no `.process-monitor.conf`.
17. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
18. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
19. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
