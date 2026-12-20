# TOOL-dWellOiledMachine-85 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-85
**Caused-by:** TOOL-dWellOiledMachine-85

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, `lexicon OK`, and `--suggest <name> --as py.function` `OK` for each of
the four names this pass adds). The criteria were observed on 2026-12-17 at base `c2fa9b663` with this pass's
change applied, through a probe of `read_node_salt` over an in-memory stand-in for `secret_scan`'s store, so no
real keychain was touched.

Folded by M3, no design change:
- §6: `commit_keys.py` has no `--fixture --case` verb; its cases are `--selftest --plant <case>`, the verb §7's
  `New arm:` line names, so `seeded-old-salt` and `seeded-old-env` are plants. AC3's `--digest` is the CLI's
  `digest`.
- §6 AC1: no `runtime.secret-home` value names a fixture store (that store is TOOL-dWellOiledMachine-94's, §3), so
  `seeded-old-salt` writes a scratch policy with `os-keychain` and runs the `digest s1` verb in process over an
  in-memory stand-in for `secret_scan`'s store reads and writes, as §5 requires of the real keychain; it carries
  AC3 too. `seeded-old-env` runs the `digest s1` CLI under `env-injected`.
- S2: a copy the store refuses still returns the old salt and is retried at the next call; minting there would
  orphan the digests S1 keeps. The failed copy's design is TOOL-dWellOiledMachine-94's (§3 hands-off).
- The old store names are spelled in `commit_keys.py` and in unit 992's `tools/govkit/steps/node_salt.py`, the
  two-answers class; the runtime kit installs without govkit, so the reader is not imported across kits.

Handed back: S4 and AC4. TOOL-dWellOiledMachine-33's spec reads `CLOSED · rev-10`, frozen (P19: a
CLOSED spec's correction is a new unit on top), and a builder edits no spec beyond its own status header; its S6
already names this unit as the one carrying the salt to the new names. `grep -c "migrates these names"` over it
prints 0 (PINNED 2026-12-17).

**Evidences:** TOOL-dWellOiledMachine-85
- AC1 — `ab` seeded under the old name `gov-node-salt` only, `runtime.secret-home` `os-keychain`: two
  `derive_session_digest("s1")` calls both equal the HMAC-SHA256 of `s1` under `ab`, the stand-in store then holds
  `ab` under `gov:node_salt` and still under `gov-node-salt` (`AC1 True True True`, PINNED 2026-12-17). With
  `read_old_node_salt` stubbed to find nothing, the same seed digests otherwise (`no-fallback AC1 holds: False`):
  the salt is minted. The plant `--selftest --plant seeded-old-salt` holds the same case.
- AC2 — `runtime.secret-home` `env-injected`, `GOV_NODE_SALT=ab`, `GOV_SECRET_NODE_SALT` unset: both digests are
  the HMAC under `ab`, and stderr carried `commit keys — node salt read from GOV_NODE_SALT; set
  GOV_SECRET_NODE_SALT` once over the two calls (`AC2 True`, PINNED 2026-12-17). The plant
  `--selftest --plant seeded-old-env` runs it through the `digest` CLI.
- AC3 — `cd` under `gov:node_salt` and `ab` under `gov-node-salt`: the digest `commit_keys.py --digest` names,
  the CLI's `digest` verb, is the HMAC under `cd` (`AC3 True`, PINNED 2026-12-17).
- S3 — neither name holding a salt, `read_node_salt` minted 64 hex under `gov:node_salt` and wrote nothing under
  the old name (`S3 mint True`, PINNED 2026-12-17); under `env-injected` with neither variable it raised
  `SaltMissing`, `the service manager set no GOV_SECRET_NODE_SALT`.
- AC4 — handed back, above: `grep -c "migrates these names" 2026-10-26-spec-TOOL-dWellOiledMachine-33.md` prints
  0, spec 33 being CLOSED; amended rev-5, dropped under P19.

**Owed to the close (M6):** the RED-first observation of the new arm `tools/runtime/commit_keys.py` · AC1 AC2
AC3, staged against 79 S7's reader with no fallback, run by the `commit-keys selftest` leg; the legs §7 names.
