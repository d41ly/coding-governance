# Build brief: unit 76, the offer spells two environments: the grant for clone and push, and none for `update`

**Serves:** research DEPL-dShippedRelease-76
**Caused-by:** DEPL-dShippedRelease-76

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-76` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and DEPL-dShippedRelease-16 came just before you: read its acceptance ledger and its deviation records first. Compare each sentence of section 2 with HEAD, and give in your return each one you found answered or no longer true. Prove what already stands by section 6's case before you write anything, and build only what is left.
9. **Its parent repaired itself.** DEPL-dShippedRelease-16 built two environments, `derive_offer_git_env` and `derive_update_env` in `tools/govkit/offer.py`, with a table arm over them. Prove AC1 and AC2 over what stands, keep the landed names, and write the deviation record. S1 admits the clone and the push alone to the grant's environment, and the landed code runs the proof of the grant's scope there too, which needs the grant: record that, and show that no other call has it. What is left is the `canary-fill` plant of S3 and any child the landed table does not see.
10. **A certificate no case reaches.** `build_step_env` sets `GIT_CONFIG_NOSYSTEM`, and on Windows git may read its certificate bundle from the system file it then skips, so an `https` remote could refuse every clone. Settle it by reading what git answers for `http.sslCAInfo` and `http.sslBackend` under both environments on this node, with one read of a public `https` remote through `git ls-remote` and no credential; where it fails, carry the one setting across and nothing else of that file, and say in your return what you saw. **The canary must be able to see.** `git credential fill` returning nothing proves little on its own: show the same call returning the planted password under the clone's environment, and none under the update's, with the node's own helpers configured both times. Read every child `update --offer` starts, those that drop `GIT_*` and fall back to the node's own settings among them, and show that none of them finds the grant.
11. **The grant is a secret.** It reaches `git` through the helper alone, and never an argument, a remote's address, a file that outlives the run, a log, a record or an error's text, a failed clone's included.
12. **No remote but one of your own, and no real adopter.** Every case offers to a bare repository under a short path in %TEMP%. Never read or offer to a row of the real `tools/govkit/adopters.toml`, write no ref of this repository, raise no owner item here, and put no adopter's name into a file that ships, a fixture, a record or your return.
13. **Price your cases.** `govkit selftest` and the new leg are paid by every bar. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
14. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder and no tool root beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered or the fixture's own constant. Every function name leads with a verb the lexicon holds, methods of a fixture among them: run `lexicon.py --offenders` over your files. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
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
