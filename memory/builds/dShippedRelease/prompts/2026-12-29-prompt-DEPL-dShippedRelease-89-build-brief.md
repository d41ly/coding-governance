# Build brief: unit 89, A render that writes nothing fails `apply`, and a stale workflow says so

**Serves:** research DEPL-dShippedRelease-89
**Caused-by:** DEPL-dShippedRelease-89

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-89` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **What its parents left.** DEPL-dShippedRelease-8, -54, -57 and -74 have all written `ci_emit.py` and the kit's outcome rows since this spec: read their acceptance ledgers, their deviation records and the file at HEAD before the spec's own evidence. Build only what is left, and name in the ledger a criterion a landed case already observes.
10. **A failure must name its own remedy.** The stale file is one the project's receipt may record as rendered by gov, or one it does not. Say what `update` does with a receipt row whose file is no longer rendered, and show that the printed line tells the operator which of the two acts applies.
11. **Standard error and the reported line.** S2 prints to standard error, and `apply` is to carry that line. Read how the installer takes a stopped adopter's words, and show the operator sees this one and not an earlier line of the same run.
12. **Whose file it is decides the answer.** DEPL-dShippedRelease-87 saw that `must_not_exist` on the `ci-not-declared` row fails a project which asked for nothing and wrote a `gov-bar.yml` of its own. A file is gov's only where its first line is the emitter's marker. So a marked file with no table is stale and the operator is told so; an unmarked one is the project's, is named by no failure and stays as it is. Show both through `apply`, `install` and `update`, and say it in a deviation record where the spec's words are narrower.
13. **One red to repair first, made by DEPL-dShippedRelease-88.** `python tools/govkit/harness_census.py` exits 1: `ci_emit.py` runs the deployer's `apply` over scratch projects and never sets `GOVKIT_INSTALL_FROM` to `any-commit`, so its cases are refused as soon as one release is behind HEAD. Set it for the runs the module makes, in process and in a child alike, and put back what stood there before. Show the census at exit 0, and show each `apply` case holding in a clone whose HEAD is past a release tag. DEPL-dShippedRelease-87's spec says that unit 88 takes out the row `ci-rendered`; unit 88 kept it, so read the row as it stands.
14. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
15. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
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
