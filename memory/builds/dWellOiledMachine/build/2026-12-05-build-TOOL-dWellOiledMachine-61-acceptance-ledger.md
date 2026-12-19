# TOOL-dWellOiledMachine-61 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-61
**Caused-by:** TOOL-dWellOiledMachine-61

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon's own run
excepted (OK, verb offenders 1453, the pin unchanged). The criteria were observed on 2026-12-05 at
base `c3156ea61` by `profile.py` run from `tools/runtime` with `GOV_NODE_HOME` naming a fresh scratch
directory per case, and by `python -c` probes of the resolver. The two `New arm:` lines of spec section
7 were written, not run: their RED-first observations and the legs section 7 lists are owed to the
main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-61
- AC1 — `resolve_node_home({"GOV_NODE_HOME": "rel/x"})` raised naming `relative`, `resolve_node_home({"LOCALAPPDATA": "L"}, "win32")` returned `L/gov`, and the `node_home_py` block of `extract.py` was byte-identical to the canonical:
  extracted by the parity test's own `blk` awk, 38 lines (PINNED 2026-12-05) in each of `extract.py` and `profile.py`
  (PINNED 2026-12-05); a copy of `extract.py` with one byte changed inside the block compared
  different. The row's own run, and its red on that staged byte, are the close's.
- AC2 — `python profile.py show` over the §4 profile exited 0 and printed `another-repo` with `share = 1`; over no file it printed `profile — absent` and exited 1.
- AC3 — `profile.py show` over each of the four malformed profiles printed `profile — invalid` naming the rule and exited 2:
  a TOML syntax error read `not valid TOML`, `schema = "2.0"` read `names major 2, newer than this
  reader's 1`, `capacity = "six"` read `capacity must be an integer of at least 1`, and `token = "x"`
  read `key token is not in the profile's schema; schema 1 is closed`. None printed a profile.
- AC4 — `profile.py set capacity 8` with standard error a pipe printed `profile — refused · the owner's terminal proof is absent`, exited 1, and the file's bytes were unchanged; with `check_terminal_proof` patched to return `tty-cli` the same call wrote `capacity = 8` and `show` exited 0.
- AC5 — `profile.py set harness.claude-code.pool <value>` under the patched proof, the value `sk-` and 30 letters built in the probe, exited 2 naming `sk-key`, the file unchanged; the value planted by hand made `show` print `profile — invalid` naming `sk-key`:
  neither output carried the value, and the unpatched call withheld its proposed document naming
  the class instead.
- AC6 — `profile.py show --repo <scratch>` over a profile with `fleet-tag = "d"`, in a scratch repository whose `render_playbook.py --fleet-tag` answered `a` for this user, printed `profile — invalid` naming `d` and `a`:
  the scratch repository held a `.git` directory and `tools/playbook/` with this tree's
  `render_playbook.py` and a one-row `fleet.toml`; the same profile with `fleet-tag = "a"` read
  `read`, exit 0, and a repository with no playbook kit compared nothing, exit 0.
