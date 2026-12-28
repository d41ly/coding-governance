# Build brief: unit 3, `kits.cut`, the annotated release tag and its generated notes

**Serves:** research DEPL-dShippedRelease-3
**Caused-by:** DEPL-dShippedRelease-3

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-3` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **It is large: build it in this order and commit once.** S1 with S11, the tag reader and the key; S2 to S4, the span, the notes and their check, all pure over planted refs; S5, the cut; S6, the cadence; S13 with S8 and S7, the wake, the row and the host; S9, S10 and S12, the rows of record and the page. Where a session of yours would end before the last, stop at a whole one, commit it, and return what is left by scope item. A cut that pushes a tag its own check has not passed is the one outcome to avoid at every step.
9. **S13's refusal contradicts a row that stands.** It refuses an event outside `CADENCE_EVENTS = ("landed",)`, and `tools/runtime/points.toml` holds the row `release` of DEPL-dShippedRelease-15 with `events = ["record.release", "record.release-exit"]`, the record events the module's own docstring admits. As written, the release tick would be refused at 213b6f5881. Build it so: an event is `landed`, which wakes a row, or a tag `record.<kind>` as a record names itself, which wakes nothing yet and says so in the docstring; any other is refused, `pushed` of AC14 among them. Show the shipped `release` row registering after your change, and write the deviation record.
10. **Other sentences the tree has already answered.** The spec reads HEAD `04fefcde5c`. Since then: `run_cadence_row` fills a row's argv through `render_adapter_argv`, so that part of S8 stands and F7 is built; one cadence row ships, so section 4's "No cadence item ships" is no longer true and AC12's rows are read beside it; `OWNER_ITEM_KINDS` holds the release kinds; `read_landing` has the exits and the record keys DEPL-dShippedRelease-1, -95, -113 and -136 left it; `tools/govkit/kit.toml`, `item.kits.version` and the `kits` program segment stand. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered.
11. **The reader of upgrade steps refuses today, and it is not yours.** `python tools/govkit/upgrade_steps.py list` exits on the registry entry `govkit`: the ask DEPL-dShippedRelease-166, which DEPL-dShippedRelease-25 takes. Do not repair it. Where `check_shim_paths` or another caller of yours reaches it, show your part over a fixture registry and say so in the return.
12. **No tag leaves this machine.** Every case pushes to a bare repository of its own under a short path in %TEMP%. Never run `cut`, `cut --tick`, `kits_cut.py` or a cadence tick against this repository's own remote, and never register an OS task or wire the new hook into this checkout's settings: a tag is public and is never moved. Show the wired fragment on a scratch target alone.
13. **Two readers of the kit's session.** The hook of S7 starts beside every session of every adopter. Show that it returns at once with the tick stubbed to sleep, that its detached child writes to its log alone and holds no handle of the session, and that it exits 0 with no python, no payload, and a payload that is no JSON.
14. **The hook packs have a rendered copy.** A new fragment, a new host row and a new kind row each reach files other commands render: run the writers those files name (`.claude/hook-packs.json` and the settings through `settings-merge.py`, `record_kinds.py --write`, `leg_factory.py --write`, the policy reference), and commit what moves. `tools/runtime/kit.toml` and the govkit descriptor must claim each new file, and a new shipped file needs its purpose row.
15. **Give each case its own world and price it.** The arms of `kit_release.py --fixture` run on the leg `govkit selftest`: plant landing refs as setup rather than walking a landing, read the pure functions in the case's own process, run one case at a time, and say what each took. Move no ceiling and run no suite.
16. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A new exit of a shipped shell script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
17. **One file is held.** DEPL-dShippedRelease-30 is building beside you and holds `tools/govkit/usage.toml`, `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`, `tools/unattended/unattended.sh`, `tools/integrations/release.py` and `help/deploy.md`. Write none of them. The `[[usage]]` row of `cut` goes to DEPL-dShippedRelease-25, which follows you: write the anchor on `help/releases.md` as S12 says, name the row word for word under `owed` in your return, and expect the docs check to name it missing until then.
18. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
