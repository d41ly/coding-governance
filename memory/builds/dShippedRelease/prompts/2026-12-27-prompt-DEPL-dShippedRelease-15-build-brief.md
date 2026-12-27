# Build brief: unit 15, with the factory that writes its kit, the unit beside it and the effects it must refuse

**Serves:** research DEPL-dShippedRelease-15
**Caused-by:** DEPL-dShippedRelease-15

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-15` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **This is a new kit, so the factory writes it.** `python tools/playbook/core.py new tool-kit integrations --layer layer.integrations` (DEPL-dShippedRelease-10) makes the descriptor and the registry entry, and `tools/govkit/govkit.py`'s conformance gate grades every key of it: run that gate's verb over your kit alone and say what it printed. A new kit owes a layer row, a feature dossier claim in the codebase map, version markers, a README, its leg rows through `leg_factory.py` rather than by hand in `tools/gate-legs.json`, and a suite budget row for each held suite. DEPL-dShippedRelease-21, -65 and -100 closed three of the ways a kit used to be half made: read their ledgers.
9. **Another unit builds beside you.** DEPL-dShippedRelease-51 is open in a worktree of its own and holds `tools/loop/deploy_fixture.py`, `tools/workflows/review_pin.py` and `tools/workflows/README.md`. Write none of them. Your cases live in `tools/integrations/release_fixture.py`.
10. **What the units before you built, at e6cb056d43.** `read_landing` and `read_core_verdict` stand in `tools/loop/deploy_items.py`, and its green road is where `run_release_slot` hangs. The `kits` segment beside `release` in `PROGRAM_SEGMENTS` is DEPL-dShippedRelease-10's. The deploy walk reads `step.deploy` alone, so your items, at `step = "none"`, stay out of it: `deploy_items.py check-wired` must still answer 0 refused. `gov-deployer` and its `verify` return are DEPL-dShippedRelease-23's, and `intake.py`'s `landing` origin is DEPL-dShippedRelease-13's.
11. **Thirteen later units take over parts of this one.** The hands-off edges name them. Build this unit's own scope and none of theirs, each part in one named function, so the later unit edits that function and no copy.
12. **Every promote is an effect on somebody's production.** The fixture's stub engine is the only engine here. Each refusal is read before any write, an unreadable current id, lease, record or policy value is never read as empty or as green, and a lost compare-and-swap records nothing and releases nothing. Name in your return each state you drove and each you did not.
13. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder joined to its file in one string. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as the attended landing and `cmd_land`, a repair to one is a repair to both.
14. **A large unit commits once, and says what it left.** Run each case alone, with a bound of its own. Where a criterion cannot be reached in this pass, say so plainly and leave it out of the ledger rather than answer it from the code.
15. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. DEPL-dShippedRelease-14's pass left it out. The ledger of DEPL-dShippedRelease-69 is the form.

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
