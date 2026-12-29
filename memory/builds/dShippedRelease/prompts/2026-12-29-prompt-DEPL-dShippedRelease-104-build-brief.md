# Build brief: unit 104, every receipt-writing verb runs `check_install_from`, a preview included

**Serves:** research DEPL-dShippedRelease-104
**Caused-by:** DEPL-dShippedRelease-104

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-104` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and DEPL-dShippedRelease-25, -61, -62, -63, -64 and -97 are built since. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's cases before you write anything, and build only what is left.
9. **What DEPL-dShippedRelease-62 left you.** The `update` half of S2, its preview included, is built, and `_cmd_adopt` calls `check_install_from`. Left are the check of `adopt` ahead of its write lock, which today leaves an empty `.governance/outbox/` in a target it refused, the preview of `adopt`, which exits 0, and S3's enumeration.
10. **The enumeration reads the code and not a list.** A verb added later that writes a receipt and does not ask is what S3 is for: derive the writers from the module itself, and show the arm red over a planted verb that writes one and never asks.
11. **What DEPL-dShippedRelease-101 left you.** A rollback asks too, and `test_vintage_run` names the three it lets through. The refusal's text, which every verb shares, tells its reader to check the release out and run the command again, and on a run that names `--to` the same command refuses the same way: say in it what to change, the commit `--to` names or the policy's value, and move every arm that asserts the old words.
12. **No tag is cut in this repository.** Every case tags a scratch clone under a short path in %TEMP%, and pushes to nothing but a bare repository beside it.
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
