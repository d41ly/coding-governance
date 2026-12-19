# TOOL-dEarlyRed-1 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-1
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-1

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's
pass-time probe on 2026-12-14 in a scratch clone under `%TEMP%/er1`, cut from base `79417e920`, its
`origin` removed, with this pass's `pass_shell.py`, `pass-legs.sh` and suite committed on top; `P` is
`python tools/run-gates/pass_shell.py --base HEAD~1` from the clone's root. AC7 and AC8 were read in
the pass's own tree. AC2 runs the pass-leg runner, which scratch-guard's row G2 refuses to a role
agent, so the main loop observed it and wrote its line. The `New arm:` of §7, arm 14h2 of
`run-gates.test.sh`, is owed its RED-first observation at the close.

**Evidences:** TOOL-dEarlyRed-1
- AC1 — `pass-legs: remedy:` — after the growth plant `P` printed one `pass-legs: FINDING shell: portability (shell lines only shrink): tools/run-gates/lib-attribute.sh: 31 code line(s), above its row's 28` line, then its `pass-legs: remedy:` line naming `ratchet.py widen shell-role`, no finding on any other file, and exited 1.
- AC2 — `pass-legs: 0 legs declared, nothing ran` — the main loop ran `GATE_LEGS=<N> bash tools/run-gates/pass-legs.sh --base HEAD~1` in a scratch clone under `%TEMP%/er1m`. At base `79417e920` after the growth plant it printed `pass-legs: 0 legs declared, nothing ran` and no finding, wrote no `shell` line, and exited 0, the behaviour replaced. With this pass's patch committed and the same plant on top, it printed the AC1 finding line, its `pass-legs: remedy:` line and `pass-legs: 0 legs declared, nothing ran`, exited 1, and the clone's `gate-pass-legs.txt` held `shell` TAB `red`.
- AC3 — `pass-legs: NOTE shell scan — no shell file touched` — after a commit changing only `help/pass-legs.md`, `P` printed that NOTE with the base's eight characters and exited 0; after a commit rewriting comment line 2 of `tools/run-gates/lib-attribute.sh` it printed nothing and exited 0.
- AC4 — `printf-subst` — after a commit appending `x=$(printf '%s' y)` to `tools/run-gates/lib-attribute.sh`, `P` printed `pass-legs: FINDING shell: shell hygiene (a fork spent on builtin work): tools/run-gates/lib-attribute.sh: 1 printf-subst site(s) and no registry row declares them`, beside that commit's shell-role finding, and exited 1.
- AC5 — `python tools/memory-tree/build_records.py read` — after the growth plant, `ratchet.py widen shell-role --key tools/run-gates/lib-attribute.sh --reason r --unit TOOL-dEarlyRed-1` under `GOV_DEFAULT_BRANCH` set to the clone's branch wrote its widen record and the row at 29, set by hand to 31, with a deviation record in §4's fields beside it, both committed; `P` exited 0 over that commit and over the growth and the raise together (`--base HEAD~2`), and the reader printed every field and exited 0.
- AC6 — `pass-legs: NOTE shell scan unarmed — the manifest holds no --shell-role row` — with that row deleted from the clone's `tools/gate-legs.json`, `P` after the growth plant printed that NOTE and no shell-role finding, and exited 0 (3 under `--verdict-exit`).
- AC7 — `widened:` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure . tools/run-gates/pass-legs.sh` printed 323, the row's second field is 323, and its last field opens `widened:`.
- AC8 — `remedy` — `git grep -n 'pass_shell'` printed 3 lines in the run-gates README, 2 in `help/pass-legs.md`, 4 in `pass-legs.sh`, 1 in the dossier and 4 in `symbols.json`; `git grep -n 'remedy' -- help/pass-legs.md` printed 2, each count DERIVED from the run.
