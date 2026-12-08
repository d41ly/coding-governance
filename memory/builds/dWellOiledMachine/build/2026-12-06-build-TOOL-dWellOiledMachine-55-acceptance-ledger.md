# TOOL-dWellOiledMachine-55 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-55

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, whose
`--check` printed `lexicon OK` and whose `--suggest` printed `OK` for every name this pass minted. The criteria were
observed on 2026-12-08 at the pass's base `8b7085812`, over the pass's working tree. The evidence is the two new
arms run alone by scratch probes under the resolved Python: `test_lease_store` in `tools/runtime/selftest.py`, five
bare remotes and a scratch repository under `%TEMP%`, 9 of 9 held in 34.1 s (PINNED 2026-12-08); and the policy
case `registry-arm` in `tools/policy/check_policy.py`, called as its function, 3 of 3 held in 3.6 s (PINNED
2026-12-08); and direct probes of each module.

Owed to the main loop at the close:
- the exit-0 observation of `python points.py check` (AC1), which a hook reserves as the `runtime points registry` leg;
  this pass read `check_points(*read_points())` in process instead, which returned `[]`
- the two `New arm:` lines' RED-first observations: `test_lease_store` against a `check_host_row` that reads no
  transport field, and `registry-arm` with the point row absent from `check_value`'s arm
- the legs section 7 lists; `runtime selftest` now reads about 227 s (DERIVED: 34 + 159 + 34), its budget row
  raised to 341 here, while its 180 s ceiling in `tools/gate-legs.json`, outside this pass's paths, does not hold it
- the `docs` leg: the catalogue edit moves `policy:deps.messaging`'s fingerprint from `21013b0f` to `4828d0a0`
  (DERIVED by `derive_usage_fingerprint`), re-stamped on `help/loop.md` in this pass, a path its
  `--dispatch --writes help/loop.md` declared

**Evidences:** TOOL-dWellOiledMachine-55
- AC1: `grep -n -E 'point\.(lease-stores|doorbells|offer-sources)' points.toml` listed the three `[[point]]` rows
  and the `git-refs` and `node-pick` adapter rows; `check_points` over the registry returned no finding;
  `hosts.py --check` over the shipped rows printed `2 host row(s), 0 refused`, and over a scratch registry whose
  row `norefs` lacks `custom-refs` printed `point.host-adapters/norefs · no custom-refs: …`, exit 1.
- AC2: `lease_store.py conform --remote <plain>` printed `fence — pass`, `tombstone — pass` and
  `atomic-landing — pass`, exit 0, leaving no ref on the remote; against the remote with
  `receive.advertiseAtomic false` it printed `fence — fail · the remote refused the atomic push … fatal: the
  receiving end does not support --atomic push`, exit 1.
- AC3: the plain remote printed `tombstone — pass`; against one pruning the released lease it printed `tombstone — fail`:
  its `post-receive` deletes a ref updated to a `status: landed` commit, and the line read `tombstone — fail · the
  queued claim <sha8> won over the tombstone of refs/gov/conform/<n>/tombstone, which the store pruned`.
- AC4: the plain remote's `atomic-landing — pass` reads the remote's lease tip as the beat, `status: live` and
  `renews: no`; against a remote whose `pre-receive` refuses a `*/mail` ref it printed `atomic-landing — fail · the
  remote refused the landing push: … [remote rejected] (pre-receive hook declined); ls-remote shows the branch and
  the lease unmoved`.
- AC5: `conform --remote <refusing refs/gov/> --host fx-host`, the host rows stubbed to one `fx-host` row declaring
  `custom-refs = true`, printed `host — fail · fx-host declares custom-refs and the remote refused
  refs/gov/conform/<n>/host`, exit 1. In a scratch repository carrying copies of the unattended, policy, runtime and
  playbook kits, `requesting-node` (the default `run.host`) planted `custom-refs = false`, `fallback = "branch"`:
  `--lease acquire build fx` exited 0, the remote holding `refs/heads/gov/leases/fx/build` and nothing under
  `refs/gov/`, and `--lease release build fx` printed `lease — fx/build · released · epoch 1`; with
  `fallback = "none"`, `--lease acquire build fy` printed `lease — not acquired · host requesting-node writes no
  refs`, exit 2, the remote's refs unchanged.
- AC6: `python policy.py get deps.messaging` over a planted `stub-bell` exited 2 naming `point.doorbells`, in a case
  repository of the policy kit's copy and a planted runtime point registry, its refusal reading `no [[adapter]] row
  at point.doorbells registers it`; with a row
  registering `stub-bell` there it printed `stub-bell`, exit 0; `policy.py get runtime.owner-harness` over `codex`
  printed `codex`, exit 0. In process over the shipped catalogue and registry, `check_value` admits `codex` for
  `runtime.owner-harness` and refuses `nope`.
- AC7: `grep -n "point.lease-stores" help/runtime.md` finds the section `The transport points: lease stores,
  doorbells and offer sources`, naming the three points, `custom-refs`, `auth-class` and `fallback`, and
  `python lease_store.py conform --remote <url> [--host <name>]`.
