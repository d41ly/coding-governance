# DEPL-dShippedRelease-8 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-8
**Caused-by:** DEPL-dShippedRelease-8

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case of
`ci_emit.py` was run alone by `--case`, and where a criterion names a leg's own command the same function was called by
`python -c`, which stands in for the leg and does not replace it.

**Evidences:** DEPL-dShippedRelease-8
- AC1 — `python ci_emit.py check --workflow .github/workflows/remote-ci.yml` — exit 0, with a count above zero for the template,
  the workflow, the `uses:` lines and the rows. OWED: the leg `emitted ci pins`.
- AC2 — `python ci_emit.py --fixture --case pins` — `uses: actions/checkout@v6` planted in the template exits 1, and the line names
  the file and the line. A quoted key, a flow mapping, a local path and a comment of two words exit 1 too.
- AC3 — `python ci_emit.py --fixture --case pins` — a row's `tag` moved alone exits 1 at the `uses:` line of the workflow the run
  was given, and a sha with no `#` comment in the template exits 1. The first is read with `--workflow`, by deviation.
- AC4 — `python ci_emit.py --fixture --case permissions` — `contents: write`, no top-level block and `write-all` each exit 1 naming
  the file, and so do `read-all`, an empty block and a `write` of the job's own.
- AC5 — `python ci_emit.py --fixture --case pins` — a `uses:` at another sha in a workflow exits 1 naming that line, and a copy of
  gov's own workflow planted so by hand did the same.
- AC6 — `python ci_emit.py --fixture --case render` — the project that holds `[gate_runner.ci]` gains `gov-bar.yml`, its first line
  `# gov:ci-emit` and its `uses:` lines equal to the rows, and a second run changes no byte, over CRLF too. Without the table it
  prints `not declared` and writes nothing. `--case refusals` keeps the bytes of a file with no marker, with the marker on a later
  line and with a longer first line, and refuses a folder, a link and a link above it, each exit 2.
- AC7 — `python ci_emit.py --fixture --case rows` — a row of `action-pins.toml` no file uses exits 1 naming it, beside a `--workflow`. Without one
  the run says `row use — not graded · no --workflow` and exits 0, by deviation.
- AC8 — `python ci_emit.py --fixture --case malformed` — a `sha` of 39 hex digits and a repeated `name` each exit 2 naming the row,
  and so do an empty tag, a name that is no action, a token nothing fills and a template with no marker.
- AC9 — `grep -n 'action-pins.toml' .github/workflows/remote-ci.yml` — it prints the two amended places of the header, and the
  count of `one permanent gate grades` is `0`.
- AC10 — `grep -n 'emitted-ci.md' help/README.md` — it prints the page's row. The docs leg's own function finds no stale anchor.
- AC11 — `python tools/check-kit-placeholders.py --list` — the `integrations` row names `ci_emit.py` as the adopter and no missing
  token. The program of this pass's base, asked the same, resolves no adopter for a like kit. OWED: the three new arms of the suite.

**Seen to miss.** Each guard of `ci_emit.py` was taken out alone in a scratch copy of the folder: the comment unread, the sha
unread, a short sha taken, a flow mapping unread, `write` taken, the top-level block unread, a block spelled on one line taken, the
row use unread and always read, an empty population taken, a name on two rows taken, an unknown token let through, a render that
always writes, a table that is not there read as one, the marker taken anywhere, links followed, and a value matched by its start.
The case that covers it missed every time, and the unbroken copy held.

**A value that is more than text.** `--case values` gives the branch and the prefix a quote of each kind, a line break inside and at
the end, a colon, a comment sign, an expression of the runner's, a command substitution of each kind, a semicolon, a pattern, a
leading dash and a path that climbs. Each is refused, exit 2, and the file keeps its bytes.

**An install, driven.** `govkit.py apply` installed the kit and all it requires from a scratch clone holding this change into two
scratch projects. The one that asked for nothing reads `ci-not-declared` and its render `stopped at an accepted outcome`. The one
that declared the table reads `ci-rendered`, holds the workflow, and its receipt carries the row. The other kits of that selection
waited for answers the scratch projects did not hold, so neither run ended at exit 0.

**The pins.** `git ls-remote`, with no credential, answers each of the three tags with the sha of its row.

**The repair of DEPL-dShippedRelease-24.** `check_guards` in `tools/check-wiring.sh` reads the verb's lines from a file. The leg's own
scan finds no undeclared site. The function was driven before and after over a stub that prints the four kinds of line and one of
none, at an exit of 0, 1 and 2: the output is equal byte for byte. With no file to be had it counts `UNWIRED`.

**Not driven.** The job on a runner: nothing was pushed. A YAML parser over the rendered file, since none is installed here. The
regenerate step of an `update`. A file link on a host that makes none for its user.
