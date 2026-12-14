# TOOL-dEarlyRed-7 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-7
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-7

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's
pass-time probe on 2026-12-14. The clone probes ran in `git clone --shared --no-checkout` of this
repository under `%TEMP%/er7`, on a branch `p` checked out at `origin/backup/dFreeFlow-pre-replay`,
with the pass's `replay.py` and `commit_trailers.py` copied to a scratch directory outside the clone.
In that clone, dFreeFlow's saved program ran `write 5f049fea` first, which writes objects and moves no
ref, and then `Y` ran. The clone was removed afterwards. The `New arm:` line of §7, the unattended
suite's `replay.py --fixture` arm, is owed its RED-first observation at the close.

**Evidences:** TOOL-dEarlyRed-7
- AC1 — `b0719580f38cb45207d4ba7aee68f9c350cf4d58` — `Y` exited 0 and printed `replay: OLD 846e8f1f8b41d07f775e0316288337c37f21beda NEW b0719580f38cb45207d4ba7aee68f9c350cf4d58 · backup refs/heads/backup/p-pre-replay`. `git rev-parse p` printed `b0719580f38cb45207d4ba7aee68f9c350cf4d58` and `git rev-parse backup/p-pre-replay` printed `846e8f1f8b41d07f775e0316288337c37f21beda`. `cmp` found the map file byte-identical to the one dFreeFlow's program `write` wrote in the same clone. Its 33 rewrite lines matched that program's, line endings aside. `--plan` had predicted the same NEW and written nothing.
- AC2 — `remapped` — the 10 paths `Y` printed as `remapped` equal `git diff --name-only b0719580 cb7b7019c` with the build README, the saved program and the spec removed. 9 hash to their blob at `cb7b7019c` under `git hash-object`. `2026-12-14-build-TOOL-dFreeFlow-4-red-fix-2.md` differs only in line 1, its title, and line 5, its `Leg` field. All 28 `frozen` paths sit under `spec/` or `prompts/`, or are acceptance ledgers.
- AC3 — `replay: REFUSED` — with `README.md` edited in the clone before `Y`, it exited 2 printing `replay: REFUSED — the tracked tree is dirty: ' M README.md'; commit or restore it first`. `git rev-parse p` and `git for-each-ref refs/heads/backup/` printed what they had printed before, and no map file was written.
- AC4 — `ok` — `F`, `python tools/unattended/replay.py --fixture`, exited 0 and printed one `ok` line for each of its seven cases: the dirty tree, a detached HEAD, a target outside the range, a missing trailer line, a signed commit, an existing backup ref, and one rewrite whose new head's tree equals the old. Copies of the module with the dirty-tree, signature or trailer-line refusal removed each printed that case's `FAIL` line and exited 1.
- AC5 — `git grep -n 'write_rewrite' -- memory/map/generated/symbols.json` — run over the staged pass, `git grep` printed lines for `replay.py` in `tools/unattended/README.md` and in `help/README.md`. It printed `write_rewrite` in `symbols.json`, which `gen_map.py --write` re-rendered; that render changed no other generated file.
