# Build brief: unit 56, with the landing fixture made cheap

**Serves:** research DEPL-dShippedRelease-56
**Caused-by:** DEPL-dShippedRelease-56

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-56` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **DEPL-dShippedRelease-153 is yours, and it is half of this pass.** The leg `deploy items` runs `tools/loop/deploy_fixture.py --all` with no guard in every full bar on every node, and it must be cheap before this build lands. DEPL-dShippedRelease-4's builder estimated it at 1150 s at ad23698c82 (PINNED), with single cases of four to six minutes. First measure where one engine case and one small case spend their time: count the processes each launches and time building the remote, building the clones, and each lander, driver and door call. Write the split in your return. Then cut the largest shares, for example:
   - build the remote and its clones once per run as a template and copy the folders for each case, with every absolute path inside them, the hooks path, the remote's URL and the session binding, written again after the copy;
   - run a check that needs no process of its own, such as a pure function of `deploy_items.py`, in the case's own process;
   - fold a case whose whole world another case already builds into that case, each check still named by its criterion.
   What a case checks may not shrink: list every check line of each case before and after, and show that none is gone. A template that one case can change for the next is worse than a slow leg: prove that the template is unchanged at the end of the run, and make the run red if it is not.
9. **Its bounds, after.** The host ran out of memory while cases overlapped in the last pass, so measure the peak of one case and keep `CASE_JOBS` times that under a quarter of the host's memory, or lower the bound. `CASE_BOUND_S` stays above twice the slowest case. Set the `deploy items` ceiling in `tools/govkit/registry.toml` to twice the wall time you read for all cases at once, and render `tools/gate-legs.json` with `leg_factory.py --write`. If the hook refuses `--all` to you, time the cases by `--case`, `CASE_JOBS` at a time.
10. **Three classes this build has paid a fix pass for.** A shipped file spells no kit folder joined to its file in one string. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message.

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
