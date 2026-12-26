# Build brief: unit 31 of dIndexedDesign

**Serves:** research TOOL-dIndexedDesign-31
**Caused-by:** TOOL-dIndexedDesign-31

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The mandate is the build README at BASE `bafb40d4`: this is the build run, and this session holds dIndexedDesign alone.

## The brief

### Goal

Build the one unit your task names, from its spec, on this branch, and commit it.

### Items

1. The spec is the design. It was re-grounded at `04fefcde`, so check each path and symbol it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline bafb40d4..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. `TOOL-dIndexedDesign-8` and the units that consume from it are held for the owner. Build nothing that only they would use, and keep every stand-in or blank key your spec leaves for them.

6. A page under `help/` that spells a command needs that command's `[[usage]]` row in `tools/govkit/usage.toml` and its usage anchor on the page: `python tools/govkit/docs_leg.py --fingerprints` prints the anchor's hash.
7. Do not write the build's `BACKLOG.md`: return each ask the spec has you file as its text in your summary, and the main loop files it.
8. An assertion of a `fail` branch spells its whole signature, as `python tools/memory-tree/check-arms.py --report` prints it, and no loop in a shell file is fed by a here-string or heredoc over a command substitution.
9. First repair two fast legs unit 5 left red, and carry the repair in your pass commit with one deviation record naming it:
   - `testsuite counts`: `tools/workflows/unattended-build.test.sh` puts a comment on its `FLOOR_ASSERTIONS=` line, and the leg reads a bare `FLOOR_ASSERTIONS=<n>` line alone. Move the comment to the line above and leave the number.
   - `govkit selfcheck`: `tools/workflows/replay_scorer.py` names an adopter by its product name in two places, and a shipped file may not. Say what the code needs with a record id or `adopter ic`; where the name is data the code matches on, derive it from the cases or the manifest instead of spelling it.

### Acceptance

Each criterion in the spec's section 6, observed by a probe of your own code. Record the observations in the unit's acceptance ledger. A criterion only a gate or a suite could observe is written there as owed to the close.

### Gates

The spec's section 7 is the close's list, not yours. Run no bar, no gate leg and no `*.test.sh` suite; no slow suite has the owner's opt-in. A new arm is written, and its RED-first reading is the main loop's.

### Non-goals

The spec's section 3. No spec edit but the status flip in your own commit, no push, no merge.

### Limitations

- Write only under the declared write set. A path you need beyond it is named in your return's summary.
- A kit version line is the lander's to mint: do not bump one, even where the spec's Files touched names it.
- The commit message ends, in this order and with nothing after it: `Pass: <unit-id>`, the `Gov-Session:` line your hook writes if any, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. If the hook appends `Gov-Session:` last and check 49 refuses, write that line yourself above the co-author line.
- Never `git stash`. Never kill a process you did not start.
- A tracked file under `tools/` never spells another kit's path, `tools / "<kit>" / "<file>"` included: glob for the file, or use `resolve_kit_dir`.
- A record states no bare figure such as a count or a size: leave it out, or pin it on its line with a `path#symbol` or a unit id.
- A record or a shipped text cites a method section by its tag, `doc.build-method#<anchor>`, and code as `path#symbol`, never `path:line` or a section number.
- Run `python tools/roles/check_roles.py` only at the main loop: the hook refuses it to you. Say in your return that it is owed, and do not work around it.
- The fast legs run over your commit, so clear these first. After the last code edit, run `python tools/playbook/code_enrich.py --write` and commit what it moved. In a shell file read a file with `$(<"file")`, never `$(cat file)`, and pipe no variable through `printf` or `echo` where a here-string or a parameter expansion does.
- A ledger row under `memory/project/` that your change grows goes through `python tools/memory-tree/ratchet.py widen`, with its record in the same commit.
- Edit no comment block over its line cap where the change can stand without it, and add none.
