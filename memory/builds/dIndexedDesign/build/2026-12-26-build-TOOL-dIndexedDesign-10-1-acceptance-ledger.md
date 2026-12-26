# TOOL-dIndexedDesign-10 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-10
**Caused-by:** TOOL-dIndexedDesign-10

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `04c2dc8497` with the pass's edits in
place. Each criterion was observed by the command it names, or by the block of the arm that holds it run alone outside
its suite.

**Evidences:** TOOL-dIndexedDesign-10
- AC1 — `bash tools/unattended/check-playbook.sh --resolve tools/unattended/playbook.fixture.md` — `playbook:
  tools/unattended/playbook.fixture.md`, exit 0.
- AC2 — `--resolve` over `memory/guides/PLAYBOOK-TEMPLATE.md` and `tools/unattended/playbook.fixture.template.md` — each
  exit 1 with `a template is the canon, never a playbook`; over `README.md` exit 1 with `no step_selector line`. With the
  template branch of `check_is_playbook` taken out, the suite's block failed on both of its template cases.
- AC3 — `--at 741904ee8~1` — exit 1, `not tracked at a6f31f9f`; `--at no-such-ref` exit 2; `tools/../x.md` exit 2, refused
  while the arguments are read, before the file's first git call.
- AC4 — `bash tools/unattended/check-playbook.sh` — exit 0 at `47da51dd3a`, and it printed `population 1 playbook(s)`; the
  driver ran it at the merge, since a role agent runs no gate leg. The builder's own reading: the population blocks of
  the script at base and of this one, evaluated over this tree in one shell, each selected
  `tools/unattended/playbook.fixture.md` and nothing else.
- AC5 — the driver's `--authorization` in a scratch clone of committed recipe builds — a README naming
  `memory/guides/PLAYBOOK-TEMPLATE.md` was refused by check 46 with `a template is the canon`, one naming `README.md` by
  check 46 with `no step_selector line`, one naming an absent path by the BASE read's own refusal, and one naming the
  kit's fixture passed the recipe arm to the next check. The `awk` read over `check_authorization` finds the call.
- AC6 — `python tools/memory-tree/record_kinds.py --check` — exit 0, the count line holds `playbook header`, and the
  `homeless records` line is the line it printed at base, byte for byte; the row prints the columns the criterion names.
- AC7 — `python tools/loop/placement.py --fixture --plant repeat-not-playbook` — held: the check over `README.md` exits 1
  with `placement: refused — repeat ·` and `no step_selector line`, and so do a template's path and no path with their own
  reasons; `--plant repeat-playbook` held, the check passing; `refusals` held over `not tracked at`.
- AC8 — `grep -c 'record-kind.playbook' loop.md` in `help/` — both passages S4 names are found.
- AC9 — the `python -c` read over `tools/gate-legs.json` — `['playbook validity gate']`.
- AC10 — `derive_record_kind` over every tracked Markdown path with its text — the `playbook` row for
  `tools/unattended/playbook.fixture.md` alone, the path the AC4 probe selects; None for the two templates and `README.md`;
  a brief of this build written `log` kept the `log` row over a text carrying both lines; with `lines` staged to
  `^no-such-line` no path was selected.

The member table that `record_kinds.py`'s own arms hold was run alone: it held, and it failed once
`derive_record_kind` was stood in for by a function answering None. Its plant `homeless-member-home` reds the homeless
record.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the spec's three new arms and of
the two arms of `record_kinds.py`. The resolver's block names its staged break in the comment above it; the recipe
preflight's is a preflight that tests for a `toml` fence alone, and the placement plants' is a fact that tests the path's
existence alone.
