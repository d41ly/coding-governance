# TOOL-aBatchedPacket-4 deviation 1 — AC7's second caller reads a console on win32, since Python takes the NUL device for a terminal

**Serves:** deviation TOOL-aBatchedPacket-4

- **Departs from:** TOOL-aBatchedPacket-4@rev-1 [AC7]
- **Hand-off:** spec-to-code
- **Before:** AC7's second run, `env -u CLAUDECODE -u AI_AGENT python tools/chain-packet.py --repin deviations.py </dev/null`, prints the refusal naming `no terminal on stdin` and exits 1.
- **After:** on win32 that run prints the refusal naming `the owner's confirmation was not typed` and exits 1, as the instrument run directly does under the same redirect; the refusal naming `no terminal on stdin` is observed with stdin an empty pipe in place of the NUL redirect. No product byte differs: the door installs nothing on the owner check.
- **Cause:** builder discovery
- **Reason:** under Git Bash on Windows `</dev/null` opens NUL, and Python's `sys.stdin.isatty()` answers True on it, so `derive_caller` takes the console branch and `read_confirmation` meets EOF. The door and the instrument answer alike, which is what AC7 grades (the door neither stubs nor reroutes stdin); only the redirect the criterion spells cannot reach the no-terminal branch on this platform.
- **Evidence:** in a scratch clone at a7dca2da05 with this unit's two files, the chain run live with dTotalRecall and dLinkedLibrary HELD: `python -c 'import sys;print(sys.stdin.isatty())' </dev/null` printed True; the door and the instrument under `</dev/null` each printed the confirmation prompt and then the not-typed refusal, exit 1; the door on an empty pipe printed the `no terminal on stdin` refusal, exit 1; no `chain-packet:` line on stderr in any run, and `git status --porcelain` unchanged. (DERIVED from the builder's probe, node a, 2026-12-21)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aBatchedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBatchedPacket-4
- **Made-by:** owner
- **Origin:** written
