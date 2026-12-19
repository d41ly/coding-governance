# TOOL-dWellOiledMachine-35 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-35
**Caused-by:** TOOL-dWellOiledMachine-35

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
printed `lexicon OK`. The criteria were observed on 2026-12-07 at the first pass's base `9fe057400`, over the pass's
working tree; the re-dispatch at spec rev-8 applied that work unchanged at base `bbf98cac5` and re-probed AC1 and
AC8 over the tree on 2026-12-08. The evidence is the new arm's own steps, `test_session_node` and its two helpers lifted out of
`tools/runtime/selftest.py` and run alone by a scratch probe under the resolved Python 3.15: one bare remote and
its clones under `%TEMP%`, 12 of 12 held in 28.8 s (PINNED 2026-12-07); the `K35` block of
`skills/session-kickoff/manifest-check.test.sh` lifted out and run alone over a scratch repository holding a copy
of the runtime, policy and kickoff kits, 2 of 2 held; `manifest-check.sh --card --check` over a planted card in
that repository; and direct probes of `run_mail_ring` with the driver sourced.

Owed to the main loop at the close:
- the two `New arm:` lines' RED-first observations: `test_session_node` against a resolver that reads no binding
  and against a native row naming `act:ACT_RE`; the `K35` block against a pointers writer omitting the
  `sessions —` line
- the legs section 7 lists; `runtime selftest` now carries the new arm, about 29 s more (PINNED 2026-12-07)
  against its 60 s estimate row in `tools/run-gates/selftest-budgets.txt`, whose note this pass re-read: about
  34 s, x1.5 is 51, still floored at 60
- the `KDS6` arms of `tools/unattended/unattended.test.sh`, a suite, whose `mr_none` line and AC4 line this pass
  moved; this pass did not run them

**Evidences:** TOOL-dWellOiledMachine-35
- AC1: `grep -n -A3 '^\[\[native\]\]' tools/playbook/namespaces.toml` prints the `act` row naming
  `record_causes:ACT_RE` and the `session` row naming `record_causes:SESSION_ID_RE`, owner `dWellOiledMachine`;
  in the fixture `session_node.py show act-000000000000` printed `unresolved` and exited 1.
- AC2: in the fixture `show <s2>` printed `session — <s2> · node a · build fx · owner yes`,
  `runs-in — act-5e6f7a8b9c0d` (the act record naming `<s2>`), `after — <s1>` and `commit — <sha8>` of the
  `Gov-Session: <s2>` commit; `show <s1>` printed `owner act`, `runs-in — act-0a1b2c3d4e5f` and `after — none`.
- AC3: `show act-0a1b2c3d4e5f` printed `<s1>`'s lines, exit 0; the playbook kit's `load_view`, which runs
  `build_index` over the clone's HEAD tree, wrote an index holding rows, and the index file's bytes held
  `act-0a1b2c3d4e5f` 0 times and no row named `<s1>`.
- AC4: `write_binding act-ffffffffffff 1 b <task-sha>` exited 0; `show act-ffffffffffff`, with no session binding
  naming it, fetched the binding namespace once and printed `not-local: node b`, exit 0.
- AC5: observed by `session_node.py ring <ref> <id>`, the verb `run_mail_ring` runs, over a `gov-mail fx/<id>`
  record at the clone's cache ref: with the fixture claude-code table's `live-inbox` row `yes` it printed
  `ring — posted 2 · claude-code live-inbox reads yes` and the fixture inbox file held `mail — <id> · <ref>` once
  for each of `<s1>` and `<s2>`; with the row `no` it printed `ring — none · claude-code live-inbox reads no`,
  exit 0, and the file stayed empty; a record to `build:fy` printed `ring — none · no live session bound to
  build:fy`. The driver half: with the driver sourced in this worktree, `run_mail_ring` printed the verb's line
  `ring — none · no message 0123456789ab on refs/gov/mail/fx/a/s1`, the stand-in line with `run_runtime_tool`
  failing, and `ring — off (deps.messaging: mailbox-only)` under `mailbox-only`, each exit 0. A full `--mail
  post` is the `KDS6` arms' suite, owed.
- AC6: the `K35` block over the scratch repository: `render_sessions_line zSess35` printed `sessions — 35000001
  running · 35000002 idle` and not the `zOther35` binding; `zNone35` printed `sessions — none`. `--card --check`
  over a card whose `## pointers` lacks the line printed `POINTERS — the '## pointers' section has no 'sessions —'
  line, which POINTER_LINES lists; …` and exited 1; with `sessions — none` added it exited 0. In the fixture,
  `session_node.py sessions fx` printed `sessions — 11111111 running · 22222222 idle`.
- AC7: `grep -n "runs-in"` over `help/runtime.md` finds the section `The session node`, which names the edges
  `runs-in` and `after`, the classes `act` and `session`, `not-local`, and the `live-inbox` readings `yes`, `no`
  and `unmeasured`.
- AC8: over the tree, `read_native_classes` printed `[('act', 'record_causes:ACT_RE',
  'record_causes:--print-act-ids'), ('session', 'record_causes:SESSION_ID_RE', 'record_causes:--print-session-ids')]`;
  in the fixture `record_causes.py --print-session-ids` printed `<s1>` and `<s2>` and `--print-act-ids` printed
  `act-ffffffffffff`, each exit 0, and in a second clone holding no binding each exited 3.
