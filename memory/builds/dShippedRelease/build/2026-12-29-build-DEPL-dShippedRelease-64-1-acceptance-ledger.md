# DEPL-dShippedRelease-64 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-64
**Caused-by:** DEPL-dShippedRelease-64

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. A role agent may
not launch the receipt check, so a probe called its `main` over a scratch tree with its built-in arms left out, and called
`check_source_arms` alone.

**Evidences:** DEPL-dShippedRelease-64
- AC1 — `source_remote` — over a schema-5 receipt with one matching engine row and a bare token in its `https` address, `main` prints
  `FAIL  source_remote holds a user name or a token ahead of a host` and returns 1. The address is in no line it prints.
- AC2 — `ssh://git@example.invalid/g`, `git@example.invalid:g` and `https://example.invalid/g` — over the same receipt `main` returns 0
  for each.
- AC3 — `python inline_blocks.py --rows` from `tools/lib` — prints `remote_userinfo_py`. The copy was written by `--write`. With one
  letter of the copy changed, `--check` exits 1 and names `tools/run-gates/receipt_fields.py`, and with it put back it exits 0.

**Graded over the writer's table.** Each row of `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS` was put in a receipt as it is planted. The
check fails every row the writer strips or nulls and passes every row it keeps.

**Where the two predicates disagree.** On one row of that table, the `ssh` address with a password: `test_credential_bearing` answers yes
and `test_remote_userinfo` no, by the non-ssh clause of S1. `check_release_field` still fails it, by the password test of
DEPL-dShippedRelease-25, which stays. DEPL-dShippedRelease-97 owns the clause.

**Tried red by the builder.** With the block's answer taken away in the probe's process, which leaves the password test alone, the arms
for a bare token, a scheme in capitals and a second address fail, and no other does.

**What is still open.** An address that holds a second one, `ssh` with a password, inside its query passes the check, since the password
test reads the first address alone. The writer nulls it. DEPL-dShippedRelease-97 closes it. The scp and malformed shapes are
DEPL-dShippedRelease-172.
