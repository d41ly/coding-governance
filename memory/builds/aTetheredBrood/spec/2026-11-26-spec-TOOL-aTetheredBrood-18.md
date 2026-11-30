# TOOL-aTetheredBrood-18 — the adopter's clean arm is silent of the owner half by construction, and a leak shape's blind verdict is re-read within its bound before it is judged

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-18-widen-11.md](../build/2026-11-26-build-TOOL-aTetheredBrood-18-widen-11.md) | widen | — |
| [2026-12-01-build-TOOL-aTetheredBrood-18-widen-21.md](../build/2026-12-01-build-TOOL-aTetheredBrood-18-widen-21.md) | widen | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-18-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-18-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-18-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-18-2-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-18-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-18-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The close ran this build's held suites directly at `43085f262`, and two of them read red on this
build's own code. This unit makes `process-monitor adopter selftest` and
`leak shapes (every leftover ends within its bound)` green by fixing the two arms, and moves no
behaviour that ships.

## 2. Scope (IN)

- **S1** — The clean fixture conf of `tools/process-monitor/adopt-process-monitor.test.sh` is built
  without the lines the hook reads as owner keys, so `test_clean_is_silent` grades the census half's silence alone.
  Observed by AC1 and AC2.
- **S2** — `tools/process-monitor/leak_shapes.py` gains `read_settled`: a member whose verdict is
  UNSURE because its environment could not be read is read again, at most `REREADS` times a tick
  apart, before `Fixture.check_verdicts` judges it. Observed by AC3 and AC4.
- **S3** — `check_rereads` runs three staged rows over `read_settled` on every `--check` and
  `--shape` run: a read that settles, a read that stays blind, and the settling read with its re-read
  taken out. Observed by AC3.
- **S4** — The module docstring's LIMITS paragraph says what is read again and what still reds.
  Observed by AC5.

## 3. Non-goals (OUT)

- Any shipped behaviour. `procmon-hook.js`, `owner.py`, `tether.py` and the template conf are not
  edited, and this repository's `.process-monitor.conf` keeps its owner keys.
- The owner half's own silence. The census selftest shows it: `test_hook_names_every_heartbeat_state`
  reads a young session silent, `test_hook_counts_and_silence` reads zeros silent, and
  `test_hook_undeclared_starts_nothing` reads a conf with no owner key silent after SessionStart
  (`tools/process-monitor/selftest.py#test_hook_names_every_heartbeat_state`,
  `tools/process-monitor/selftest.py#test_hook_counts_and_silence`,
  `tools/process-monitor/selftest.py#test_hook_undeclared_starts_nothing`).
- The safety cases, the truth cases and the oracle. `run_case` and the truth runners never call
  `check_verdicts`, and `read_verdicts` is not edited.
- The adopter suite's other fixtures. The flagged arm and the hung-census arm copy the repository's
  conf whole, and both are green today.
- Any other suite, and the inherited `resolve_python` drift rows, which read red at the base too.
- `help/process-cleanup.md`. No shipped behaviour moves, and the page names `leak_shapes.py --list`
  only.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-6` — the hook's undeclared rule: a conf with no
  `PROCMON_OWNER_` key keeps the owner half silent outside SessionStart. S1 relies on it.
- **consumes-from** `TOOL-aTetheredBrood-1` — the leak catalogue's `Fixture.check_verdicts` and its
  three callers, which S2 routes through the re-read.

## 4. Design

### Where the code was read

At `43085f262`, the commit the close ran. The blobs are `procmon-hook.js` `0e424408`,
`adopt-process-monitor.test.sh` `6fd2c535`, `leak_shapes.py` `2a0b5238`, `owner.py` `7f7f6182`,
`tether.py` `c3522a21` and this repository's `.process-monitor.conf` `fcc8391a`.

### Item 1: the clean fixture drops the owner keys

The clean fixture's conf is this repository's own conf with `PROCMON_ROOTS` rewritten
(`tools/process-monitor/adopt-process-monitor.test.sh@6fd2c535:370`). That conf declares four owner
keys, `PROCMON_OWNER_MODE="reap"` among them (`.process-monitor.conf@fcc8391a:84`). So the hook's owner
half runs in `test_clean_is_silent` (`tools/process-monitor/adopt-process-monitor.test.sh@6fd2c535:377`):

- With the session's keys scrubbed it prints `this session cannot be watched, it has no valid id or no git
  common dir` (`tools/process-monitor/procmon-hook.js@0e424408:261`).
- With them it registers the session against the fixture and starts a watcher there, then prints
  `no watcher for this session ... started again`. The suite was starting a watcher on every run.

The hook keeps the owner half silent outside SessionStart when no line matches `/^\s*PROCMON_OWNER_/m`
(`tools/process-monitor/procmon-hook.js@0e424408:255`). The fixture line gains one sed expression with
the same anchor:

```bash
sed -e "s|^PROCMON_ROOTS=.*|PROCMON_ROOTS=\"$_clean_w $_cleandir\"|" -e '/^[[:space:]]*PROCMON_OWNER_/d' \
  "$ROOT/.process-monitor.conf" > "$_cleandir/.process-monitor.conf"
