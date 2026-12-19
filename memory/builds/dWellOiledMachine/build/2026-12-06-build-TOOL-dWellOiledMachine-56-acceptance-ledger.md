# TOOL-dWellOiledMachine-56 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-56
**Caused-by:** TOOL-dWellOiledMachine-56

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose
`--suggest` answered OK for each new name (`resolve_role_harness`, `resolve_role_auth`, `derive_credential_target`,
`check_credential_role`, `run_role_act_fixture`, `derive_bare_pin`, `read_role_act`, `run_roles_verb`,
`read_credential_reads`, `run_launch_fixture`, `test_launch_role`, and the fixtures' `seed_repo` and `seed_table`).
The criteria were observed on 2026-12-13 at the pass's base `ab3acb5b2`, over the pass's working tree, each fixture
over scratch repositories under the host temp directory.

Folded by M3, none a design change:
- `roles_lib.py` imports the memory-tree kit's `id_grammar.py` at load (`SLUG_RE`), so `selftest.py#test_launch`'s
  scratch kit copies that one module beside the roles kit S6 names; without it `act` cannot import.
- The fixture record's four cases need eight new files under `fixtures/`, and the runtime descriptor names every
  fixture, so `tools/runtime/kit.toml` lists them; it was declared with `--dispatch --writes`.
- Under `--bare` claude 2.1.332 loads no agent file and refuses `--agent <name>` before any credential is read
  (PINNED 2026-12-13), so `conformance.py#run_probe` drops the `--agent` pair from the `bare` case's argv.
- `launch_act` reads the role after the backend read, so a policy the backend refuses is refused as before; it
  calls `derive_bare_pin` with no binary version, the newest measured row answering (§5 risks).
- A `credential-check` refuses every reference that is neither the role's own nor the shared one, a bare class
  name such as `setup-token` included: deny by default.
- `preflight.py --live` with no roles kit, or a refused `act`, prints `NOT RUN` naming the refusal and exits 2.

**Evidences:** TOOL-dWellOiledMachine-56
- AC1: `python tools/roles/roles_lib.py --fixture --plant harness`: `roles: PASS — 3 case(s) · 0 failed` (DERIVED);
  `python tools/runtime/launch.py --fixture --plant harness` printed
  `launch — refused · harness · judge resolves codex, not claude-code`, and the builder launched.
- AC2: `--plant auth` ran `policy.py check` over the two planted files: red before the catalogue's `last`, then
  `"api-key" must be last` refused and `["setup-token"]` admitted, `roles: PASS — 2 case(s) · 0 failed` (DERIVED).
- AC3: `roles_lib.py --plant credential-role`: the judge's reference `act_setup_token_judge`, the builder's
  `act_setup_token`, `credential-check judge act_setup_token_builder` exit 2 (DERIVED from the fixture);
  `launch.py --plant credential-role`: the judge started on its own planted secret, and a resolver planted to hand it
  `act_setup_token_builder` printed `launch — refused · credential-role · act_setup_token_builder is not judge's`
  with no stub start.
- AC4: `python harness.py capability claude-code credential-read` printed the three-part value
  `· 2.1.332 · 2026-12-13` (PINNED 2026-12-13), exit 0, and on codex `unmeasured`, exit 1;
  `launch.py --plant credential-read` printed `credential — setup-token · skipped: credential-read unmeasured` then
  `credential — oauth-shared · started`;
  `conformance.py run --replay tools/runtime/fixtures/conformance/claude-code-2.1.332` derived both claimed rows,
  exit 0. The four live probes,
  run once through `run_probe` and `launch_act` on claude 2.1.332 under an empty home with fake values, derived the
  same two rows.
- AC5: `launch.py --plant bare`: `yes` and an absent row refused `launch — refused · bare-default`, `yes:--no-bare`
  ended the stub's argv with `--no-bare`, `no` carried neither flag, and `CLAUDE_CODE_SIMPLE=1` was filtered from
  the parent and refused on a built environment; `launch: PASS — 10 case(s) · 0 failed` for all four plants (DERIVED).
- AC6: `grep -c "roles.auth\|bare-default"` counted 9 lines in `help/runtime.md` and 2 in `help/roles.md` (DERIVED).
- Regression probes: `preflight.py --fixture` `PASS — 29 case(s) · 0 failed` and `act.py --fixture`
  `PASS — 18 case(s) · 0 failed` (DERIVED), each over the new launch path.

Owed to the main loop:
- the spec's status header to CLOSED, dated 2026-12-13: scratch-guard refused this builder's status-only edit,
  naming the spec class as gov-spec-writer's and a status edit as the main loop's or a card-routed builder's.

Owed to the main loop at the close:
- the `New arm:` lines' RED-first observations: `roles_lib.py`'s plants against a resolver reading only the runtime
  keys; `launch.py --fixture` against a `derive_bare_pin` returning nothing; `selftest.py`'s new conformance check
  against a `derive_conformance_rows` reading the four cases `unmeasured`.
- the legs §7 names, `runtime selftest` among them, which now runs `launch.py --fixture` as `test_launch_role`.
- `roles_lib.py --fixture` is wired into no leg: its arm is observed by a direct check only.
- the runtime descriptor's `requires` still names the policy kit alone, while `launch_act` now refuses without a
  roles kit: an adopter carrying runtime without roles is refused `launch — refused · roles · no roles kit`.
