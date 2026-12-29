# Build brief: unit 7, the adopter register read and the currency watch: `kits.currency` in each adopter, `kits.adopters` in gov

**Serves:** research DEPL-dShippedRelease-7
**Caused-by:** DEPL-dShippedRelease-7

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-7` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **It is large: build it in this order and commit once.** S1, the probe block and its inline copies; S2, S3 and S6, the measure and its record; S4, S5 and S11, the action, the leg and the keys; S7 and S8, gov's reading of the register and its route; S9, S10 and S12, the cadence rows, the items and the page. Where a session of yours would end before the last, stop at a whole one, commit it, and return what is left by scope item. A read that failed and is reported as level is the one outcome to avoid at every step.
9. **What moved since the spec was written.** It reads HEAD `04fefcde5c`. Since then: `derive_pending_steps` returns a pair and takes the claims of a running update, `test_step_owed` answers which steps a receipt owes, and an entry marked `installable = false` claims no step (DEPL-dShippedRelease-10 and -25), so S7's `steps-pending` is the first of the pair over the row's own receipt; `read_release_tags` and `TAG_RE` stand in `tools/govkit/kit_release.py`; `read_receipt_release` stands in `tools/run-gates/receipt_fields.py` (DEPL-dShippedRelease-25, -63, -64); the cadence tick fills a row's tokens, refuses an event it does not know, and two rows ship; `item.kits.cut` and `item.kits.notes-review` stand beside `item.kits.version`. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered or no longer true.
10. **`kits.offer` is not built.** DEPL-dShippedRelease-16 follows you by one order. S8's `push-branches` route calls it: resolve it, and where it is absent say `not installed` in the reading and record the row, never an offer that did not happen. Name in your return the exact call unit 16 must answer.
11. **No remote but one of your own.** Every case reads a bare repository under a short path in %TEMP%. Never run `measure`, `adopters` or a cadence tick against this repository's remote or a row of the real `tools/govkit/adopters.toml`, write no ref of this repository, raise no owner item here, and register no OS task. The names in that register are other projects: no name of an adopter goes into a file that ships, a fixture, a record or your return.
12. **An address in a register row or a receipt may hold a credential.** Whatever you print, record or raise about a remote goes through the reader the kit already has for it, and a planted token appears in no output of any case.
13. **Another process may hold what you read.** The record is written atomically under the common directory of several worktrees: show two measures at one HEAD, and one killed in the middle, leaving either a whole record or none.
14. **The reader-coverage arm of the policy kit counts literal reads.** Pass each key as the literal or a module constant holding it, as S4 says, and show the arm naming none of your five. The keys leave `tools/policy/unsummarised-keys.txt` by its writer, and the policy page re-renders.
15. **A new leg has more than one home.** `tools/gate-legs.json` is rendered: declare the leg in the kit's descriptor through the factory, render it, and give it its tests, its ceiling evidence and its budget where the declaration's own checks ask. The new shipped files need their purpose rows, and `tools/run-gates/kit.toml` and the govkit descriptor must claim them.
16. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
17. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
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
