# TOOL-dWellOiledMachine-39 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-39
**Caused-by:** TOOL-dWellOiledMachine-39

The builder ran no merge bar, no self-test suite and no gate leg in this pass but the naming lexicon, which
answered OK for each new function name. The criteria were observed on 2026-12-07 at base `7d6f9fb69` (PINNED
2026-12-07), spec rev-9, over the pass's working tree, by running each `bindings.py --fixture --plant <case>`
alone (the whole `--fixture` is the `runtime bindings fixtures` leg), `bindings.sh derive_act_identity`, and a
scratch probe of `push-main.sh --carry --slug fxFix` in a clone carrying the runtime kit and the playbook kit's
`edges.toml`. The case written into `tools/push-main.test.sh` was written and not run.

Owed to the main loop at the close:
- the three section 7 `New arm:` lines' RED-first observations, the `floor` plant's against a `FLOOR_KEYS`
  without `Gov-Act` among them;
- the `runtime bindings fixtures` leg itself, `push-main self-test` (case 23b) and the resolve-python parity
  and refuse_wrong_shell coverage arms over the two new carriers.

**Evidences:** TOOL-dWellOiledMachine-39
- AC1 — `--plant write` — `PASS write`: the first `write_binding` exit 0 left `refs/gov/bindings/act-3f9c0a1b2d4e` on the remote naming a parentless commit over the empty tree whose message parsed to `act epoch node task-sha`; the second exit 1, the ref unmoved; the writer's clone read it `ref`.
- AC2 — `--plant fields` — `PASS fields`: epoch `0`, a 13-hex act and a digest under `session` each exit 2 naming the field, then under `salted` a missing digest exit 2 naming `digest`; the remote held no binding; the live control, a salted write with its digest, exit 0.
- AC3 — `derive_act_identity` — `bash bindings.sh derive_act_identity act-3f9c0a1b2d4e` printed exactly `GIT_COMMITTER_NAME=gov-act` and `GIT_COMMITTER_EMAIL=act-3f9c0a1b2d4e@gov-act.invalid`. The author is not named.
- AC4 — `--plant two-nodes` — `PASS two-nodes`: both writes exit 0, clone C's `--check` exit 0 with 2 `bound ref` lines after 1 fetch, `bindings — 2 bound · 0 not-local · 0 red`.
- AC5 — `--plant merge-main` — `PASS merge-main`: the merged branch read `1 commit(s) · 0 act-made`, exit 0; graded from its fork point as `--default-tip`, exit 1 naming main's two act commits `not-local`.
- AC6 — `--plant unmarked` — `PASS unmarked`: the two-acts commit and the human-committed trailer each read `unmarked`, exit 1.
- AC7 — `--plant no-act` — `PASS no-act`: `Gov-Act: not-an-act` and an empty `Gov-Act:` each read `no act`, and `act-5e6f7a8b9c0d` with no binding `not-local`, each alone exit 1.
- AC8 — `push-main.sh --carry --slug fxFix` — the scratch probe printed the check's `range —`, `act — <sha8> · no act · not-an-act` and `bindings — 0 bound · 0 not-local · 1 red` lines and exit 1; over an act-made commit whose binding the remote held, `bound ref`, exit 0.
- AC9 — `grep -o "^# >>> [a-z_]*"` — over `bindings.sh` it prints `resolve_python`, `resolve_kit_dir`, `refuse_wrong_shell`, `health_log_sh`, `gov_feed_sh` and `gov_ref_sh`: S9's five blocks, and the `resolve_kit_dir` marker the canonical `resolve_python` block holds inside its own bytes; over `bindings.py` exactly `remove_tree_py`, `resolve_kit_dir`, `git_env_leaks_py` and `commit_trailers_py`, and `grep -c ">>> remote_ladder_py"` prints 0. Each carried block, extracted between its markers, hashed equal to its canonical. `grep -n -A3 "^# gov_ref_sh\|^# commit_trailers_py"` over the resolver suite names `bindings.sh` and `bindings.py` in the two carrier comments. `refuse-wrong-shell.sh --coverage` names no break in `bindings.sh`.
- AC10 — `runtime bindings fixtures` — `grep -n -A16` over the runtime kit's descriptor prints the `[[gate_leg]]` row with `enforces = ["principle.p35"]`; `leg_factory.py --check` exit 0, `fresh · 238 legs` (DERIVED).
- AC11 — `TOOL-dTotalRecall-106 ·` — the grep prints the ask's one row, its accept line naming `Made-by` and `bindings.py --read`, and no `over its range`.
- AC12 — `--plant floor` — `PASS floor`: a copy of the runtime kit's modules with no playbook kit beside it read the act-made commit `bound local`, `--check` exit 0, with 1 `unregistered-key check skipped` line on stderr. `FLOOR_KEYS` holds `Gov-Act` in the canonical block and its three copies, each block hashing equal, and `help/tags.md`'s floor list names it.
