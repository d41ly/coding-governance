# TOOL-dWellOiledMachine-982 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-982
**Caused-by:** TOOL-dWellOiledMachine-982

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function`, OK for `print_run_state` and
`resolve_session_cache`). The criteria were observed on 2026-12-14 (PINNED 2026-12-14) at base `2ac0968dd` with
this pass's change applied, from the worktree root, by direct runs of `tools/roles/handoff.py run-state` over
§6's scratch session file, written under the session scratchpad; §6's script printed `423 576 721` (PINNED
2026-12-14).

Folded by M3, no design change: a negative `--from` is refused with the same exit 1 line as a mid-line one,
since S3 admits only 0 or a line start.

**Evidences:** TOOL-dWellOiledMachine-982
- AC1 — `run-state --session <scratch>/s.jsonl` printed
  `{"id":"t1","notified":true,"run":"wf_1","status":"completed"}`,
  `{"id":"t2","notified":false,"run":"wf_2","status":null}` and `{"offset":721}`, in that order, exit 0.
- AC2 — with `--from 576` it printed the `t1` line, then `{"offset":721}`, no `t2` line, exit 0.
- AC3 — with `--from 423` it printed the `t1` line, then the `t2` line holding `"run":"wf_2"` and
  `"notified":false`, then `{"offset":721}`, exit 0. With `--from 721` it printed the offset line alone.
- AC4 — after `printf '{"type": "user"' >>` the file, the AC1 call printed the same three lines, the last still
  `{"offset":721}`, and `--from 721` printed `{"offset":721}` alone.
- AC5 — `--from 1` and `--from 99999` (and `--from -3`) each printed nothing on stdout and
  `handoff: --from <n> is no line start of <file>, whose size is 721` on stderr, exit 1;
  `--session <scratch>/none.jsonl` exited 2 with `--session names no file`; no `--session` exited 2 with
  argparse's `the following arguments are required: --session`.
- AC6 — `grep -c "common_git_dir(root) / SESSION_CACHE_DIR" tools/roles/handoff.py` printed `1`, inside
  `resolve_session_cache`; after AC1, `<git common dir>/handoff-calls/df867177b47e5646.json`, the sha256 of the
  scratch file's resolved posix path cut to 16, was present. `agents --run wf_1 --session <scratch>/s.jsonl`
  still read the session through the moved block and exited 1 on the absent journal, as before.
- AC7 — `grep -n "handoff.py run-state" help/roles.md tools/roles/handoff.py` matched `help/roles.md:329` and the
  docstring's usage line and verb paragraph; `run-state --help` lists `--session` and `--from`.
- AC8 — after `python tools/codebase-map/gen_map.py --write`,
  `grep -c '"id": "print_run_state"' memory/map/generated/symbols.json` printed `1`, as
  `grep -c '"id": "print_agent_objects"'` does, and `resolve_session_cache` likewise.

Owed to the main loop at the close: §7's legs at the bar. No `New arm:` line is declared, so no RED-first
observation is owed.
