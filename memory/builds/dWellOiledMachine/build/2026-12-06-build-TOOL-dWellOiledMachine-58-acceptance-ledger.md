# TOOL-dWellOiledMachine-58 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-58
**Caused-by:** TOOL-dWellOiledMachine-58

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon. Its run
printed `lexicon OK` once four new names had been renamed into the declared verbs (`see` and `hold` became
`check_run` and `check_fact`, `order` became `derive_order` and `plant_writer_binding` became
`write_writer_binding`). The criteria were observed on 2026-12-08 at the pass's base `5f0ed034f`, over the pass's
working tree, by `python tools/memory-tree/door_fixture.py --case <name>`. That fixture is this unit's new arm.
Each case builds a scratch world under `%TEMP%`: a bare remote, clones `a` and `b`, the builds `fxFix` and `fyFix`,
`RUN_CLAIMS` on, and the I17 bindings `s1` (tag `a`) and `s2` (tag `b`) planted through `session_binding.py set`.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation for `tools/memory-tree/door_fixture.py`, every case staged against
  `write_gov_ref` with its door call removed. The builder observed two of them with the door stubbed as
  `GOVREF_DOOR=(true)` in the in-process shell. AC1's planted post as `s2` exited 0 and moved `s1`'s mail ref.
  AC2's forged tombstone exited 0, and the unit lease read `withdrawn`.
- the legs section 7 lists. The unattended kit's suites stay waived (README rule 8). Even so,
  `tools/unattended/resume-tick.test.sh` GH11 reds `no-session` until TOOL-dWellOiledMachine-63, as the spec says.
  The other fixtures of `tools/unattended/unattended.test.sh` bind no writer, only the lease and offer fixtures do,
  so any arm whose session writes a coordination ref outside them is refused `no-binding`.
- the `kit.toml` `requires_if` rows for the cross-kit resolves this pass added: memory-tree to runtime and loop,
  runtime and push-main to memory-tree, and unattended to memory-tree and runtime. No `kit.toml` is in this
  unit's paths.
- `KIT_UNATTENDED_VERSION` is unbumped. A bump re-stamps the kit's version rows, which lie outside this unit's
  paths, so the landing's mint carries it.
- `run_request_draw`'s subshell create runs with `CLAUDE_CODE_SESSION_ID=absent`, and the door now refuses it
  `no-session`, so the draw's request record is not written until its writer carries a session.

**Evidences:** TOOL-dWellOiledMachine-58
- AC1: `--case cross-session-mail` printed `mail — not written … door — refused · refs/gov/mail/fxFix/a/s1 ·
  cross-session`, exit 2, with the remote's ref unchanged. `--case own-mail` exited 0, and the remote held
  `s1`'s ref.
- AC2: `--case foreign-release` printed `lease refused — live-holder · fxFix/unit/TOOL-fxFix-1 · node a · session
  s1 …`, exit 1, and the lease stayed `live`. `--case forged-tombstone` printed `lease not written — door — refused
  · refs/gov/leases/fxFix/unit/TOOL-fxFix-1 · forged-tombstone`, exit 2, and the lease stayed `live`.
  `--case holder-tombstone` printed `lease — fxFix/unit/TOOL-fxFix-1 · released withdrawn · epoch 1`, exit 0.
- AC3: `--case prune-no-lease` checked two things. `--unlease fxFix` as `s2` printed `unlease — refused · not-holder
  …`, exit 2, and every mail ref stayed. After `s2`'s `mail-records` copy, its in-process `remove_gov_ref` under
  `life.unlease` printed `door — refused · refs/gov/mail/fxFix/a/s1 · not-holder`, exit 2, and the ref stayed. That
  case first read `not-copied`: the door's `read_field_lines` matched only a bare `**Id:**` line, never the
  `- **Id:**` list item `write_mail_records` writes. It now strips a leading `- `.
- AC4: `--case closing-build` printed `unlease — fxFix · 0 unit lease(s) · 1 mail ref(s) · build lease withdrawn`,
  exit 0. Every `mailbox-message` record read `**State:** undisposed`, `s2`'s ref was deleted and the build lease
  read `withdrawn`. `--verb deploy.unlease` printed `door — refused · refs/gov/mail/fxFix/b/s2 · not-closing-verb`,
  exit 2, and the ref stayed. With `--closing deploy.unlease` added, the same call printed `deleted`, exit 0.
- AC5: `--case other-mailbox` printed `door — refused · refs/gov/mail/fyFix/a/s1 · delete-refused`, exit 2, and
  `fyFix`'s ref was unchanged.
- AC6: in `--case quiesce-ceiling`, the first `--quiesce` printed `quiesce — waiting · 1 unit lease(s)`, exit 3. A
  run past the ceiling printed `quiesce — done · fxFix`, and its record's `Unit-leases` entry named the unit lease
  `ceiling`. `--unlease` then wrote that lease `withdrawn`. In a second world with no quiesce record, `--unlease`
  exited 2 with `door — refused · refs/gov/leases/fxFix/unit/TOOL-fxFix-1 · forged-tombstone`, and the lease
  stayed `live`. The fixture plants `act-ceiling = 0.01`, not 0.001. 0.001 h is 3.6 s, and one run of the case
  passed it on its first `--quiesce`, because posting the question and reading it back outran 3.6 s.
- AC7: `--case unwired` printed `door — not wired`, exit 2, with the ref unchanged. `GOVREF_DOOR` counted
  `3 3 3 3 3` over the `gov_ref_sh` block of the five copies.
- AC8: `grep -n "push rights"` found the limit at `help/runtime.md` and at `tools/unattended/VERBS.template.md`.
  The guide names `--quiesce`, `--unlease`, `GOV_DOOR_VERB` and the eight reason words. Its render
  `memory/guides/UNATTENDED-VERBS.md` is byte-identical to the template.
- AC9: `--case fenced-push-forged` exited 1. `run_build_push`'s door refused the beat naming `s2` with
  `door — refused · refs/gov/leases/fxFix/build · cross-session`, and the remote's branch and lease were unchanged.
- The dependents read: `loop_transition.py dependents --build dClosedLoop` printed `dTrueNorth`, exit 0, with no
  `KeyError: 'relations'`, now that `read_dependents` passes `render_edges` empty `relations` and
  `relation_types`.

Folds (M3):
- An owner's guarded tombstone is refused unless the owner holds the build lease. That is accepted, and S4(c) is
  not widened.
- AC5: the door identifies the closing build's mail ref by its build segment against the binding's `build`.
  `--unlease` sets that field after its holder check (`write_binding_build`). A non-closing writer's delete is
  `delete-refused` before any holder check.
- The slug is `fxFix`, not `fx`, because the slug grammar refuses a two-letter slug.
- S3 admits a record that carries no `session` or `fleet-tag` key, because a draw row carries neither.
- A create on `refs/gov/leases/` or `refs/gov/runs/` judges `src` alone, because it is parented on the feed's or
  the legacy tip. Everywhere else the door judges the whole chain.
- `runtime.act-ceiling` is read through `read_lease_policy` (default 1.5 h). The lander's verb is `land` and the
  commit queue's is `build.push`.
- `#test_build_push` plants no binding: its fixture declares no `.unattended.conf`, so its push takes no fence and
  meets no door. `#test_queue_fence` binds `sq` in both clones.
