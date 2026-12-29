# DEPL-dShippedRelease-96 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-96
**Caused-by:** DEPL-dShippedRelease-96

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg. Each
criterion was seen by a probe that called `derive_public_remote`, before any edit and at the dispatch commit, and by
`check_public_remote` of the deployer suite, called alone as a function, after the rows were written.

**Evidences:** DEPL-dShippedRelease-96
- AC1 — `ssh://u:tok@example.invalid/g` and `SSH://tok:x@example.invalid/g` — over a scratch repository whose `origin` is each in turn, the
  value is `ssh://example.invalid/g` and `SSH://example.invalid/g`. `tok` is in neither, nor in anything printed.
- AC2 — `git+ssh://git@example.invalid/g` — the value comes back unchanged. So do `ssh://git@example.invalid/g`,
  `ssh+git://git@example.invalid/g` and `git@example.invalid:g`.

**What was already built.** DEPL-dShippedRelease-25 landed the strip under `test_credential_bearing`, DEPL-dShippedRelease-63 bound it to the
start of the value on every scheme, and DEPL-dShippedRelease-97 widened the address grammar to `git+ssh` and `ssh+git`. The product
function is unchanged by this unit. What it adds is the rows of `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS` that the table lacked.

**Tried red by the builder.** Each fault was planted in the probe's own process, over the whole table.
- With the strip scoped to non-ssh schemes, each row of an ssh password fails on a null value, and no other row does.
- With every ssh userinfo exempt from the predicate, the same rows fail with the secret in the value.
- With the strip stopped at the first `@`, the ssh row with a raw `@` in its password fails with the secret in the value, and the `https`
  row of that shape fails on a null.
- With the strip blind to capitals, the row in capitals fails and no other.
- With a bare ssh user graded a credential, the two bare-user rows under a scheme fail.

**What is still open.** The malformed shapes of DEPL-dShippedRelease-172 keep their secret, as the spec's non-goals leave the predicate alone.
DEPL-dShippedRelease-98 takes them at both ends.
