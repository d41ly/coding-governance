# DEPL-dShippedRelease-72 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-72
**Caused-by:** DEPL-dShippedRelease-72

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones, landed by this
tree's own lander with `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-72
- AC1 — `admission-exits` — `admit` stubbed beside the lander to exit 1, 2 and 7: `--land` and the attended landing each
  exit 1 naming the exit, record `refused` and leave the remote's tip where it was. An exit 4 is `unreachable`, exit 3
  under `--land` and 2 attended. Every one of them leaves the ticket `--prepare` took. An exit 0 lands.
- AC2 — `admission-refused` — under a committed `landing.order = "nonsense"` `admit` exits 2 naming the key, and the real
  lander over it exits 1 with nothing pushed. `admission-unanswered` — the remote gone before the queue's read, before the
  leases' and before the tip's: `admit` exits 4 each time, over a build it admits while the remote answers.
- AC3 — `admission-exits` — the stub at exit 3: the lander records `held` and gives the ticket back, its own exit 5.

The function `check_queue_admission`, cut from the lander before this unit and run over a stub, answers "go on" for an
`admit` exit of 1, 2 and 4 alike. Every other landing and queue plant was run beside these, and each holds.

**The arm.** The `New arm:` line is written: row 98 of `tools/push-main.test.sh`, which runs `admission-exits`. Its RED and
its green are OWED to the close, the staged break being every exit but 3 read as `no landing turn`. The two plants of AC2
run in `deploy_items.py --selftest`, owed there too.

## The fix pass

It repaired DEPL-dShippedRelease-150 and gave the no-python stop its case. Each line was seen the same way.

- `class-attended` — an attended landing over a default bar records `landed-gated` with the hook's run id, a commit made
  on the branch inside the push included. In a scratch clone it reads MISSED with `LAND_TRIED` not set after the push,
  and again with `LAND_SHA` not set before it.
- `admission-no-python` — with no launcher that runs, `--land` and the attended landing each exit 1, record `refused` and
  leave the remote's tip where it was. With the stop read as `no landing turn` it reads MISSED. A later stage refuses
  there too, the fence read under `--land` and gov first on the attended landing, so the line it looks for names the queue.
- An allow and a bar file left by an earlier push, naming the very commit pushed next, are not read as that push's own.

Rows 99 and 100 of `tools/push-main.test.sh` run the two plants. Their RED and their green in that suite are OWED to the
close, as is `deploy_items.py --selftest`.
