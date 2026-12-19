# TOOL-dWellOiledMachine-4 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-4
**Caused-by:** TOOL-dWellOiledMachine-4

No merge bar and no self-test suite ran in this pass. The only gate leg run was the naming lexicon
(`python tools/lexicon/lexicon.py --check`, exit 0, P1 offenders at the pin, 1468). <!-- PINNED 2026-12-14 -->
The criteria were observed on 2026-12-14 at base `4d6bd0e5f`, with this pass's change applied, on node a (win32). <!-- PINNED 2026-12-14 -->
Each case ran `python intake.py fixture --case <name>` from the runtime kit's folder, over a scratch repository
under the system temp folder, with a session binding planted in it. No fixture wrote this repository's own
`requests/` or bindings.

Folded by M3:

- The hook reads the binding in process, through `session_binding.read_binding`, the function behind
  `session_binding.py read <id>`. It does not spawn that verb.
- The unbound line goes to stderr, as session_binding's hook verbs do. Stdout from a `UserPromptSubmit` pack
  goes into the session's context.
- Whitespace-only prompts count as empty and write nothing.
- `request.py` is resolved through `launch.resolve_kit_dir("loop", "request.py", HERE)`. It runs as
  `request.py key -` with `input=` and `encoding="utf-8"`, bounded by `KEY_TIMEOUT_S`, 4 s. <!-- PINNED 2026-12-14 -->
- The `purpose` cell of the `intake` record-kind row cites this unit's spec at S1, the record's definition, as the rows beside it cite theirs:
  `purpose.source` takes `owner` or `<path>:<line>`, never a symbol. The receipt's fields are
  `tools/runtime/intake.py#RECEIPT_KEYS`. <!-- PINNED 2026-12-14 -->
- The claude-code adapter's `prompt-submit` row still reads `value = "unmeasured"` at this base, so the payload fields
  `session_id` and `prompt` are the harness's hook reference and have not been measured.

**Evidences:** TOOL-dWellOiledMachine-4
- AC1: `--case owner` printed five `ok` lines and exited 0. The `.md` holds the 16 bytes `please land dFoo`. <!-- PINNED 2026-12-14 -->
  `request.py key <md>` printed the file's stem, and `show <key>` printed one receipt ending
  `redacted=0 bytes=16 capped=no`. <!-- PINNED 2026-12-14 -->
  A repeat and a re-typing (`Please  land DFOO`) gave three receipts on one key and left the `.md`'s bytes and its
  `st_mtime_ns` unchanged. `log --session` printed all three receipts. <!-- PINNED 2026-12-14 -->
- AC2: `--case secret` printed three `ok` lines. The `.md` carries `<redacted:github-token>`, the receipt reads `redacted=1`,
  and the token's bytes appear in no file under `requests/`. <!-- PINNED 2026-12-14 -->
- AC3: `--case oversize` printed three `ok` lines. The prompt was 70000 bytes, with the cap falling inside a three-byte <!-- PINNED 2026-12-14 -->
  character. The `.md` decodes strictly, is the prompt's head, is at most 65536 bytes and above 65533. <!-- PINNED 2026-12-14 -->
  The receipt ends `bytes=70000 capped=yes`. <!-- PINNED 2026-12-14 -->
- AC4: `--case act` (owner `act-0123456789ab`) wrote nothing and exited 0. `--case unbound` printed
  `intake — not written · no session binding for fx-unbound` on stderr, wrote nothing and exited 0. <!-- PINNED 2026-12-14 -->
- AC5, the hook's half only: `--case unwritable` puts a file where `requests/` would be. The hook exited 2 with one
  `intake — not written · ` line and wrote nothing. <!-- PINNED 2026-12-14 -->
  The dispatcher's half was NOT observed and is left to the close and to unit 75. `class` `record` with exit 2 is
  read by `dispatch.js` as said and never obeyed, and TOOL-dWellOiledMachine-75 S1 changes it to exit 1, a failed pack. This
  pass also leaves the pack unwired: it is in neither `.claude/settings.json` nor `.claude/hook-packs.json`.
- AC6: `grep -n -A12 'name = "intake"' tools/memory-tree/record-kinds.toml` printed `layer = "layer.runtime"`,
  `writer = "intake.py"` and `lifecycle = "append-only"`. `record_kinds.check_row` over the row returned `[]`. <!-- PINNED 2026-12-14 -->
  `grep -c '"witness"' tools/runtime/intake.fragment.json` printed 1, and `settings-merge.py --resolve-pack` accepted
  the fragment. <!-- PINNED 2026-12-14 -->
- AC7: `grep -n "INTAKE_CAP_BYTES\|65536" help/runtime.md` printed line 1348. The page's new section covers the
  owner scoping and the refused prompt. <!-- PINNED 2026-12-14 -->
- The whole fixture, all six cases, printed `intake: PASS — 0 failed`, exit 0, in 3.3 s. <!-- PINNED 2026-12-14 -->
  `rewrite-repeat` over `owner`, `skip-redaction` over `secret`, `skip-cap` over `oversize` and
  `skip-binding` over `act` and `unbound` each printed `intake: FAIL`, exit 1. <!-- PINNED 2026-12-14 -->
- A real pipe through `bash pyrun.sh intake.py hook`, carrying a two-line prompt, exited 0. `show` printed one receipt
  `bytes=17`, and `request.py key` over the stored `.md` printed the same key. A payload that is not JSON exited 2
  with one `intake — not written ·` line. <!-- PINNED 2026-12-14 -->

Owed at the close:
- The `runtime selftest` leg's new arm `test_intake`, observed RED then GREEN.
- `memory hygiene`, `runtime points registry`, `record-kinds` and `docs`.
- The `record_kinds.py --write` re-render of the HYGIENE template's `gen:record-kinds` region, which is outside this pass's dispatch.
- AC5's dispatcher half, through unit 75 and a wiring of the pack.
