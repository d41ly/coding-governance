# TOOL-dWellOiledMachine-38 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-38
**Caused-by:** TOOL-dWellOiledMachine-38

This pass ran no merge bar and no self-test suite. The only gate leg it ran was the naming lexicon. The
criteria were observed on 2026-12-07, at base `8c92443e6` with this pass's change applied, by probes
of the changed code:
- the unit's own CLIs over scratch repositories under the temp dir;
- `node -e` calls into `scratch-guard.js`'s exports;
- the `replay` and `tail-pointers` plants of `skills/session-kickoff/card-store.fixture.sh`;
- the `compact-card`, `card-cap` and `silent-replay` plants of `python tools/runtime/session_binding.py --fixture`.

The section 7 `New arm:` lines were written, not run. Their RED-first observations, except the witness's,
and the legs section 7 lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-38
- AC1 — The probe ran `--card --write --session t1` in a scratch clone of the tree.
  - The binding `gov/session-bindings/t1.md` held one `<!-- card -->` line.
  - Its card view matched the base script's card for the same inputs, except for the timestamps, the
    dirty count and the keys line.
  - `orientation/t1.md` was absent.
  - `session_binding.py read p38m --card` printed the view's `orientation — p38m · written …` first
    line, and `read` printed the header and the card below it.
- AC2 — `--card --path --session t1` printed `<common>/gov/session-bindings/t1.md`.
  - Before and after an append of a body holding a READY line and a `## route`, the bytes above the
    marker matched except for the `build:` header field. Unit 12's S4 sets that field from the route.
  - `## delivery` was kept.
- AC3 — `readCard` over an `owner: yes` binding with no card view and no legacy card returned the
  binding's path, `owner yes` and text `''`.
  - `checkOriented` denied, naming the binding path and the existing "no real READY line" sentinel
    message. It printed no `orientation card absent` witness.
- AC4 — `checkRouted` allowed a routed write whose binding's `## route` names a buildable unit.
  - With neither a binding nor a legacy card, it denied naming `gov/session-bindings/<sid>.md`.
- AC5 — `checkOriented` over a binding naming `owner: act-0123456789ab` returned the witness
  `orientation exempt — act session act-0123456789ab`.
- AC6 — `readCard` with only `orientation/<sid>.md` returned its text, with `shown` ending `(legacy card)`.
  - With a binding holding a card view, the binding's text was returned, not the legacy card's.
  - `session_binding.py read <sid> --card` printed the legacy card, with `session-binding: (legacy card)`
    on stderr.
  - With neither, it exited 2: `no card for session nope38: its binding holds no card view and no legacy
    card exists`.
  - The card-store `replay` plant printed `WOM38 AC6 the replay reads the legacy card where no binding
    holds one · held`.
  - The `actions-free.fixture.sh` `commit-tree` case showed `(legacy card)`.
- AC7 — `git grep -n "orientation/" -- skills tools` printed 34 hits (PINNED 2026-12-07). Each hit is
  one of these:
  - a legacy-read arm: the WOM38 AC6 arms and the `commit-tree` case;
  - the upgrade row's surface and its step program;
  - a path the folder keeps: the build-card cache `<slug>.md`, `.boundary`, `.lock`,
    `card-fixture.verdict`, and the `orientation-cards` record home.

  Each suite S6 names plants bindings and keeps one legacy arm.
- AC8 — `python tools/govkit/upgrade_steps.py list` printed `kickoff-manifest/card-into-binding · unlanded`.
  - `--window` printed `<git-common-dir>/orientation/<sid>.md · open`.
  - The witness exited 0 on this tree and 1 on the base checker, which has no `put-card`. That exit 1 is
    the witness arm's RED-first observation.

Also observed:
- `card-cap` and `silent-replay` exited held.
- `compact-card` was held on three runs. On one earlier run, `--card --replay` exited 9, with the
  expected step-two and card lines printed. That run was not reproduced; it is named here as a flake to
  watch at the close.

**M3 folds.**
- The spec gives no message for a binding that has no card view. That case reads as an empty card,
  so the existing sentinel refusal names it.
- `--card --path` derives the binding's path in shell, with no python spawn.
- The checker's resolver accepts only a writer inside the tree it runs in. The suites therefore copy the
  runtime kit's writer into each fixture tree at `<tree>/<home>`, excluded through `info/exclude`.
- The checker resolves `session_binding.py` once per run. The two spawn-count arms in
  `manifest-check.test.sh` exclude that one lookup, which belongs to the runtime kit, not the reader.
