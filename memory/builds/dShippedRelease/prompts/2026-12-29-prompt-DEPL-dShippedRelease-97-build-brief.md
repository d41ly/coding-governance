# Build brief: unit 97, `test_remote_userinfo` ends the ssh exemption on a `:`, as the predicate does

**Serves:** research DEPL-dShippedRelease-97
**Caused-by:** DEPL-dShippedRelease-97

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-97` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and DEPL-dShippedRelease-25, -63 and -64 are built since. DEPL-dShippedRelease-64 kept unit 25's password test beside the block, so `ssh://u:tok@host/r` already fails `check_release_field` today, by the first test and not by the block: S1 moves that answer into the block, and S2 makes the block the whole test. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered or no longer true.
9. **One rule at two ends.** After your change the block and `tools/govkit/upgrade_steps.py#test_credential_bearing` answer alike over every row of `PUBLIC_REMOTE_PLANTS` in `tools/govkit/selftest.py`, and over an ssh address with a password inside another address's query, `https://h/g?x=ssh://u:p@h/g`, which passes the receipt check today: read both over the same list by a probe and give the answers side by side. A row on which they still differ is a finding for your return.
10. **Two shapes are not yours.** The ask DEPL-dShippedRelease-172 names a userinfo that opens with `@` and one holding a raw slash, which neither rule sees. DEPL-dShippedRelease-98 takes them at both ends together. Do not repair one end alone.
11. **The block is carried by its writer.** Render the inline copy with the command `tools/lib/inline_blocks.py` has for it, never by hand, and show its check red with one byte of the copy changed.
12. **Another unit builds beside you.** DEPL-dShippedRelease-7 holds `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/lib/kit.toml`, `tools/run-gates/kit.toml`, `tools/run-gates/README.md` and the help pages `help/runtime.md`, `help/loop.md` and `help/README.md`. Write none of them: where a page would need a word, give it in your return.
13. **Price your cases.** The arms ride `govkit selftest`, whose budget every bar pays. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
14. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
15. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
