# Build brief: unit 54, `emitted ci pins` grades row use only over a `--workflow`, so an adopter's base argv is green

**Serves:** research DEPL-dShippedRelease-54
**Caused-by:** DEPL-dShippedRelease-54

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-54` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and its parents are built since: read the acceptance ledgers and deviation records of those its edges name first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **Its parent may have served it.** DEPL-dShippedRelease-8 was told of this unit before it built. Read its acceptance ledger and its deviation records first, prove section 6 over what stands, and build only what is left. A criterion that a landed case already observes is named in the ledger, not observed twice.
10. **An adopter's own run.** S3 reads the leg green where it ships: show it over a scratch target with no `.github` folder, one with a workflow of its own and one with the emitted file, and name which bar run reads that arm. `adopt-run-gates.test.sh` is a held suite: call its new part directly.
11. **Its own work is mostly served.** DEPL-dShippedRelease-8 built S1's `check_rows_used` and its skip line (deviation 1208). What is left is S3's proof over the shipped leg and whatever item 8 finds. The rest of this pass repairs reds this build made and no pass leg runs. All of them were green on main at `c17b238929`, and each is a leg of the closing bar. Repair the code and not the registry: a registry row is right only where the site is safe as it stands, and then its reason says why.
12. **`install-prefix (shipped surface)`.** `tools/integrations/ci/gov-bar.template.yml` line 36 spells the run-gates folder after the prefix token, which resolves to nothing where that kit is installed elsewhere. Have the render fill the runner's path from what `resolve_kit_dir` answers, as another value token of `VALUE_TOKENS`, and refuse where it answers nothing. The rendered file of a target at gov's own layout keeps its bytes.
13. **Four `shell hygiene` legs.** `tools/runtime/session-tick.sh` 28: the location probe is asked bare; use the scrubbed form the leg prints. `tools/integrations/engines/compose-systemd-host.sh` 187 (`"$file.new"`) and `tools/push-main.sh` near 2035 (`"$d/$sha.$$"`): a temp written at a name anyone can know; use the unpredictable form the leg's remedy line gives. `tools/unattended/unattended.sh` near 6501: the commit of the deploy recommendation follows a stage nothing tested; test it as the leg says, and keep the exit an unchanged record has now. `tools/push-main.sh` reads tab fields with `IFS=$'\t' read` at six places where the registry declares three, near 479, 578, 628, 747, 2015 and 2017: a tab is whitespace to `read`, so an empty middle field shifts the ones after it. Find the three this build added, say for each whether a field can be empty, and repair or declare it on that ground.
14. **`cleanup posture`.** `tools/govkit/govkit.py` near 1167 and 7432, `tools/govkit/offer.py` near 754, `tools/govkit/selftest.py` near 4421 and `tools/runtime/selftest.py` near 815 remove a tree and swallow the error. Call `remove_tree`, the `remove_tree_py` block, inlined from its canonical by `python tools/lib/inline_blocks.py --write` where the file has none.
15. **Three small ones.** `annotations`: `gov:adopter` at `help/currency.md` 118 is no registered marker word; read what that line means and either register the word in `tools/memory-tree/marker-words.toml` or respell it, whichever the marker's readers want. `driver populations`: the usage line of `--lease` spells `<epoch>`, in neither class of `tools/unattended/check-driver-populations.sh`; read how the verb grades the value and put it in the class that is true. `gate-leg conformance`: the purposes of `placeholder-catalogue self-test` (`tools/govkit/entries/check-placeholders.kit.toml`), `integrations release` and `compose-systemd engine fixtures` (`tools/integrations/kit.toml`) and `kit walk selftest` (`tools/govkit/registry.toml`) pass sixty characters; shorten each and render `tools/gate-legs.json` with `leg_factory.py --write`.
16. **Two more.** `slow suites carry the opt-in block` (`tools/check-slow-suites.py`): `tools/govkit/kit_walk.py`, `tools/govkit/offer.py`, `tools/integrations/engines/compose_systemd.py` and `tools/integrations/release_fixture.py` each run a slow row with no opt-in block; give each the block the checker names, inlined by `python tools/lib/inline_blocks.py --write`. `remote literals` (`tools/check-remote-literals.sh`): `tools/govkit/offer.py` near 710 and `tools/workflows/review_replay.py` near 440 spell a remote's name; take the first from what `git remote` prints there, and give the second a remote name of the fixture's own.
17. **Prove each repair by its own leg.** Each is one direct call of a second or two, and its argv is in `tools/gate-legs.json`: `sh_hygiene.py` with `--location-probes`, `--temp-names`, `--stage-commits` and `--quoting`, `encoding_posture.py --cleanup`, `annotations.py check --only markers,grammar,resolve,feature,span`, `check-driver-populations.sh`, `leg_factory.py --conform` and `check-install-prefix.sh`. Say the exit of each before and after. Paths you write past the spec's Files touched go in one deviation record that names them all.
18. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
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
