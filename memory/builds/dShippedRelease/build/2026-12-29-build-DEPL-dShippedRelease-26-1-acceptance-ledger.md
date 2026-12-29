# DEPL-dShippedRelease-26 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-26
**Caused-by:** DEPL-dShippedRelease-26

The builder pass of 2026-12-29, node d. It ran no merge bar and no gate leg but the naming lexicon. Each planted case was run alone,
which stands in for the leg that runs it and does not replace it. One self-test was run whole, by a call of its function: the arms of
`held_halves.py`, which spawn nothing. No half ran, and the owner's opt-in was not asked for.

**Evidences:** DEPL-dShippedRelease-26
- AC1 — `python platform_matrix.py rows` — prints both rows with `half`, `uname`, `runs-on` and `launch`, and
  `check_platform_runners` finds nothing. A row whose `half` is `macos` exits 2 and is named, and so is each other malformed row.
- AC2 — `python tools/run-gates/held_halves.py --partition --half wsl --out <file>` — byte-equal to the base's over the base's
  manifest, and `windows` and `all` likewise.
- AC3 — `bash tools/run-gates/run-held-wsl.sh --native` — in a scratch repository with a stub `uname` and a stub runner: `Linux`
  exits 0 and `platform-verdict/<sha>/linux` holds `verdict GREEN`; a red runner exits 1 and one that left no verdict exits 2, each
  recorded; `Darwin` exits 2 and names the rows; a dirty tree is refused, and the clone's own git dir gains no stamp.
- AC4 — `python platform_matrix.py verify --sha <sha>` — under `held` with a `RED` record for `linux` and none for `windows-gitbash`
  it prints `red` and `unverified` and exits 0.
- AC5 — `verify = "off"` — prints `off` for each platform and exits 0, with the reader of a record taken out.
- AC6 — `python platform_matrix.py bar` — a `launch` that exits 1 exits 1, one that exits 0 exits 0, and a platform no launch reaches
  exits 1 as `unverified`. Under each other value it prints its skip line. `verify --sha` exits 1 on a `RED` record under `bar`.
- AC7 — `--ci-rows <dir>` — under `ci` and `app-only` two green jobs exit 0; one `RED`, one `NONE` and a `DEAD PROBE` exit 1. With the
  trust key at its default it exits 1 with `no pin`.
- AC8 — `["linux"]` — prints one line. `macos` and `pwsh-launch` read `unverified · no runner registered`. `[]` exits 2, by the policy
  kit's own refusal and by this program's.
- AC9 — `python tools/govkit/govkit.py cut` — through the deployer's dispatch, in a scratch clone with a bare remote: under `ci` a
  `RED` job exits 1 and tags nothing. Under `held` it tags, and the notes hold a `platforms` section naming each platform.
- AC10 — `python ci_emit.py render --target <fixture>` — with a receipt that holds `"python_floor": "3.15"` the file holds `bar-linux`
  with `runs-on: ubuntu-latest` and `python-version: '3.15'`. `python ci_emit.py check` exits 0. A receipt without the field exits 2.
- AC11 — `read_python_floor` — a target that declares gov's floor itself, its receipt holding none, gets the value that function
  returns on this tree. By deviation the receipt stays, since it names the install prefix.
- AC12 — `tools/policy/unsummarised-keys.txt` — neither key is in it, and `platform_matrix.py` binds `SUPPORTED_KEY` and `VERIFY_KEY`
  to their keys and passes each to `read_policy_value`. `policy.py lists --write` drained both; its `--check` is a gate and is OWED.
- AC13 — `help/README.md` — holds the row of `platforms.md`, and `run-held-wsl.sh` and `tools/run-gates/README.md` each state
  `--native`.

**What the spec asked of the landed parents.** The remote reader, the policy adapter and the leg factory stand as section 2 says. The
job of the emitted workflow was named `bar` and ran on Windows alone. The cut is `run_cut` in `kit_release.py`. DEPL-dShippedRelease-78
S38 is served: a launch resolves its shell by `verdict_backends.py`'s `resolve_bash`, and its first word is never the bare name.

**Seen to miss.** In a scratch copy of the kits, eight breaks of `platform_matrix.py` were planted one at a time, and each missed in
one case: a green over another manifest read as verified, a miss that passes under `ci`, an unreachable platform that passes, the
record's kind unread, the walk unbounded, a dead probe read as green, a default that differs from its row, and `off` that reads. The
unbroken copy held. OWED: the same of the arms of `held_halves.py`, `ci_emit.py` and `kit_release.py`.

**What each case took**, in seconds on node d, one at a time. `platform_matrix.py`: rows 0.4, records 1.7, supported 1.8, ci 1.6, bar
1.0. `ci_emit.py`: platforms 3.4, and the sum of all is 16. `kit_release.py`: platforms 27, which `govkit selftest` now pays, and cut 12.

**Not driven.** `--bar` in WSL and a `run` or `--paired` that files both halves: each reaches a whole bar or a held half. The function
that runs either was called alone with a stub runner, where `bar` asks for no full bar and no held tier. No Linux node ran anything.
The rendered workflow ran on no runner.
