# Build brief: unit 17, `kits.install` and `kits.update`: the walk that closes on dSafePassage's outcomes, the attended hooks, the backlog step, and a fresh install in one pass

**Serves:** research DEPL-dShippedRelease-17
**Caused-by:** DEPL-dShippedRelease-17

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-17` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **It is large: build it in this order and commit once.** S3 and S8, the outcome's `then` and the seeded folder; S2, the one-pass install; S1, the closing word; S4, the hooks' orders; S5, the owner's walk; S6, the backlog step; S9 and S10, the rows and the page. Where a session of yours would end before the last, stop at a whole one, commit it, and return what is left by scope item.
9. **What moved since the spec was written.** It reads HEAD `04fefcde5c`. DEPL-dShippedRelease-16 and -20 came just before you and changed `_cmd_update`, the census of its spawns and the orders: read their acceptance ledgers and deviation records first. `read_kit_hooks` answers the pair `(rows, notes)`, each row `(hook, argv, why)`, and `write_row_order` with the kind `attended-hook` gives the file S4 names. `adopt declarations` is no verb of `core.py` until DEPL-dShippedRelease-28 lands, so an update's row stays `open` with a refusal under `attend` until then: show that, and leave the verb alone. `check_install_from` asks `apply`, `update` and `adopt` for a release tag ahead of their first write, and `install` goes through the first; the census arm wants a mode for each new spawn `update --offer` reaches; `python tools/govkit/harness_census.py` wants a harness that installs to declare itself; and `run_fragment_merges` writes one settings file for each harness the target names. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered or no longer true.
10. **S6 reads one value nobody has ruled on.** Whether a blank `BACKLOG_MODE` means `shards` is a question for the owner, not answered. Build the step and its witness for a conf that names a mode. For the blank one keep what `tools/memory-tree/backlog.py` reads at HEAD, in one named constant or one call of that reader, never a second reading, so a ruling is one edit; and say in your return which behaviours follow from it, the stop a fresh install meets at its first `update --write` among them.
11. **One outcome each, and never a default.** Show each word of the closed set printed by a run that stages it, and an unknown state refused by name. Where two words fit one run, the spec's table gives no order: state the one you chose, and say why in a deviation record.
12. **`then` relaxes nothing outside `install`.** Show, for each kit that gains a row, that plain `apply`, `check` and `update` end as they did before it, and that a kit whose `--check` shares the exit code still reads as failing there.
13. **A walk that dies must be walkable again.** Stop `attend` between a hook's exit and the write of its row, and after a failed row, and show a second run starts where the first one ended. An order's `argv` is read from a receipt a person can edit: run it as a list, never through a shell, and only where the row is one this tool wrote.
14. **Take the ask DEPL-dShippedRelease-173 where it fits S5.** A rollback held at a step whose down only a person may run stops there again after the person ran it, since `run_reverse_walk` asks the witness only where no record stands. `attend` walks the same orders: let its run of a down record what `run_reverse_walk` then passes, or have that walk ask the witness for a row it held, and show both a down that was run and one that was not. Where it does not fit this unit, leave it and say so in your return.
15. **No real target.** Every install and update runs over a scratch repository under a short path in %TEMP%, from a scratch gov where the case needs a tag. Raise no owner item outside a fixture's own mailbox, write no ref of this repository.
16. **Price your cases.** An `install --all` costs minutes. Run it once for AC2 and AC3 together, build every other case over a target of two or three kits, plant what is only setup, say what each took, move no ceiling and run no suite.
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
