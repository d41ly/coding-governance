# Build brief: unit 25, the receipt's schema 5: `release`, `source_remote` and the step that raises it

**Serves:** research DEPL-dShippedRelease-25
**Caused-by:** DEPL-dShippedRelease-25

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-25` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **FIRST, the ask DEPL-dShippedRelease-166, on which S8 stands.** Every read of gov's upgrade steps refuses today, so the row S8 adds could never be walked. `python tools/govkit/upgrade_steps.py list` prints `tools/govkit/steps.toml [[upgrade]] row 1 key id: 'govkit/receipt-schema-4' names the registry entry 'govkit', whose own descriptor declares its steps`. The registry entries `govkit` and `lib`, each `installable = false`, came with DEPL-dShippedRelease-21 at `9e86647ec9`; `read_steps` in `tools/govkit/upgrade_steps.py` refuses a `steps.toml` row whose id names any entry. `update` reads the same rows for its step walk and its rollback.
9. **The rule to build for it.** An entry whose registry row reads `installable = false` declares no steps of its own and claims no step id: its steps stay in `steps.toml`, each read with `entry` None, so `test_step_owed` answers owed over every target, which can never claim that entry. Do not move the rows into the two descriptors: no receipt names those entries, so a step there would be owed by nobody, and a landed row is frozen where it stands. An `[[upgrade]]` row in such a descriptor is refused, naming the file, the row and `steps.toml` as its home. A `needs-kit` naming such an entry is refused too, since no target could ever owe the row. Read `installable` from the registry row, whose equality with the descriptor's `selfcheck` already holds.
10. **Every other reader of that list.** Follow `read_registry_at` and `read_registry_entries` to each caller in `tools/govkit/upgrade_steps.py`, the succession rows' check included (a `[[retired]]` id or successor), and to `tools/govkit/step_gate.py`, `tools/govkit/upgrade_walk.py` and `tools/govkit/govkit.py`. Say in the return what each does with such an entry, and repair one only where a probe shows it wrong. A historic commit's registry holds no such row and must read as it did.
11. **Its arm.** The class was not seen because each fixture's registry is its own. In `tools/govkit/selftest.py`, beside the arms of the step grammar, add: the real registry and the real `steps.toml` read whole, with the two ids above among the rows and each owed over a receipt that claims the default kits; the two refusals of item 2; and a read of a fixture registry whose entry lacks the mark, still refused as today. Do not run the suite: call each arm's own function directly, and show each RED with your edit taken out.
12. **`update` over it.** Show by one of the module's own fixtures, or by a throwaway target, that an `update --write` over a registry holding such an entry walks a `steps.toml` step named after it. `python tools/govkit/upgrade_steps.py fixture update --plant unclaimed` and `fixture walk --plant needs-kit` both hold today and must still.
13. **Its page.** `help/upgrade-steps.md` states where a step is declared: say in one sentence where the steps of an entry no target receives live. Change no other page unless it says something this makes false.
14. **It stands when** `python tools/govkit/upgrade_steps.py list` exits 0 and prints every declared step, `govkit/receipt-schema-4`, `lib/python-floor-3.15` and your `govkit/receipt-schema-5` among them, and each new arm of items 8 to 13 holds and misses with its edit out. It widens this unit past its spec: write the deviation record that says so.
15. **What moved since the spec was written.** It reads HEAD `04fefcde5c`. Since then `test_step_owed` answers which steps a target owes, by its receipt's `kits` and the running update's claims, at `31f432ffd3`; `derive_pending_steps` returns a pair; `read_python_floor` stands (DEPL-dShippedRelease-10); `read_release_tags` stands in `tools/govkit/kit_release.py` (DEPL-dShippedRelease-3); and `run_fragment_merges` writes more than one settings file. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered.
16. **The receipt of this repository is not yours to move.** `.governance/install.json` stays as it is in your commit: the lander's own update walks the new step over it. Run no `update --write` and no step's `up` against this checkout; every case works on a scratch gov and a scratch target under a short path in %TEMP%.
17. **A receipt in the wild must survive both ways.** Show one receipt written by the code before your change walked up, rolled back to its own bytes, and walked up again, and one a kill leaves between the up and the walk's record.
18. **Price your cases.** The arms ride `govkit selftest`, whose budget every bar pays. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
19. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, such as `_cmd_apply` and `_cmd_adopt`, a repair to one is a repair to both.
20. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.
21. **One usage row is owed from the unit before.** `help/deploy.md:673` tells a person to run `tools/loop/placement.py record --request <key>`, and that entrypoint has no `[[usage]]` row, so the docs check is red at `fa0a0ffedf`. Give it its rows in `tools/govkit/usage.toml` beside those of `{prefix}/loop/budget.py`, with the verb and flags the program itself takes and the anchor the docs check asks for on the page, and show the check's own reader resolving it. The list of undocumented commands takes no new row. `help/deploy.md` is yours for that anchor alone.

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
