# Build brief: unit 93, with three findings its files hold

**Serves:** research DEPL-dShippedRelease-93
**Caused-by:** DEPL-dShippedRelease-93

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-93` from its spec, on this branch, and commit it, with the three findings of items 8 to 10, which sit in the files it edits.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **DEPL-dShippedRelease-151.** `cmd_land` in `tools/push-main.sh` sets `LAND_LOST` when a push fails because the remote never answered, and the attended landing at the end of the file does not, so its outcome record reads `refused` where `unreachable` is true. Set it there the same way, with a plant beside the `class-*` ones that loses the remote after the fetch and reads MISSED without the repair. Nobody has run this case: if the record already reads `unreachable`, say so and change nothing.
9. **The lander suite's budget.** The row `push-main self-test` of `tools/run-gates/selftest-budgets.txt` prices rows 92 to 97 alone. Rows 98, 99 and 100 took 43, 23 and 16 s by direct CLI on node d, as the fix pass 1c1f87584f of DEPL-dShippedRelease-72 read them (PINNED). Add them, and the rows you write, by the row's own proxy method, naming the unit each came from. Do not time the suite.
10. **The `deploy items` leg nears its ceiling.** Its nine cases sum to about 210 s on node d, as DEPL-dShippedRelease-82 read them at a5cec76b59 (PINNED), against the 300 s its row in `tools/govkit/registry.toml` states. If your cases take that sum past 200 s, raise the row to twice the new sum, render `tools/gate-legs.json` with `leg_factory.py --write`, and say what you measured.

### Acceptance

Each criterion in the spec's section 6, observed by a probe of your own code. Items 8 to 10 are outside the spec, so the commit holds the deviation record that says so. Record the observations in the unit's acceptance ledger where the spec or the hook asks for one.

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
