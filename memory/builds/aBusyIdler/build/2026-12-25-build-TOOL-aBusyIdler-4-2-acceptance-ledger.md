**Serves:** log TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

# Acceptance ledger — TOOL-aBusyIdler-4, the fix pass after round 1 of the closing review

Node `a`, 2026-12-25, git 2.56.1. Observed by the builder over `f21855a5a1` and this pass's changes, before its commit.
AC2 is not read again: this pass changes no walk. The first ledger holds its reading.

**Evidences:** TOOL-aBusyIdler-4

- AC1 — `cmp` — each library, the one of `f21855a5a1` and the built one, was sourced whole in its own process, because the
  pin sits in the wrapper that the program of section 4 would share between both readers. Each tracked
  `RUN.md` and archive was read in both of its modes. `cmp` printed nothing, and the run printed `same date: 157 records,
  314 reads, 60 distinct dates, 0 empty` (PINNED 2026-12-25).
- AC3 — `read_first_commit_date` — in a scratch repository the built reader gave the answer of the walk from HEAD on all
  four paths, `2026-01-01`, `2026-01-01`, `2026-04-01` and nothing, and exited 0 each time under `set -u`.
- AC4 — `grep -n "every commit that adds the path" tools/unattended/lib-unattended.sh` — it finds line 2530, in the comment
  above the function. The comment names both histories, and then the general condition with three shapes in place of the
  one difference the criterion asks for. Deviation 11 holds that change. No caller and no file of `tools/drift-audit/` is edited.

## The acceptance of the fix brief

The block of new arms was cut from `tools/unattended/check-unattended.test.sh` and run alone over a copy of the library. The
suite was not run. Each mutation changed one line of the library, and the block then failed on these assertions only:

| Library | Copy of an older file | Entered in a merge | Signed add |
|---|---|---|---|
| built | green | green | green |
| without the pin, and the library of `f21855a5a1` | green | green | RED, nothing in place of `2026-05-01` |
| with `tail -1` after the list of adds | RED, `2026-02-01` in place of `2026-01-01` | green | green |
| walked from the oldest touch | RED, `2026-02-01` in place of `2026-01-01` | RED, nothing in place of `2026-04-01` | green |

- The signature is real. The arm makes an ssh key without a passphrase in its fixture's `.git`, and one configuration file there,
  named by `GIT_CONFIG_GLOBAL`, turns signing and `log.showSignature` on. No key or setting of the user's is read or changed.
  One assertion holds that git does print the signature there, so the arm cannot pass on an unsigned commit.
- No reader of the kit wants the signature text: at `f21855a5a1` a search of `tools/unattended/` for `showSignature`, `--show-signature` and the
  `%G` formats finds only `tools/unattended/commit_trailers.py`, which pins the setting off as well.
- The pin is spelled on the `GIT` line and has no named constant. The two named pins are shared with the bounded remote helper,
  which reads no log.
- The arm of `tools/unattended/unattended.test.sh` that matches the whole `GIT` line moved with it. Run alone, it is green over the
  built library and red over the one of `f21855a5a1`.
- The new arms add 22 code lines to `tools/unattended/check-unattended.test.sh` (PINNED 2026-12-25), so its row of the shell-line
  ledger is widened by widen record 4. The library's count is unchanged.

OWED until the owner types `slow suites:`: `tools/unattended/check-unattended.test.sh`, whose region 1 holds the new arms and whose
two raised floors no run has read, and `tools/unattended/unattended.test.sh`, for the moved arm.
Not observed here, because a builder runs no gate: `spec tokens (a spec's own names resolve)`,
`shell hygiene (a loop fed by a command substitution)`, `portability (shell lines only shrink)` and `unattended kit gate`.