```

The other arms on this fixture were read against the change:

| arm | event | with the keys dropped |
|---|---|---|
| `test_stamp_is_written_after_the_run` | PostToolUse | the stamp is written after the census, as before |
| `test_throttled_path_spawns_nothing` | PostToolUse | its worktree copies this conf and is throttled before either half |
| `test_session_start_ignores_the_throttle` | SessionStart | the undeclared line prints before the census's `could NOT run`, which the glob matches |
| `test_broken_monitor_names_the_failure` and `test_broken_monitor_fails_open` | PostToolUse | the owner half is silent, the census prints `could NOT run`, exit 0 |
| `test_throttle_suppresses_the_second_run` | PostToolUse | the first run starts no watcher, the second is throttled |

The arm count does not move, so `FLOOR_ASSERTIONS=42` stands.

Probe, run on node a on 2026-11-26 from a scratch directory: with the drop, the hook was silent both with
the session keys scrubbed and with a valid id, wrote its stamp, and made no `procmon` folder in the
fixture's git dir. Without the drop and with the keys scrubbed it printed the `cannot be watched` line.
The keyed red was not staged, because it starts a watcher.

### Item 2: a blind verdict is read again before it is judged

`Fixture.check_verdicts` judges every member from one `read_verdicts` call and reds on any verdict
other than the one wanted (`tools/process-monitor/leak_shapes.py#Fixture.check_verdicts`).
`read_verdicts` already reads again once when a whole SOURCE is blind
(`tools/process-monitor/leak_shapes.py#Fixture.read_verdicts`). A single member whose environment read
gets no answer is not a blind source. It reads `source` `unread`, skips rules 2 to 7 and answers UNSURE
`8a no reader's answer for its environment could be taken`
(`tools/process-monitor/owner.py@7f7f6182:872`, `tools/process-monitor/owner.py@7f7f6182:894`). That is
the verdict `nohup`, `bar-wall` and `bar-stopped` read when all 33 shapes of this host run together.
The watcher under test reads again every tick (`tools/process-monitor/tether.py#run_watch`), so one
unread tick ends nothing and the next one decides. The leg now does the same.

```python
# Two ticks: read_owner_conf refuses a conf whose grace plus two ticks is not under the bound, so two
# ticks a tick apart fit every bound it admits, and they are the slack the watcher itself has.
REREADS = 2


def read_settled(read, members, tick, turns=REREADS):
    """`read()`'s `(verdicts, identities)`, each member UNSURE for an unread environment read again,
    at most `turns` times, `tick` seconds apart. A member the later read lacks keeps its earlier answer."""
    verdicts, idents = read()
    for _turn in range(turns):
        pending = [p for p in members if verdicts.get(p, ("",))[0] == owner.UNSURE
                   and idents.get(p, {}).get("source") == "unread"]
        if not pending:
            break
        time.sleep(tick)
        again, more = read()
        for p in pending:
            if p in again:
                verdicts[p], idents[p] = again[p], more.get(p, {})
    return verdicts, idents
```

`check_verdicts` replaces its first line with
`verdicts, idents = read_settled(self.read_verdicts, members, tether.read_owner_conf(self.root)["tick"])`.
Nothing else in it moves, so a member still UNSURE after the re-reads reds with the same message as
before. Its three callers in `run_shape` and `run_row_end` are unchanged.

