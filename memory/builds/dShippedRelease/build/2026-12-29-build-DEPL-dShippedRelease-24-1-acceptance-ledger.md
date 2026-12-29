# DEPL-dShippedRelease-24 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-24
**Caused-by:** DEPL-dShippedRelease-24

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each criterion was
seen over a scratch repository, its managed file a scratch one. `C:\Program Files\ClaudeCode` and `C:\ProgramData\ClaudeCode` were
absent before the first case and after the last. The key stays `project` here, and `.claude/` keeps its bytes.

**Evidences:** DEPL-dShippedRelease-24
- AC1 — `git grep -l '"class": "refuse"' -- '*.fragment.json'` — prints the paths the criterion pins, and `--check-guards` over a clone
  of this tree that landed `managed` prints one line for each guard it pins: those packs and the halves of the design's table.
- AC2 — `python tools/settings-merge.py --resolve-target` — prints `.claude/settings.json` with `guards = "project"` landed. With no
  policy kit it prints the same, and names the missing kit on stderr.
- AC3 — `python tools/settings-merge.py --resolve-target` — with `guards = "managed"` landed it prints
  `C:\Program Files\ClaudeCode\managed-settings.d\gov-guards.json`. Called for the other platforms, `derive_managed_dir` answers
  `/Library/Application Support/ClaudeCode` and `/etc/claude-code`.
- AC4 — `python tools/settings-merge.py --install-guards` — writes one entry per guard event, none with an `onFailure`, and
  `gov-guard-packs.json` with every guard's row. A second run changes no byte, the project's two files keep theirs, and under
  `project` the verb exits 2 and writes nothing.
- AC5 — `python tools/settings-merge.py --install-guards` — over an entry that names `scripts/runtime/dispatch.js`, and over a guard's
  row of another path, it exits 2 with both commands in the line. Both files keep their bytes.
- AC6 — `python tools/settings-merge.py --check-guards` — reads `note` with the files absent, `ok` after the install, and `UNWIRED`
  with exit 1 after a changed command in either file. Under `project` it prints nothing.
- AC7 — `bash tools/check-wiring.sh --check` — prints the guard's `UNWIRED` line and exits 1 over one changed command. With the file
  absent it prints a `note` and exits 0, as it does under `project`.
- AC8 — `python tools/govkit/govkit.py update --target <fixture> --write` — prints one line naming `--install-guards` over a release that
  lands no fragment, and again over one that does. Nothing appears at the managed directory the fixture names.
- AC9 — `grep -cx 'install.guards' tools/policy/unsummarised-keys.txt` — prints `0`, and `policy.py lists --check` exits 0.
- AC10 — `git grep -n 'read_policy_value("install.guards"' -- tools/settings-merge.py` — prints the literal call.
- AC11 — `grep -n 'managed-guards.md' help/README.md WIRE-INTO-PROJECT.md` — prints a pointer from each.
- AC12 — `node tools/runtime/dispatch.js PreToolUse` — with `scratch-guard` out of the project's table and `GOV_GUARD_PACKS` naming the
  installed one, a write to `/tmp` exits 2 with that guard's refusal. With the variable unset it exits 0, and with the hook file gone it
  exits 0 with one line naming the row.

**What a tool call gets from the managed table**, each seen by a case of `tools/settings-merge.py#check_guard_arms`:

- No table: the project's packs, and nothing said.
- A table that is no JSON, or whose event is no list: the project's packs, and one line on stderr. The wiring check says `UNWIRED`.
- A row whose hook this project lacks: that guard is passed over with one line, and the project's own row of the name stands.
- A row that differs from the project's: the managed one runs, ahead of every pack of the project.
- A row of the table `GOV_GUARD_PACKS` names: it runs where the managed table has none of its name, and never in place of one.

The join adds under a tenth of a millisecond to a call with no managed table, and under half of one with every guard held
(`tools/runtime/dispatch.js#readManagedRows`). One real call of each event ran under node with the table and without it, and answered the same.

**Read from the harness**, Claude Code at 2.1.319: the directories and the drop-in still stand, and the liveness spelling counts none. It folds two
hooks whose settings root and command are equal, and `onFailure` is no part of that key. The entry it keeps is the last one it lists,
which is probably the managed one, so on an opted-in machine a dispatcher that cannot start probably stops blocking under `closed`.
That order was read and not run: no managed file could be written here. The help page says it.

**Sentences of the spec that moved.** `run_fragment_merges` no longer resolves the settings path itself: `derive_settings_targets` does, since
DEPL-dShippedRelease-27. The rest of section 2's landed ground held at this pass's base. Each departure has its deviation record.

**Seen to miss.** Twelve breaks of `tools/settings-merge.py` and `tools/runtime/dispatch.js`, one at a time in a scratch copy, each failed an
assertion of `check_guard_arms`, and the unbroken copy passed. The two cases in `tools/govkit/selftest.py#check_merger_rerender` failed
with the two calls of `print_guard_state` taken out. The arm of the wiring suite was not run: its steps were driven by hand over a like fixture.

**Price.** `check_guard_arms` takes a few seconds, most of it the one arm that reads the real policy reader. `check_merger_rerender` gains one update.

`policy.py lists --write` also re-sorts `memory/project/legacy-homes.txt` and `memory/project/unnamed-keys.txt`, which this unit does not
stale, so both were left as they were.
