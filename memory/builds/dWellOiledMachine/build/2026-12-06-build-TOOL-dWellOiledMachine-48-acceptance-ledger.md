# TOOL-dWellOiledMachine-48 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-48
**Caused-by:** TOOL-dWellOiledMachine-48

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/owner_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is a bare remote and one clone, run as session
`o48-s1` on fleet tag `a` with a scratch `GOV_NODE_HOME`. No world touched this repository's mailbox refs,
requests, intake records or node home. The base was `1db0851f`, on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1: the push carries the I28 line, the subject and the body. When a push is due, the adapter scan runs before
  the post, and a refused scan prints its line and posts nothing. The record door refuses a token shape in any
  mail anyway, so an item that cannot be pushed could not be posted either. The raise's time is taken after its
  policy reads, just before the scan and the post.
- S7: `notify.channel` names the row it pushes through. Under `terminal`, every non-terminal row at
  `point.notification-adapters` takes the push, which is the condition S9's report reads. The catalogue's
  `registry` cell names no point, so `terminal` is the only value a policy file can set today.
- S4: an item's kind is read from its subject, its build from the row's `from-build` and its recommended option
  from the row's `default`. A loosening item already posts `decline` as its default, so no body is read. A park
  runs the reminder, `--park`, `--lease release build` and `--mail ack project` in that order.
- S11: the fixture runs `owner_items.py` in its own process. That way it can name a planted point registry
  through `POINTS_FILE` and hide the policy kit from a copied roles kit through `launch.resolve_kit_dir`. No
  kit file is edited. Builds are `fxOwn`, `fxOld`, `fyNew`, `dAdep` and `dBdep`, because the slug grammar
  refuses `fx`.
- AC13, AC1, AC4: a case that decides before the owner deadline plants that deadline at `LONG_HOURS`, not
  `0.003`. Ten seconds is shorter than the three driver runs, each reading the remote, between a raise and its
  early decide on this node.
  - `LONG_HOURS`: 0.03 hours. <!-- PINNED 2026-12-15 -->
  - The spec's figure: 0.003 hours. <!-- PINNED 2026-12-15 -->
  - `flow.wait-ceiling`, planted under AC13: 0.0003 hours. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-48
- AC1 `--case loosening-silent`: the raise printed `recommendation — decline · loosens runtime.act-ceiling`. A
  decide before the deadline left the item `open`. A decide past it answered `decided decline · witness
  deadline …`. 3 checks ok, exit 0.
- AC2 `--case silence-apply-recommendation`, `silence-remind-then-park`, `silence-wait`: each was ok on both
  checks. A second decide changed nothing, and no second reminder was pushed.
- AC3 `--case push-push-when-away`, `push-turn-end-only`, `push-push-items-and-parks`: each was ok. The park was
  pushed under `push-items-and-parks`.
- AC4 `--case question-best-effort-recorded`, `question-park-item`, `question-park-build`, `question-stop-run`:
  each was ok on both checks, and so was `question-no-policy`. The four value cases ran before `LONG_HOURS`
  replaced the 0.01 hours they planted. That change moves only how long the attended item waits.
- AC5 `--case guarded-approval`: `flow.adapt` read `owner-approves` and the flow change was decided `decline`.
- AC6 `--case core-only`: `channel` printed `push-when-away: no push channel`, exit 0, and `presets.py load
  standard` exited 0.
- AC7 `--case owner-only`: one reminder, a park with its lease released, and no `decided` answer.
- AC8 `--case answer-no-tty`: the proposal, exit 2, and the item still `open`.
- AC9 `--case push-token`: no push was recorded, and `scan — refused · adapter` was printed.
- AC10: `help/runtime.md` gains "Owner items: a deadline on every question left to you, and the push while you
  are away". It names `run.on-owner-silence`, `notify.owner-items`, `notify.channel`, `run.owner-deadline` and
  `python owner_items.py answer <id> <option>`.
- AC11 `--case notify-dependents`: each dependent held exactly one `superseded` notice naming `fyNew` after two runs.
- AC12 `--case project-recipient`, `project-expired`: an acked item and an expired item each took an answer
  and then read `answered`. A second answer printed `answer — <id> · answered`, exit 1.
- AC13 `--case owner-deadline`: 5 checks ok, exit 0.
- Plants, observed red by this pass. `--case silence-wait --plant silence-always-apply` failed both AC2
  checks: the item read `answered` with `decided fix`, and the lease read `live`. `--case push-push-when-away
  --plant push-ignores-presence` failed the present-owner check. Each exited 1.
- Each fixture run was bounded by `timeout`. <!-- PINNED 2026-12-15 -->
  - The bound: 1500 s. <!-- PINNED 2026-12-15 -->
  - One case's wall time: about 70 to 180 s. <!-- PINNED 2026-12-15 -->

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/owner_fixture.py`, is a slow arm wired into no leg. The cases sum to about 50
  minutes on this node, so it is not in `tools/runtime/selftest.py`. Its RED needs the plants
  `silence-always-apply` (silence-wait, owner-only) and `push-ignores-presence` (push-push-when-away). The
  driver breaks need staging in `tools/unattended/unattended.sh`: `project` read as `build:project`, the
  answer guard refusing `acked|expired`, and the post's deadline always `flow.wait-ceiling` (AC12, AC13).
- The legs §7 names: `unattended kit gate`, `memory hygiene`, `python resolver`, `spec tokens`,
  `driver populations`, `scratch-guard self-test`, `tier2-review self-test`, `recall floor`, `recall floor
  arms`, `runtime selftest` and `runtime points registry`, plus the docs leg over the re-hashed `--mail`
  usage anchor in `help/loop.md`.

Fix pass, base `6d9c7e5b`, on 2026-12-15. <!-- PINNED 2026-12-15 -->

- The pass legs over `1db0851f7..810fb819a` redded `install-prefix (shipped surface)` on one spelling in
  `run_case_question_no_policy`: the roles kit's directory typed after `"kits"` in a path join. The case now copies
  each kit to the name of the directory `resolve_kit_dir` returned, and points the hidden resolver at the copy of
  the first one. Nothing else in the case changed.
- `bash tools/check-install-prefix.sh --offenders` printed 0 rows for `owner_fixture.py`. DERIVED
- `python tools/runtime/owner_fixture.py --case question-no-policy` printed `ok` on its AC4 check and `PASS — 0
  failed`, exit 0. DERIVED
- Owed at the close: the `install-prefix (shipped surface)` leg itself, run by the main loop.
