# Build brief: unit 98, One table of remote shapes drives the predicate, the strip and the block, and fails on a disagreement

**Serves:** research DEPL-dShippedRelease-98
**Caused-by:** DEPL-dShippedRelease-98

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

> dWellOiledMachine is long closed, what do you mean it's 'unavailable'? Just close whatever bookkeeping may be open here and start the build.

The owner's words, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build `DEPL-dShippedRelease-98` from its spec, on this branch, and commit it, reading items 8 on before you start.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check every path, symbol and figure it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `DEPL-dShippedRelease-17` S6: a blank `BACKLOG_MODE` reads as `shards`, so a fresh adopter stops at its first update. That is the owner's decision and it is open. Build S6 as the spec states it, decide nothing further, and name it in your return.
6. `DEPL-dShippedRelease-19` and `DEPL-dShippedRelease-28` hold their gate-leg rows until `TOOL-dWitnessedBar-28` lands the schema of `kind.gate-leg`: build the held answer their specs state, exit 2 and nothing written.
7. `DEPL-dShippedRelease-125` S26 has nothing left to build once `DEPL-dShippedRelease-95` S2 refuses a malformed epoch: keep its AC16 as a second observation.
8. **What moved since the spec was written.** It reads HEAD `04fefcde5c`, and DEPL-dShippedRelease-25, -61, -62, -63, -64, -96, -97, -99, -101, -102 and -104 are built since. Compare each sentence of section 2 with HEAD first, and give in your return each one you found answered or no longer true.
9. **One table, and it exists.** Its S1 names a table `REMOTE_SHAPES`. The landed one is `PUBLIC_REMOTE_PLANTS` in `tools/govkit/selftest.py`, which `check_public_remote` reads: extend that one, drive the predicate, the strip and the block of `tools/lib/remote_userinfo.py` from it, and leave no second list of shapes behind, the ones `check_source_arms` of `tools/run-gates/check-receipt.py` types included where a shipped file can read them. Of the shapes S1 lists, the table lacks only `ssh+git://git@example.invalid/g`; check that against HEAD. Its sections 1 and 4 quote a sentence of DEPL-dShippedRelease-64 that its spec no longer holds, so read whether S3 has anything left; where it has, name the words in your return, since a builder edits no spec but its own unit's status.
10. **The ask DEPL-dShippedRelease-172 is yours, at both ends.** An `https` userinfo that opens with `@`, one with a raw slash in the password, and an scp form `user:<secret>@host:path` each keep their secret in a receipt and pass the receipt check today. A fourth, `ssh://u@corp:<secret>@host/g`, a second `@` ahead of the host, is recorded with its secret and fails the check alone, by the old password test DEPL-dShippedRelease-97 kept behind the block. Repair the predicate in `tools/govkit/upgrade_steps.py` and the block together, so each shape loses its secret or reads null at the write and reds at the read, and add each to the table. Once the block sees them all, that second test goes, and the block is the whole answer. The predicate has other readers, the config guard of an upgrade step and the redaction of what is printed: read them all, and show that no address that is refused or redacted today stops being so, and that no correct address starts to be.
11. **A disagreement must be seen.** Show the arm red with one rule changed at one end alone, for each of the three readers.
12. **Price your cases.** The arms ride `govkit selftest`, whose budget every bar pays. Plant what is only setup, read a pure function in the case's own process, run one case at a time, say what each took, move no ceiling and run no suite.
13. **Four classes this build has paid a fix pass for.** A shipped file spells no kit folder beside a path join, neither in one string nor as a path part, and a fixture is a shipped file too: take the name from the folder `resolve_kit_dir` answered. A command a help page tells a person to run has a `[[usage]]` row. A new exit of a shipped script has a suite row that asserts its whole message. Where one behaviour lives on two paths, a repair to one is a repair to both.
14. **Your commit carries the acceptance ledger.** The unit cannot be closed without `<date>-build-<unit>-1-acceptance-ledger.md` in the build's `build/` folder, one answer per criterion, each sharing a backticked token with the criterion it answers. The ledger of DEPL-dShippedRelease-69 is the form.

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
