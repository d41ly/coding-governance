# Scout question — aFullMint: does the house already hold what the two units added?

**Serves:** research KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2

The two units are built, at 3bab58dde9. The specs' reuse audits rest on searches by hand, because the house index did not answer in time for their writers. Read the index and say, for each question, which
existing seam the unit should have extended, or that none fits, with the evidence.

1. Is there a function that reads a git diff and says whether it moved version markers (`gov:kit <id>@<n>`) alone, or that masks a version number for a compare? The unit added `check_version_only_diff` in `skills/session-kickoff/manifest-check.sh`, a kit that is installed by copy.
2. Is there a function that finds the commit which introduced a recorded value, by the value and not by date? Check 5 of the same file now does this with `git log -S`.
3. Is there a function that takes a snapshot of files' bytes and compares them after a write, or that repeats a step until nothing is owed? The unit added `read_measured_bytes`, `write_next_version` and `derive_measured_paths` in `tools/govkit/govkit.py`, and a loop in `cmd_mint`.

Record the commit the index was built at. The record goes to `memory/builds/aFullMint/build/`, written by the main loop from your return.
