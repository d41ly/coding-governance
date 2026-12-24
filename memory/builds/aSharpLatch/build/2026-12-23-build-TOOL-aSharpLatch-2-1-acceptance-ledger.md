# TOOL-aSharpLatch-2 — acceptance ledger

**Serves:** log TOOL-aSharpLatch-2
**Caused-by:** TOOL-aSharpLatch-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time probe on 2026-12-23, node a. The process probes ran on a clone in the scratchpad that held the
edited `tools/roles/handoff.py`, so no stray prompt was left here. One deviation is recorded beside this file.

**Evidences:** TOOL-aSharpLatch-2
- AC1 — `handoff.py render` — two prompt writer renders started together exited 0 and printed two paths, `-2-3-` and
  `-2-4-`. Each file holds its own question alone, and `check` passed each. The red state was not run again in this
  pass: section 4 of the spec records six renders that printed one path.
- AC2 — `check_framing_arm` — the rows `rival-name` pass for `render` and for `frame`. With `w` in place of `x` at one
  caller, that caller's row alone reds. With the notes printed before the open, both red.
- AC3 — `handoff.py render --out` — the second run exited 0 and the file holds the second question alone. `--stdout`
  exited 0 and left the folder as it was. With `x` for every mode the row `out-overwrites` reds on its second run.
- AC4 — `handoff.py render` — with an `--input spec=` that names no file it exited 1, printed no path and left the
  folder as it was. Red state not staged.
- seen-red — `roles render selftest` — red `da19299f3a` — green `da19299f3a` — `w` in place of `x` at `main`, then at `print_framed_spawn`
- seen-red — `roles render selftest` — red `da19299f3a` — green `da19299f3a` — the letter-case flag cut from `derive_prompt_name`, then `x` for every mode

**The arm.** `check_framing_arm` alone, in process, with the policy reader stubbed as the self-test stubs it: 35
assertions, none failed (PINNED 2026-12-23). The row `rival-case` reds with the letter-case flag of
`derive_prompt_name` cut, on any platform since the closing review's fix, and with its listing put back to a `glob` that
minds the letter case, as on Linux and macOS. That second break was staged on Windows by `case_sensitive=True`.

What this does not check: that the two processes of AC1 met at the open, since they may have missed each other by a
moment; the planted rival of AC2 is what holds that case. The whole self-test of `tools/roles/render_agents.py` is owed
to the close, and so is the RED-first observation of its new rows there.
