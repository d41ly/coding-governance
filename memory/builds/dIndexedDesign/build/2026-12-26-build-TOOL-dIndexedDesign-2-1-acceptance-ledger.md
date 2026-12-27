# TOOL-dIndexedDesign-2 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-2
**Caused-by:** TOOL-dIndexedDesign-2

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `154cb4e0c3` with the pass's edits in
place. Each criterion was observed by the command it names over a scratch repository of the two builds AC1 describes,
and then by the new arms' own blocks, each run alone outside its suite.

**Evidences:** TOOL-dIndexedDesign-2
- AC1 — `python design_lib.py --overlaps` — exactly the three rows, each `unacknowledged`, then the counts line; with a
  DEFERRED spec dropped from the population, the arm's block failed.
  Note, TOOL-dIndexedDesign-38 S11: a write-set word joins where `check_meet_path` admits it, so a root file joins, and a root directory or a glob
  declares nothing.
- AC2 — `**overlaps**` — naming `TOOL-tB-1` it acknowledged that row alone; the path bullet on the other side acknowledged
  both rows of that path and no other.
- AC3 — `python tools/check-spec-tokens.py` — `spec-tokens: overlap` line and exit 0 with no policy file; one `[overlap]`
  hit line and exit 1 under a committed `refuse`; exit 0 once both paths were acknowledged; the one line under
  `index-only`. With the `refuse` branch never taken, the run exited 0 and three assertions failed.
- AC4 — `bash unattended.sh --overlaps` — the block named both units under `warn` and `refuse`, printed one line under
  `index-only`, and with no spec in the diff printed the LIVE count and `memory/LIVE.md`; each time ahead of the
  `overlap probe` line, at exit 0, and with the remote `HEAD` symref unset too. With the block returning first, the
  arm's block failed.
- AC5 — `python gen_build_index.py --write` — a line for tA and one for tB, each counting three pairs, one after the path
  bullet and `none` once every pair was acknowledged; the bytes held under `index-only`. With one line dropped from the
  render the arm failed.
- AC6 — `python design_lib.py --overlaps --record tA` — two runs wrote the first and the second sequence, each with the
  three rows, the value, the commit and both units on the Serves line.
- AC7 — `bash tools/memory-tree/check-memory-hygiene.sh --only 12` — over a scratch repository, the verb naming another
  build's unit, a path and a sibling passed with no mirror asked; `**overlap**` and a bullet with no payload each red.
- AC8 — `python tools/policy/policy.py get design.overlap` — `warn`; the key is in neither the unsummarised list nor the
  undocumented ledger, `help/reference/policy.md` holds its section, and both literal readers are found.
- AC9 — `python record_kinds.py --check` — its own reader, `check_record_kinds`, was called in process over this tree: no
  red, the `overlap` row counted as a `rows` kind. The leg itself is owed to the close.
- AC10 — `grep -n "overlaps" memory/TEMPLATE-SPEC.md` — the sentence naming the verb and its two payloads, the same bytes in
  the kit's template; the verbs guide's `--overlaps` entry names `design.overlap`.
- AC11 — `tools/loop/loop.toml` — loaded with `tomllib`: no `[[stand-in]]` row for the item, and its witness names
  `design_lib.py --overlaps`.

The populations the spec's Evidence section pins are derived again on every render: `memory/LIVE.md`'s Design overlaps
section holds them by build. No spec gained a bullet here; under the default `warn` each build acknowledges its own as
its specs are next written.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the four new arms, each of whose
staged breaks is named in the comment above it.
