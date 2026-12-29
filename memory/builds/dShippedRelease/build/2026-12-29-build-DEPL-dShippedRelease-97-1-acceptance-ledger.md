# DEPL-dShippedRelease-97 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-97
**Caused-by:** DEPL-dShippedRelease-97

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg. A role agent may not launch the receipt
check, so a probe called its `main` over a scratch tree with its built-in arms left out, and called `check_source_arms` alone.

**Evidences:** DEPL-dShippedRelease-97
- AC1 — `source_remote` — over a schema-5 receipt with one matching engine row, `main` prints
  `FAIL  source_remote holds a user name, a token or a password ahead of a host` and returns 1 for `ssh://u:tok@example.invalid/g` and for
  `SSH://tok:x@example.invalid/g`. The address is in no line it prints.
- AC2 — `git+ssh://git@example.invalid/g` — over the same receipt `main` returns 0. At the dispatch commit it returned 1, since the address
  grammar took no such scheme; the second deviation record of this unit says what changed. `ssh://git@example.invalid/g` and
  `git@example.invalid:g` still return 0.

**One rule at two ends.** `test_remote_userinfo` and `test_credential_bearing` were read side by side over every row of
`tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`, over the shapes of the criteria and over `https://h/g?x=ssh://u:p@h/g`. They answer alike on
each, and that last address, which the check passed before, now fails. They also answer alike over every short userinfo a scratch probe
could spell from a letter, `@`, `:`, `/` and `?`, and no `https` or `ssh` address of that set which the check failed before passes now.

**Tried red by the builder.** In the probe's process, with the `:` clause cut, the arms for an ssh password, in capitals, in a second
address and under `git+ssh`, fail. With the kept password test cut, the two arms for a password behind a second `@` fail. With the address
grammar as it was, the three `git+ssh` and `ssh+git` arms fail. With one byte of the inline copy changed, `inline_blocks.py --check` exits 1
and names `tools/run-gates/receipt_fields.py`, and with it put back it exits 0.

**What is still open.** `derive_public_remote` records `ssh://u@corp:<secret>@host/g` as it stands, as it does the `https` userinfo that
opens with `@`, since `test_credential_bearing` answers no for both. The receipt check fails both, by the password test this unit keeps.
DEPL-dShippedRelease-172 names the second shape and not the first. DEPL-dShippedRelease-98 takes both ends.
