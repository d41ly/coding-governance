# Brief: one probe for each gate this build adds or changes, half a

**Serves:** research DEPL-dShippedRelease-1
**Caused-by:** DEPL-dShippedRelease-1

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. Before the closing bar the main loop sees each new arm of the build RED on its staged break and GREEN once restored, and records it.

## The brief

### Goal

DESIGN PROBES: for each leg of the list below, one break of the product code or data that the arm of this build should catch, and the cheapest command that reads that arm alone. The main loop runs them in a scratch clone and records each reading. You design and you may try a probe, and you record nothing.

### Items

1. **The legs.** `integrations adapters` · `ci import registration` · `tracker mirror selftest` · `integrations release` · `compose-systemd engine fixtures` · `emitted ci pins` · `emitted ci self-test` · `kit conformance` · `kit wiring (every descriptor's check)` · `currency (releases behind gov)` · `playbook set check` · `kit version (one check)` · `improve selftest` · `deploy items` · `install-from census` · `offer selftest` · `kit walk selftest` · `deploy items selftest` · `mint descriptors` · `playbook render selftest` · `govkit selftest` · `run-gates adopter e2e` · `loop definition` · `loop definition fixtures` · `spec-tokens self-test` · `push-main self-test` · `runtime waits fixtures`. Their commands are in `tools/gate-legs.json`, and the `New arm:` lines of this build's specs say what each arm covers and its failing case: `grep -h "New arm:" memory/builds/dShippedRelease/spec/*.md`. The acceptance ledgers and the `fix-round1` records under the build's `build/` folder often name the break a builder staged.
2. **One row a leg**, in the file `D:/tmp/claude/s/054813999087/scratchpad/probes-a.json`: a JSON list of objects with `leg`, `unit` (the unit whose arm it is), `edits` (a list of `[path, old text, new text]`, the old text standing exactly once in that file), `argv` (a list; its first word is `python`, `bash` or `node`), `seconds` (what it took you or your estimate), `red` (a word or phrase of the line that says the arm failed) and `break` (the break in one line of plain prose, with no backtick and no figure).
3. **The cheapest reading.** One case, plant or function, never a whole suite. A Python arm behind no switch is read by a `-c` program that imports the module and calls the one function. A shell arm is cut out of its suite into a program of your own beside the probes file, with the setup it needs, and `argv` runs that. Aim at two minutes a probe and say where one needs more.
4. **A break that proves the arm.** Take out the behaviour the arm guards, and leave the arm as it stands. An edit that breaks the program's syntax, its import or its setup proves nothing.
5. **Try each probe that takes under a minute**, in a scratch clone of this tree under `%TEMP%/pra`: green before the edit, red with it, green after. Say in the row, as `tried`, true or false. Where an arm does not go red, say so in your return: that is a finding, and the most useful thing you can bring.

### Acceptance

- The file parses, holds one row for each leg of the list or names the leg with `edits` empty and `break` saying why no probe reads it.
- Each `old text` stands exactly once in its file at HEAD.

### Gates

None. Run no bar, no gate leg as the manifest spells it and no whole suite.

### Non-goals

- No edit in this tree, no record, no commit, and no judgment on a unit.
- The legs `ci import fixtures` and `platform matrix`, which the main loop has already seen red.

### Limitations

- The slow suites wait for the owner's own words. Cut an arm out of one, and never start one.
- Write only under `D:/tmp/claude/s/054813999087/scratchpad`, and clones under `%TEMP%/pra`. Remove the clones before you return.
- Never write this machine's managed settings, under `C:\Program Files\ClaudeCode` or `C:\ProgramData\ClaudeCode`, and never start the process watcher of `tools/process-monitor`.
- `python`'s own `bash` is WSL's on this node; Git Bash is `C:/Program Files/Git/bin/bash.exe`.
- Never `git stash`. Never kill a process you did not start.
