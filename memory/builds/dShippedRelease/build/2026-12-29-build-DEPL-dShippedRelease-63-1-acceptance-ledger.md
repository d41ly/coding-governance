# DEPL-dShippedRelease-63 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-63
**Caused-by:** DEPL-dShippedRelease-63

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. Each
criterion was seen by a probe that called `derive_public_remote`, and by `check_public_remote` of the deployer suite, called
alone as a function.

**Evidences:** DEPL-dShippedRelease-63
- AC1 — `derive_public_remote` — over a scratch repository whose `origin` holds a token as a bare user, and over one that holds it
  as a password, the value is `https://example.invalid/g`. It is the same where the password holds a raw `@` or an encoded one, and a
  port stays with the host.
- AC2 — `ssh://git@example.invalid/g` and `git@example.invalid:g` — each comes back unchanged. So does an address with an `@` in its
  path.

**Read back from a receipt.** A scratch probe planted every row of `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS` as the remote of a
scratch gov, ran that gov's own `govkit.py apply` over a scratch target, and read `source_remote` from the receipt. Each row read as
the table says, and the planted secret was in no byte of a receipt and in nothing printed. The arm itself runs `apply` over one
stripped row and one kept row, since the rest say nothing more about the writer.

**What was already built.** DEPL-dShippedRelease-25 had the strip and the null of a credential that survives it. This unit binds the
strip to the start of the value and gives the shapes one table.

**Tried red by the builder.** With the strip taking a password alone, the bare-token row fails: the value reads null, by the re-read
of DEPL-dShippedRelease-25, so the host is lost and no token ships. With a predicate that calls a bare ssh user a credential, the
`ssh://git@` row fails. With the strip as DEPL-dShippedRelease-25 left it, the row with a second address fails. The first two were
planted in the probe's process, and the third put the old file back and then restored this one.

**What is still open.** The landed predicate answers false for an `https` userinfo that opens with an `@`, and for one with a raw `/` in its
password, so either address is recorded as it stands. Neither is a well-formed address. Closing them is a change of
`tools/govkit/upgrade_steps.py#CONFIG_USERINFO_RE`, a predicate the spec's non-goals leave alone.
