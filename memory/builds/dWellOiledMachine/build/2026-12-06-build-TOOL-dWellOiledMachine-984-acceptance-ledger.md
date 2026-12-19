# TOOL-dWellOiledMachine-984 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-984
**Caused-by:** TOOL-dWellOiledMachine-984

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK, no function minted, P1 offenders unchanged at 1468). <!-- PINNED 2026-12-14 -->
The criteria were observed on 2026-12-14 at base `3cefb001e` with this pass's change applied, on node a (win32), <!-- PINNED 2026-12-14 -->
the pipe criteria reading `<scratch>/r.md` written by §6's `printf` under this run's scratchpad.

Folded by M3:

- The `key` subparser's help text is `the request file, or - to key the bytes on stdin`.
- The help page's paragraph names the refusal's subject as the file, or `-` for standard input, and pins the
  key's width as the `--request` paragraph above it does.

**Evidences:** TOOL-dWellOiledMachine-984
- AC1 — `--fixture --plant stdin-pair` printed `request: stdin-pair · 7a2dd7b36ba2 · 7a2dd7b36ba2 · equal · held`, <!-- PINNED 2026-12-14 -->
  exit 0. <!-- PINNED 2026-12-14 -->
- AC2 — `--fixture --plant stdin-empty-refused` printed one line holding `exit 2`, <!-- PINNED 2026-12-14 -->
  `request — refused: -: the request is empty once normalised` and `held`, exit 0. <!-- PINNED 2026-12-14 -->
- AC3 — `python tools/loop/request.py key - < <scratch>/r.md`,
  `cat <scratch>/r.md | python tools/loop/request.py key -` and `python tools/loop/request.py key <scratch>/r.md`
  each printed `7a2dd7b36ba2`, each exit 0. <!-- PINNED 2026-12-14 -->
  figure: DERIVED — the key is the file form's own output at observation time.
- AC4 — `printf '' | ... key -` printed `request — refused: -: the request is empty once normalised`, exit 2; <!-- PINNED 2026-12-14 -->
  `printf 'Fix\351' | ... key -` printed `request — refused: - is not UTF-8 at byte 3`, exit 2. <!-- PINNED 2026-12-14 -->
- AC5 — `normalised-pair`, `empty-refused`, `bom-pair` and `undecodable-refused` each printed a line ending
  `held`, each exit 0. <!-- PINNED 2026-12-14 -->
- AC6 — `grep -n "request.py key -"` printed `help/loop.md` line 1002 and `tools/loop/request.py` lines 5, 20 <!-- PINNED 2026-12-14 -->
  and 32; `key --help` printed `file  the request file, or - to key the bytes on stdin`. <!-- PINNED 2026-12-14 -->
- A file named `-` keyed as `./-` printed the key of its bytes, exit 0, not stdin's. <!-- PINNED 2026-12-14 -->

Fix pass, at base `7a9df9bdd` (leg: every held leg is budgeted, every budget row resolves): the `loop request fixtures` row of `tools/run-gates/selftest-budgets.txt` is re-priced over all six plants, each run by `python tools/loop/request.py --fixture --plant <case>` on node a, each printing a line ending `held`, exit 0, at 0.14s to 0.22s, 1.2s summed, x1.5 floored at 60, and carries `plants=6`. <!-- PINNED 2026-12-14 -->

Owed at the close: the `loop request fixtures` leg's new arm (`stdin-pair` and `stdin-empty-refused` read RED
with the `-` branch of `read_request_text` removed, `stdin-pair` also with that branch reading text-mode
`sys.stdin`), `memory hygiene` and `docs`.
