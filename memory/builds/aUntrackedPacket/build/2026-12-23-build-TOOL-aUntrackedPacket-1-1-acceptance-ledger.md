# TOOL-aUntrackedPacket-1 — acceptance ledger

**Serves:** log TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

No self-test suite ran. Each observation is a pass-time probe on 2026-12-23, node a, by the builder of 36c4a2ea80
unless a line names another reader. "The clone" is a scratch clone of the unit's commit. The fix pass is 3b77bbfd9b,
and it repeated the re-pin observations over its own code. No live re-pin ran in this repository.

**Evidences:** TOOL-aUntrackedPacket-1
- AC1 — `grep -E '^- (instrument|repinned)'` — the pins file and dTrueNorth's packet at 2199c446 gave the same set of
  lines.
- AC2 — `packet.py --check dTotalRecall` — run twice in the clone: the packet was written, the added line was gone after
  the second run, and both runs printed the same stdout. The Pins field held the pins and records of the pins file.
- AC3 — `git ls-files 'memory/builds/*/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md'` — it printed nothing.
  `git add` of a packet that `--write dTrueNorth` made exited 1, the porcelain status did not list it, and the grep over
  memory/project printed nothing.
- AC4 — `python tools/chain-packet.py --parity dTrueNorth` — it printed `identical`. The two `--check` runs printed the
  same stdout with an empty door stderr, and both exited 1 on the two stale pins alone. The fix pass repeated it.
- AC5 — `open.py --check` — with `open.py --summary`, in the clone with no packet: no traceback, no packet written, and
  every finding is among those of base's repaired probe.
- AC6 — `python tools/check-spec-tokens.py` — run by the main loop in the clone. The join line read
  `2 live chain run(s) · 2 packet(s) checked`, and the two hits named the `RUN.md` of dTotalRecall and dWellOiledMachine,
  on the pin arm. With the `[[build]]` rows deleted it printed the `REFUSING` line naming the registry and exited 1.
- AC7 — `deviations.py --report dTotalRecall` — it printed the report and its closing line with no prompt, and exited 1
  on the findings that line counts.
- AC8 — `packet.py --repin schedule.py` — after a comment-only commit in the clone: verdict `same`, exit 0, one record,
  the pin at HEAD's blob, and no worktree left. The fix pass repeated it with no `--reason`.
- AC9 — `packet.py --repin schedule.py` — after a changed table word: exit 1 naming the differing stdout line, with the
  pins file unmoved. With `--reason` it exited 0 and recorded the verdict, the line and the reason. The fix pass also
  dropped an ask in `read_asks` of bare-ids.py: verdict `different`, exit 1, pin unmoved.
- AC10 — `COMPARE_SECONDS` — set to 1 in a probe over the clone: `unmeasured`, exit 1, the pins file unmoved, and no
  child alive.
- AC11 — `packet.py --fixture --plant repin-same` — it exited 0, and `repin-different` and `repin-unmeasured` exited 1,
  each printing its verdict.
- AC12 — `derive_caller` — both greps printed nothing, and `--reason ""` was refused.
- AC13 — `python tools/run-gates/leg_factory.py --check` — it exited 0, the grep over tools printed nothing, and the
  registry prose names `memory/project/chain.toml` and the pins file.
