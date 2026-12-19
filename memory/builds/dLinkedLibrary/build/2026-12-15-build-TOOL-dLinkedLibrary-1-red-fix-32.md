# TOOL-dLinkedLibrary-1 red-fix 32 — help page commands fixed in 4ae2c1bb

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** help page commands
- **Red line:** docs: RUN help/tutorial/adopt-gov.md — the block of 2 command(s) exited 1: AttributeError: 'PurePosixPath' object has no attribute 'full_match'
- **Files:** tools/playbook/instruction_units.py
- **Commit:** 4ae2c1bbeae4154ad6d423658587027dd51a996e
- **Rerun:** `docs_leg.py --run` no longer reds the adopt-gov block (PINNED, at 4ae2c1bb); it still reds one `<prefix>` block of `help/annotations.md`, fixed in the next red-fix. The translated match agrees with `full_match` on nine probe cases under 3.15. The call path is PLAY-dOrderedCharter-3's and predates this run's base; it reds where `python` resolves 3.12, as on node a
- **Caused-by:** TOOL-dLinkedLibrary-1
