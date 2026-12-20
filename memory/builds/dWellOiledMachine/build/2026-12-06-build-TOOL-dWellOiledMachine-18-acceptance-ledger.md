# TOOL-dWellOiledMachine-18 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-18
**Caused-by:** TOOL-dWellOiledMachine-18

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/waits_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is `owner_fixture.World`, a bare remote and the clone
`a` as session `o48-s1` on fleet tag `a`, plus the clone `b` as session `w18-b` on fleet tag `b`, each with a
scratch `GOV_NODE_HOME`. No world touched this repository's refs, mailbox or node home. The base was `0d06bf6a`,
on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1, S3, S5: `build_gov_commit`, `write_gov_ref`, `add_feed_sightings` and `check_deadline_passed` are shell
  functions, so `waits.py` reaches them by sourcing the unattended driver, `. unattended.sh` then
  `load_driver_conf`, the sourced form the driver's header documents. No second writer or clock exists.
- S3: the sweep makes two bounded fetches, each bounded by the driver's `REMOTE_BOUND`. The first reads
  `refs/gov/waits/*`, and the second reads the open waits' `on` refs, which are known only once the waits are read.
  A declaration knows both, so it makes one fetch.
- S2, S3: an exact `on` ref is fetched through its parent's glob refspec. Git refuses an exact refspec the
  remote does not hold, and `after` is `-` exactly then. `on` is held to a ref under `refs/gov/<namespace>/<name>`.
  The cache namespace `refs/gov/remote/` is refused there.
- S4: a woken wait whose `run/wake/<wait id>` row in `--claims` reads `landed` runs no wake again. An acquire the
  driver refuses skips the wake and prints its line.
- S5: the sweep's `by` on a `raised` commit is `CLAUDE_CODE_SESSION_ID`, or `absent` where none is set. The sweep
  ends with `waits — <n> open · woken <w> · raised <r>`.
- S10: the builds are `fxWait`, `fxFree` and `fxHeld`, because the slug grammar refuses `fx`. Each `waits.py` verb
  runs as a child process through the fixture's `--child` form. That way two nodes can sweep at once, each under its
  own environment, and a plant reaches the verb.
- Ask KICK-dKeptSession-92: `write_mail_post` refuses a post with no `CLAUDE_CODE_SESSION_ID`. At a real tick, a wait
  raised under `owner-item` is written `raised`, and its item's post prints that refusal. The fixture sets a session
  id on each node, as `owner_fixture.py` does.

**Evidences:** TOOL-dWellOiledMachine-18
- AC1 `--case declare`: the first declaration printed `wait — owner-request · r1 · fxWait · deadline …Z` and the
  second printed `wait — already open · 311b06537b75`. The remote held one ref under `refs/gov/waits/fxWait/`. An
  unknown kind exited 2 with `wait — refused` and wrote nothing. 4 checks ok.
- AC2 `--case wake`: a sweep with `on` unchanged left the wait `open`. After a commit at `refs/gov/life/fxWait`,
  the sweep wrote it `woken`, with `by` that commit. 2 checks ok.
- AC3 `--case unleased-request`: on `fxFree`, which has no build lease, the first sweep ran the recording wake
  once, and `--lease status run wake <wait id>` read `landed`. The second sweep ran nothing. On `fxHeld`, released
  by `a` and acquired by `b`, the sweep woke the wait and ran no wake. 3 checks ok.
- AC4 `--case owner-request-past`: a 1 s wait was swept three times. One owner item `owner item wait-deadline <!-- PINNED 2026-12-15 -->
  fxWait <wait id>` was posted, and the wait read `raised`. 1 check ok.
- AC5 `--case two-nodes`: both clones swept at once. Node `b` raised the wait, and `a` printed `raised 0`. One
  item was posted. 1 check ok.
- AC6 `--case dry-run-tick`: `resume-tick.sh --repo <clone> --dry-run` printed `wait — raised` as a would-be line,
  `wait — raised · owner-request · r7 · fxWait · owner-item (dry-run)`, and the ref still read `open`. 1 check ok.
- AC7: `grep -n "refs/gov/waits" help/runtime.md` matched line 1537, in the section "Waits: woken by the record
  they wait on, raised once past their deadline". That section names `waits.py sweep`, and it names the release
  ceiling's arm as dShippedRelease's.
- AC8 `--case closed-and-holder`: a sweep from `a` left the closed wait `closed` and the holder-only wait `open`.
  A sweep from `b` raised only the holder-only one. 3 checks ok.
- Each case's wall clock is bounded by `CASE_BOUND_S`, and each verb by `VERB_BOUND_S`. Every run was also
  bounded by `timeout`. <!-- PINNED 2026-12-15 -->
  - `CASE_BOUND_S`: 900 s. <!-- PINNED 2026-12-15 -->
  - `VERB_BOUND_S`: 600 s. <!-- PINNED 2026-12-15 -->
  - One case's wall time on this node: 33 to 115 s. All seven cases take about 7 minutes. <!-- PINNED 2026-12-15 -->

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/waits_fixture.py`, is wired into no leg. Its cases take about 7 minutes, so it is
  not in `tools/runtime/selftest.py`, as `owner_fixture.py` is not. Its RED needs these plants:
  - `no-cas-no-raised-check` red on `owner-request-past`, `two-nodes` and `closed-and-holder`.
  - `id-by-time` red on `declare`.
  - `wake-unchanged` red on `wake`.
  - `wake-ignores-lease` red on `unleased-request`.
  - AC6's break is staged in `tools/unattended/resume-tick.sh`: `run_waits` not passing `--dry-run` on.
  - `two-nodes` reds under its plant only when the two sweeps overlap, which the fixture's docstring names.
- The legs §7 names: `unattended kit gate`, `memory hygiene`, `python resolver`, `lexicon naming predicates`,
  `spec tokens`, `runtime selftest` and `runtime points registry`.
