# TOOL-aProppedDoor-7 — acceptance ledger

**Serves:** log TOOL-aProppedDoor-7
**Caused-by:** TOOL-aProppedDoor-7

The gov-builder pass made each observation on node a, 2026-12-26, by direct runs of the verb's own fixture in a scratch clone of base
`c236f0d08a`. No gate and no self-test suite was run. "Before" is the change with one break staged in the clone's copy of `run.py`. OWED:
AC5, which takes the live build lease, by the main loop after the merge; and the gates of the spec's section 7 at the close.

**Evidences:** TOOL-aProppedDoor-7

- AC1 — `python tools/runtime/run.py --fixture --plant session-drives` — before, with the line taken from the host decision alone: the tick
  printed `supervisor — fx · not started: run.host requesting-node not registered` and the verb then `run — fx · supervisor · epoch 1`.
  After: one line, `run — fx · this session drives · not started: run.host requesting-node not registered · next: python <path>/next.py fx`,
  and `next —` last.
- AC2 — `python tools/runtime/run.py --fixture --plant start` — before, with `live` read as no start and the liveness read of deviation 2
  taken out: the second run printed `run — fx · this session drives · live`. After: both runs print the supervisor line. With `live` alone
  misread, this plant stays green and the AC3 case goes red.
- AC3 — `python tools/runtime/run.py --fixture --plant session-drives` — before, with a test for the bare word: `supervisor` for the
  liveness line, for the timed out line and for `not started`. After: `unknown`, `unknown`, `session`, `session`, and `supervisor` for
  `started`, `live` and `starting elsewhere`.
- AC4 — `python tools/runtime/run.py --fixture --plant session-drives` — before, with the marker left out: `--host-act` refused with
  `no marker fx.hosted names an epoch` and no `next.py`, and the later tick started a supervisor. After: exit 2 naming `next.py`, no act
  file, the tick prints `hosted in session` and starts none, and the second verb prints the supervisor line.
- AC6 — `grep -c 'this session drives' help/runtime.md` — before: 0, with the paragraph that opened "The line `run — <slug> · supervisor ·
  epoch <n>` says who drives the build, not that its supervisor started". After: 4, and that paragraph is gone.

The case beside them, a tick refused over a live supervisor, printed `this session drives` with the liveness read taken out, and prints the
supervisor line with it.

The main loop ran the last criterion after the merge, 2026-12-26 on node a.

**Evidences:** TOOL-aProppedDoor-7

- AC5 — `python tools/runtime/run.py aProppedDoor` — one `run —` line, reading `this session drives · not started: run.host requesting-node not
  registered` and ending in the `next.py` command, exit 0, and the marker holds `driver session`. The same command printed
  `supervisor · epoch 1` on this node when the build opened.

## Round 1's repairs

The gov-builder pass that repaired items 4 and 15 of `memory/builds/aProppedDoor/reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md`
made these observations on node a, 2026-12-26, by direct runs over base `2a3815de61`. No gate, suite or bar was run. The repair departs from
section 3 of the spec, which `2026-12-26-build-TOOL-aProppedDoor-7-deviation-28.md` records.

- Item 4 — `python tools/runtime/run.py --fixture --plant skill-answers`, the plant this repair adds. It reads the answers out of the source of
  `run_build`: `refused`, `supervisor`, `this session drives`, `driver not known` and `hosted in session`. RED over the two Skills as the base holds
  them, handed in by `GOV_SKILL_HOME`: `/build` lacked all but `hosted in session`, and `/unattended` lacked every one. GREEN over the two
  repaired and rendered Skills. RED again over a copy of those with `driver not known` taken out of the unattended Skill, naming that answer. With
  a Skill home that holds neither, it prints `so nothing was compared` and passes.
- Item 4, the size row — the unattended Skill renders to 11627 bytes against its row of 11629 (PINNED). What paid for the five answers is
  the list of each hold code's cause and release condition, both of which the `hold ·` line itself prints, and three phrases that repeated a heading or an order.
- Item 15 — `grep -c 'attended mode, with' help/runtime.md` — 1 before and 0 after, and the docstring of `run.py` no longer says that the hosted path
  runs the attended mode. Each now gives `mode: 'unattended'` for a build with a run, and the attended mode for a build with none only. No check
  can judge that sentence, so its tell went into the class `memory/gotchas/restated-rule-drops-its-other-arms.md`.
