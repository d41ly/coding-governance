# TOOL-dWellOiledMachine-19 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-19
**Caused-by:** TOOL-dWellOiledMachine-19

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function|js.function`, OK for every minted name). The
criteria were observed on 2026-12-14 (PINNED 2026-12-14) at base `78f29ee1` with this pass's change applied, from
the worktree root, by direct runs of `tools/roles/handoff.py` and `tools/runtime/shape.py`, whose `--fixture`
plants build their scratch repositories under the temp dir.

Folded by M3, no design change:
- S2 names no workflow for a harness serving two entries; the named call takes the work order's `workflow`, else
  the harness's one entry, and refuses a two-entry harness with none named, failing closed. It records the entry
  as `shape-workflow`, which S6's `Workflow` field and kind test read.
- S4 hashes the call's `args.roles` and `args.efforts`, which pass rule 4 only when the named call's args carry
  them: the args carry the work order's `roles` and `efforts` where it gives them, else the shape's own.
- S4's `fan` is the harness row's value at each stage key of the named `shape-parts`, since a row holds the union
  of the keys of every entry the script serves.
- S4's `shape` rule is declared in both act-binding packs' refusal rows, so the dispatcher swaps its rule line
  rather than failing the pack; `act-binding.js` reads the policy through `dispatch.js`'s `readPolicyKey`,
  exported rather than copied.
- S6 writes `<act>.shape-run` beside the named call after a door exit 0, which AC6's "a second run makes no call"
  needs; a transcript this node does not hold writes no row.
- `handoff.py shape-digest` takes `--json`, the hash with its parts, so the named call takes both from one run.
- `tools/runtime/kit.toml` needed no change: its `include = "**"` ships `shape.py`.

**Evidences:** TOOL-dWellOiledMachine-19
- AC1 — `python tools/roles/handoff.py shape-digest tier2-review closing-review` printed `be20315b828b` twice
  (PINNED 2026-12-14); `shape.py --fixture --plant digest` saw the named call written for closing-review carry
  that hash, and a scratch copy of the roles kit with closing-review's first stage `fan` raised by one print
  another, 3 ok.
- AC2 — `python tools/runtime/shape.py --check-rows` printed `shape: 3 row(s) · 0 finding(s)`, exit 0; the
  `check-rows` plant's doctored registry, the unattended-unit row removed, a `nosuch` row added and the
  unattended-build `builder` fan set to 2, exited 1 naming each and `3 finding(s)`.
- AC3 — the `builder-as-reviewer` plant's call through `node act-binding.js PermissionRequest` was denied
  `BLOCKED by act-binding: shape · <act> · roles, efforts differ`, ending `rule — shape`, nothing admitted.
- AC4 — the same call with `roles.shape-enforce = "record"` committed in the scratch policy file was allowed, and
  `<act>.shape-mismatch.json` held `parts` `["roles", "efforts"]`.
- AC5 — the `reconcile-shape` plant reconciled agents matching `E` and `F` `clean`; one agent at another effort
  reconciled `void` naming `shape efforts differs` under `refuse`, and `clean` naming it under `record`.
- AC6 — the `row` plant's per-unit act reached the stubbed door once with
  `new shape-run --act <act> --build fx --unit TOOL-fx-1` and `Workflow`, `Shape`, `Shape-match=yes`, `Agents=1`, `Efforts`, `Out-tokens=512`; a second
  run and a closing-review act made no call.
- AC7 — `grep -n "roles.shape-enforce\|shape-digest" runtime.md` in `help/` matched 3 lines (PINNED 2026-12-14) naming both.
- Beside them: `python tools/runtime/act_binding.py --fixture` passed every one of its plants with the named call,
  facts and reconcile changed; arm 30's new case, extracted from `tools/roles/adopt-roles.test.sh`, parsed, and
  `shape-digest` answered in a scratch repository holding no policy kit, as that arm's fixture does at that point.

Owed to the main loop at the close:
- the `New arm:` lines' RED-first observations: `shape.py --fixture` with the digest compare removed from
  `act-binding.js` (AC3, AC4 red) and a reconcile reading no effort (AC5 red), and arm 30's `acsd` case with the
  digest staged over roles and efforts alone; then the roles adopter self-test whole, whose floor moved from 249
  to 250 (PINNED 2026-12-14), on the owner's opt-in.
- the legs §7 names, `runtime points registry` and `runtime selftest` among them, at the bar.
