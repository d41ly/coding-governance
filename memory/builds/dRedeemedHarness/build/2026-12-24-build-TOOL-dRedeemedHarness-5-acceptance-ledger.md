# TOOL-dRedeemedHarness-5 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-5
**Caused-by:** TOOL-dRedeemedHarness-5

This pass ran no merge bar and no self-test suite. The probe is a scratch script that builds its own fixture
repository, with the suite's conf and one generated output, `regen.py`, `profile_bar.py` and no ignore rule for
bytecode, and merges two passes that conflict on that output under `env -u PYTHONDONTWRITEBYTECODE`.

**Evidences:** TOOL-dRedeemedHarness-5
- AC1 — the probe over the changed `pass-tree.sh` — both calls exit 0, `git status --porcelain` printed nothing after
  each, and `fx-out.txt` lists both passes' files. Over a copy with the export line removed, pass 2 exits 0 and leaves
  `?? tools/run-gates/__pycache__/`, and pass 3 exits 1 with the clean-tree refusal.
- AC2 — `grep -n` over `pass-tree.sh` — `export PYTHONDONTWRITEBYTECODE=1` at line 93, the line that sources
  `unattended.sh` at line 100.
- AC3 — `grep -n` over `pass-tree.test.sh` — the `unset` at line 46, the first `run_tool --merge` at line 198, and the
  new `git status --porcelain` arm at line 208, before pass 3's merge at line 209. The arm's own run is owed.
- AC4 — `grep -c bytecode` — 1 over the kit's `README.md` and 1 over `pass-tree.sh`.
