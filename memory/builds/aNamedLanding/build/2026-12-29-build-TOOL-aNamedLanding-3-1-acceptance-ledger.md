# TOOL-aNamedLanding-3 — acceptance ledger

**Serves:** journal TOOL-aNamedLanding-3
**Caused-by:** TOOL-aNamedLanding-3

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. The new arm of the push suite was
cut out of it and run alone, in a scratch repository. The red is over the hook of `374a6d4f55`, the commit this pass starts
from and not the spec's `47e25dabd9`, or over a staged break where one is named. The green is over this change.

**Evidences:** TOOL-aNamedLanding-3
- AC1 — `decision=refuse-landing-declaration` — the END line of the first push; the add, the change, the removal and the deletion are each refused with the token `landing-declaration`, `main` unmoved. Over the base the first three land, exit 0, with `decision=skip-nondefault`, and the deletion reaches the remote with no token.
- AC2 — `git remote set-head origin main` — its effect set by `git symbolic-ref`: the change and the removal are refused with the same token. Over the base both land.
- AC3 — `ls-remote` — none for the push that leaves the file alone, one for the build branch that gains it, and both branches move. Red with the test for equal ids cut: the first push is refused after one question.
- AC4 — `git update-ref --no-deref HEAD <sha>` — refused, `origin did not say which branch is its default`, and with the failing shim `git ls-remote exited 128`. Over the base both land.
- AC5 — `refs/remotes/origin/main` — holding the file, and then absent with the file in the pushed commit: both refused, `may change` and `Fetch first`. Over the base both land.
- AC6 — `pre-push --decide <tip> <remote-sha> origin` — exit 0, one line, no `ls-remote` for `HEAD`. Red with the guard run in that mode: exit 1 and one question.
- AC7 — `PM_STATE` — `present`, `absent` and `unreadable`, with `PM_RED` and `PM_WHY` byte-equal to those of the hook of `47e25dabd9`, over the three remotes, an empty URL and a host with no working `timeout`. Its second half, `bash tools/check-remote-literals.sh`, the main loop ran at `4af8cafad6`: clean, exit 0. Read by hand: the hook holds one such line outside the ladder block, and the row counts one.
- AC8 — `grep -n 'landing-declaration' help/landing.md` — one line, the entry, with the file, the person and `--no-verify`. Over the base it prints nothing.
- AC9 — `git push --force origin HEAD:refs/heads/main` — exit 0 and `main` moves, with the tracking ref and without it; the output is byte-equal to that of the hook of `47e25dabd9`, its own path aside, and the shim logs no `ls-remote`. Red with the tracking-ref test cut: both are refused after one question.
- seen-red — `pre-push self-test` — red `374a6d4f55` — green `4af8cafad6` — the hook with no guard, and three staged breaks for the lines that hook cannot fail, by the builder's direct run of the arm
- seen-red — `pre-push run-log line` — red `374a6d4f55` — green `4af8cafad6` — the table without the `landing-declaration` row, by the builder's direct run of the arm

The row of `.githooks/pre-push.runlog.test.sh` was read through that suite's own table check. With the row the new exit is known;
with it cut, the check names `write_refusal landing-declaration` as unknown. That check is red before and after this change for three
other exits (PINNED, 2026-12-29): `work-unrecorded`, `routed-commits`, and the `default-branch` exit that TOOL-aNamedLanding-1 added
inside a `case`.

Probed beside the arm: a push of two branches at once, each with its own verdict; a push to a URL that names no remote, refused as
`the push URL`; and a local ref typed as `HEAD^{/a b}`, whose space shifts the fields of the hook's ref loop and not the guard's.

Owed to the main loop: `.githooks/pre-push.test.sh`, `.githooks/pre-push.runlog.test.sh`, `bash tools/check-remote-literals.sh`,
`bash tools/check-install-prefix.sh` and the other legs of spec section 7.
