# DEPL-dShippedRelease-27 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-27
**Caused-by:** DEPL-dShippedRelease-27

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by two new cases of the deploy fixture, each run alone over a bare remote and its clones, `RUN_CLAIMS` on, and by the
five cases of `codex_targets.py --fixture`, each over a scratch gov and target. The names the spec gives each case are other names of
`landing-carries` and `landing-squash`.

**Evidences:** DEPL-dShippedRelease-27
- AC1 — `python deploy_fixture.py --case carries-merges` — three commits and a merge landed: `--deploy carries` sets
  `<prior>..<sha> · 3 commit(s)`, `read_landing_carries` answers those three, and `<current default>..HEAD` holds none.
- AC2 — `--case carries-carry-set` — with no line in the carry set the value still names its commits. Under
  `--case carries-second-node`, with no outcome record, it ends on `prior-derived`, and it leaves a recorded range as it is.
- AC3 — `python record_causes.py --print-landing-ids` — prints `landing-<12 hex>` in the clone that read the landing and exits 3 printing
  nothing in one that read none. The registry's row takes that id, resolves it there, and takes `landing-zz` as none of its own.
- AC4 — `python deploy_items.py publish <sha> https://example.invalid/atlas` — run twice, leaves one `release` record, the second
  printing `already recorded`. A plain `http://` address, one holding `u:p@`, one with a `token` or `sig` parameter, a commit that did not
  land and a missing integrations kit each exit 2.
- AC5 — `--case squash-reemit` — `git commit --no-edit` after `git merge --squash` leaves both `Pass:` values and `Gov-Squash: union` and
  no `Gov-Session:` line. The landing passes and `carries` holds no loss. Under `refuse` the hook leaves git's message as it is.
- AC6 — `--case squash-refuse` — `--land` exits 1 on `REFUSING — commits.squash is refuse` before the push and the remote's tip stays, and
  the attended landing does the same.
- AC7 — `--case squash-accept` — `check-squash` exits 0 on `lossy · 1 commit(s)`, and `carries` holds `squash: lossy · 1 commit(s)`. The
  same squash, committed with the hook skipped, reads so under `re-emit-union`, which is `--case squash-unmarked`.
- AC8 — `--case squash-hosted` — one single-parent commit pushed between two landings reads `outside: 1 commit(s)` in the second one's
  `carries` under each value of the key.
- AC9 — `python policy.py get commits.squash` — prints `re-emit-union`, `grep -c` over `tools/policy/unsummarised-keys.txt` prints 0, and
  `tools/push-main.sh` holds the literal call. The reader-coverage arm that counts it is owed at the close.
- AC10 — `python codex_targets.py --fixture --case install` — under `["codex"]` the hook is wired in `.codex/hooks.json` with no
  `.claude/settings.json`, and `.claude/hook-packs.json` names it. Under `["claude-code", "codex"]` both files are written, entries an
  owner wrote in either stand, and a rollback leaves the hook named in none.
- AC11 — `--case trust-install` — `apply` prints one `codex — trust step` line per wired hook. `--case trust-unchanged` prints none and
  adds no `orders` row.
- AC12 — `--case trust-changed` — the line names the hook that moved, and the receipt gains one `codex-retrust` row whose order file
  `check` finds. `--case trust-offer` does the same under `GOVKIT_RERENDER=0` with the target's own merge planted to leave a file, which it
  did not, and the check itself starts no process. The offer verb is not built yet, so that switch stands in for its mode.
- AC13 — `--case squash-filler` — in a session whose binding reads `owner: yes` the squash carries `Gov-Squash: union` and no
  `Gov-Session:` line, a plain `git commit -m x` still carries `Gov-Session: <sid>`, and the hook's head comment names both arms on one line.

**The hook beside the one it replaces.** In a scratch repository the hook of the base commit and this one made the same history, byte for
byte: a plain commit, an amend, one from a file, one from an editor, a merge, and a squash typed over with `-m`. A squash inside
`git rebase -i` holds no line of git's own squash message and is left alone. With no loop kit the hook prints one line and exits 0. In a
linked worktree it writes the union.

**An install that names claude-code alone.** `apply` by this deployer and by the base one, over one scratch target with no policy and one
that names `claude-code`, printed the same lines and left the same bytes.

**The lander's exits.** The arm of `tools/push-main.test.sh` for `check_squash_landing` was cut out of the suite and run by itself over the
lander's own function: each exit, its whole message, and that both landings ask.

**Owed.** The legs of section 7, the legs `deploy items`, `docs`, `help page commands` and `file purposes`, `check_roles.py`, the suites'
new rows for `--deploy carries` in `tools/unattended/unattended.test.sh`, and the RED and the green of the three `New arm:` lines, all at
the close. No walk runs `--deploy carries` yet: DEPL-dShippedRelease-78 adds that call.
