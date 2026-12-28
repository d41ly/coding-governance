# aSparedStart — the acceptance ledger of its three units

**Serves:** log TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Made-by:** lease-aSparedStart
**Caused-by:** TOOL-aSparedStart-1

Each line is the main loop's own observation over 6478ca4761, unless it says otherwise. No held suite ran whole and no full bar
had run when this was written: the arms were run alone, extracted from their suites over a copy of the kits. The suites
`annotations-read self-test`, `settings-merge selftest`, `runtime selftest`, `process-monitor census selftest` and
`process-monitor adopter selftest` are owed on the owner's typed opt-in.

**Evidences:** TOOL-aSparedStart-1
- AC1 — `env -u GOV_ACT <probe>` — the `refusing` and `failing` lines read code 0 and ran false, with `GOV_ACT` unset and empty.
- AC2 — `GOV_ACT=act-000000000000 <probe>` — both lines read code 2 and ran true, and so did `no field` in all three runs.
- AC3 — `shipped: code 0 · ran false` — printed with `GOV_ACT` unset, and code 2 with it set, over the rendered breaker row.
- AC4 — `python tools/settings-merge.py --resolve-pack <copy>` — each of the four malformed copies exits 2 and names
  `field needs-env`; the shipped fragment prints `needs-env=GOV_ACT`.
- AC5 — `git diff --numstat 7bc5c93d -- .claude/hook-packs.json tools/runtime/breaker-gate.fragment.json` — one line added and
  none removed in each, `.claude/settings.json` unmoved, and `--check` exits 0.
- AC6 — `grep -c "needs-env" help/runtime.md tools/runtime/points.toml tools/runtime/dispatch.js tools/settings-merge.py` — 3, 1,
  2 and 17, and the three passages are on the page.
- seen-red — `settings-merge selftest` — red `98a866fda5` — green `98a866fda5` — the shape check of the field taken out of check_pack_fields
- seen-red — `runtime selftest` — red `8cee06d42f` — green `8cee06d42f` — the plant wrong-env, a fragment naming a variable nothing sets

The seven cases of `tools/runtime/dispatch.test.sh`, which no leg runs, passed over 98a866fda5, and four of them failed with the
skip line taken out of the dispatcher.

**Evidences:** TOOL-aSparedStart-2
- AC1 — `git pack-refs --all` — the four AC1 arms pass, and all four fail over 7bc5c93dee. A probe of mine that counts each
  policy read saw the same.
- AC2 — `git symbolic-ref refs/remotes/origin/HEAD` — the AC2 arms pass, and fail with the target rule and with the packed read
  taken out.
- AC3 — `SIGKILL` — the count file holds one line after two calls and the second is silent; over 7bc5c93dee it holds two. That a
  held call starts no process is the builder's observation, with a preload that logs each `spawnSync`.
- AC4 — `started` — a call past the hold, one with the item an hour ahead and one after a landed commit each read again, and one
  200000 ms in does not.
- AC5 — `GOV_DEFAULT_BRANCH=main~1` — nothing is kept there or under a symbolic main, and each throw taken out turns its arm red.
- AC6 — `grep -n 'five minutes' help/annotations.md` — one line, in the "What it keeps" item.
- AC7 — `cmp` — equal over the four payloads in a `pushed-at-read` and a `voluntary` fixture.
- seen-red — `annotations-read self-test` — red `f7c9f9dfbd` — green `f7c9f9dfbd` — the hook of 7bc5c93dee, and hooks with the target rule, the packed read and each throw taken out
- seen-red — `annotations-read self-test` — red `656444ea77` — green `656444ea77` — the hook of f15208ab3f, which has neither repair of the review's round 1
- seen-red — `annotations-read self-test` — red `63e263ceca` — green `63e263ceca` — the hook of 9d68ba7d95, whose removal looks at no content

One of the builder's runs of the kept-answer arms had three silent calls that should have pushed, and one of mine had one. Every
rerun was green. The hook's 4000 ms bound on a lookup, on a loaded machine, would explain both, and that is not proven.

**Evidences:** TOOL-aSparedStart-3
- AC1 — `node tools/process-monitor/procmon-hook.js` — exit 0 in 9296 ms on a loaded machine and in 8194 ms on a quieter one, one
  start of the `reap.py` stub, the line naming a bound under 8 s (PINNED 2026-12-28), and the stamp left.
- AC2 — `PostToolUse` — the second call prints nothing and the stub's mark count stays 1.
- AC3 — `tether.py` — exit 0 in 8115 ms, both lines as stated, no mark of `reap.py`, and a second call starts nothing.
- AC4 — `SessionStart` — ended in 28119 ms, and its line names 27.9 s (PINNED 2026-12-28).
- AC5 — `readBudgetMs(false)` — 10000, and `readBudgetMs(true)` 30000. The two broken fragments are the new arm's cases.
- AC6 — `ORPHAN x` — the output equals that of the hook of 7bc5c93dee, and so does the empty one.
- AC7 — `grep -n "could NOT run" help/process-cleanup.md` — the new row of the table, and the README's bullet beside it.
- seen-red — `process-monitor census selftest` — red `af0b0f0b14` — green `af0b0f0b14` — the hook of 7bc5c93dee beside the sleeping stubs
- seen-red — `process-monitor adopter selftest` — red `af0b0f0b14` — green `af0b0f0b14` — the hook of 7bc5c93dee beside a census that hangs, which returned after 91 s (PINNED 2026-12-27)