What is matched is the identity's `source`, never the reason text. A member UNSURE for any other rule is
judged on its first read, as today. A member the oracle still holds but a re-read no longer lists keeps
its UNSURE answer and reds. That follows the build's rule that an unsure reading is reported, never
passed.

Within the shape's own bound: the fixture conf is the template's, with tick 20 and bound 120 (DERIVED
from `process-monitor.template.conf`).
Two re-reads add at most 40 s (DERIVED, `REREADS` times the conf's tick),
and the post-end check starts 4 s after the end (PINNED, the `SETTLE_S` literal of `leak_shapes.py`),
so the re-reads finish before the survivor loop's bound. No row of `SHAPES` declares a
bound of its own, measured on node a on 2026-11-26. The watcher keeps ticking during the sleep, so the
survivor loop that follows waits that much less.
A row pays the 40 s (DERIVED, as above) only when a member is unread.

### The staged rows

`check_rereads` is the pure arm, shaped like `check_refusals`: one printed line per row and a list of
`(row, red)`. It drives `read_settled` over a stub read that records when it was called, with a
`0.05` s tick:

| row | the stub's reads | turns | wanted | reads |
|---|---|---|---|---|
| `settles` | UNSURE unread, then LEFTOVER windows | `REREADS` | LEFTOVER | 2 |
| `stays-blind` | UNSURE unread on every read | `REREADS` | UNSURE | `1 + REREADS` |
| `break` | UNSURE unread, then LEFTOVER windows | 0 | UNSURE | 1 |

Each row also wants every gap between reads at least one tick. A row prints
`reread <row>\tok: <verdict> after <n> read(s)` or `reread <row>\tRED: <what it read>`. `main` adds
`reds += [red for _row, red in check_rereads() if red]` beside the `check_refusals` line, under the same
`if args.check or args.shape` (`tools/process-monitor/leak_shapes.py@2a0b5238:1647`).

`break` shows that the stub decides only through the re-read. Taking the loop out of `read_settled`, or
setting `REREADS` to 0, turns `settles` red and leaves `break` green. `stays-blind` shows that the
re-read is bounded and still reds.

A prototype of `read_settled` and the three rows, run on node a on 2026-11-26, printed
`settles LEFTOVER 2`, `stays-blind UNSURE 3` and `break UNSURE 1`, with every gap at least the tick.

### The docstring

LIMITS (`tools/process-monitor/leak_shapes.py@2a0b5238:37`) gains one sentence after its blind-twice
sentence: a member whose environment no reader could take is read again, twice a tick apart, before its
verdict is judged, and one still unread reds.

### What the arms do not check

- That the census half's output is the real census of a busy machine. The fixture's roots name an empty
  directory, as before.
- That `read_settled` meets the shape's bound when a row declares its own. None does.
- Whether a member is unread because of load or for good. Both read the same, and only the count of
  re-reads separates them.
- `check_rereads` grades `read_settled` alone. The wiring into `check_verdicts` is graded by AC4, and
  the leg's live rows grade it only when a read happens to be unread.

### Files touched (estimate)

- `tools/process-monitor/adopt-process-monitor.test.sh`
- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write` for the two new functions

### Alternatives rejected

- **Dropping the owner keys from this repository's conf**: that turns the cleanup off for every
  session here.
- **Scrubbing the session's keys in the clean arm**: the owner half then prints `cannot be watched`.
- **One re-read helper shared with `read_verdicts` and `scan_dry_run`**: those two read again on a
  blind source and are read by the safety cases, which the brief keeps untouched.
- **Reporting a still-unread member as not exercised, as a blind source is**: the brief asks that a read
  that stays blind still reds.

## 5. Acceptance criteria

The first two criteria build the clean fixture with the suite's own line, extracted, and run the shipped
hook over it:

```bash
F=$(mktemp -d); git -C "$F" init -q; ROOT=$PWD; _cleandir=$F; _clean_w=$(cd "$F" && { pwd -W 2>/dev/null || pwd; })
eval "$(grep -A1 '^sed .*PROCMON_ROOTS=' tools/process-monitor/adopt-process-monitor.test.sh | head -2)"
hook() { rm -f "$F/.git/procmon-stamp"; printf '%s' "$1" | CLAUDE_PROJECT_DIR="$F" node tools/process-monitor/procmon-hook.js 2>&1; }
```

- **AC1** — When `( unset CLAUDE_CODE_SESSION_ID; hook '{"hook_event_name":"PostToolUse"}' )` runs,
  it prints nothing, and `grep -cE '^[[:space:]]*PROCMON_OWNER_' "$F/.process-monitor.conf"` prints 0.
  Red when: the fixture line keeps the owner keys, and the hook prints
  `this session cannot be watched, it has no valid id or no git common dir`. That is the seen-red.
- **AC2** — When `hook '{"hook_event_name":"PostToolUse","session_id":"probe18session"}'` runs, it
  prints nothing, `$F/.git/procmon-stamp` exists, and `$F/.git/procmon` does not.
  Red when: the fixture line keeps the owner keys, and the hook registers the id, prints
  `no watcher for this session`, and makes `$F/.git/procmon`. This break is not staged, because it
  starts a watcher; AC1 stages the same line's red.
- **AC3** — When
  `python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import leak_shapes; print(leak_shapes.check_rereads())"`
  runs, it prints three `reread` lines, `settles` ok after 2 reads, `stays-blind` ok as UNSURE after 3,
  and `break` ok as UNSURE after 1, then a list with no red.
  Red when: `REREADS` is set to 0, and the `settles` line prints `RED` reading UNSURE after 1 read.
  figure: DERIVED, the read counts are `2`, `1 + REREADS` and `1`.
- **AC4** — When the probe below drives `Fixture.check_verdicts` over a stub read that is unread once
  and LEFTOVER after, it prints `judged ok`.
  Red when: `check_verdicts` reads once, as at `43085f262`, and the probe prints
  `RowRed: expected LEFTOVER, and read 7 sleep UNSURE (8a probe)`. That is the seen-red, observed at
  `43085f262` on node a on 2026-11-26.
  cost: one tick of the template conf, 20 s (DERIVED).

  ```bash
  python - <<'EOF'
  import os, shutil, sys, tempfile
  sys.path.insert(0, "tools/process-monitor")
  import leak_shapes as L
  fix = L.Fixture.__new__(L.Fixture)
  fix.root, fix.print_line = tempfile.mkdtemp(), print
  shutil.copy("tools/process-monitor/process-monitor.template.conf", os.path.join(fix.root, ".process-monitor.conf"))
  reads = iter([("UNSURE", "unread")])
  def read_verdicts():
      v, s = next(reads, ("LEFTOVER", "windows"))
      return {7: (v, None, "8a probe")}, {7: {"source": s}}
  fix.read_verdicts = read_verdicts
  try:
      fix.check_verdicts("LEFTOVER", {7: (1, "sleep")}); print("judged ok")
  except L.RowRed as exc:
      print("RowRed:", exc)
  EOF
  ```

- **AC5** — When `grep -n 'read again, twice a tick apart' tools/process-monitor/leak_shapes.py` runs,
  it prints one line inside the module docstring.
  Red when: the LIMITS paragraph is left as it stands, and the grep prints nothing.

## 6. Gates

The two suites are held, so the main loop runs them directly at the close, over the whole tree on node a.

`process-monitor adopter selftest` · `leak shapes (every leftover ends within its bound)` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/adopt-process-monitor.test.sh · covers AC1 AC2 · `test_clean_is_silent` reds at `43085f262` in every environment, with or without the session keys · none
New arm: tools/process-monitor/leak_shapes.py · covers AC3 · the `reread` rows over a copy whose `REREADS` is 0, where `settles` prints RED · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "re-read a verdict that is unsure for an unread environment a tick apart before judging a leak shape"`
  ranked generic readers only, none in the process-monitor kit. No existing seam fits beyond the two this
  unit extends: `Fixture.check_verdicts`, which keeps its judgement and gains the re-read through
  `read_settled` over its own `read_verdicts`, and the `check_refusals` row shape that `check_rereads`
  copies. Item 1 reuses the hook's undeclared-keys rule and mints nothing.
- Recall terms used: `re-read verdict UNSURE unread environment tick grace bound check_verdicts read_verdicts leak shape blind owner half`
