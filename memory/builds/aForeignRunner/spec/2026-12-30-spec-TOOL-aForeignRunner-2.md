# TOOL-aForeignRunner-2 — the wiring check forks alike on every machine

**Status:** CLOSED · rev-2 · 2026-12-30 · node a · Tier-1 · base 391f0ab1 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aForeignRunner-1-causes.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md) | research | TOOL-aForeignRunner-1 TOOL-aForeignRunner-3 |
| [2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md) | log | TOOL-aForeignRunner-1 TOOL-aForeignRunner-3 |
| [2026-12-30-build-TOOL-aForeignRunner-2-1-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aForeignRunner-2-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aForeignRunner-2-deviation-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-2-deviation-1.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-2-seen-red.md](../build/2026-12-30-build-TOOL-aForeignRunner-2-seen-red.md) | journal | — |
| [2026-12-30-build-TOOL-aForeignRunner-2-widen-2.md](../build/2026-12-30-build-TOOL-aForeignRunner-2-widen-2.md) | widen | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md) | research | TOOL-aForeignRunner-1 TOOL-aForeignRunner-3 |
| [2026-12-30-prompt-TOOL-aForeignRunner-2-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-2-2-spec-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-2-fold.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-fold.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-2-spec-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-spec-brief.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-2-unit-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-2-unit-brief.md) | research | — |
| [2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md) | diff-review | TOOL-aForeignRunner-1 TOOL-aForeignRunner-3 |

<!-- /gen:spec-records -->

## 1. Goal

`spawn budget` measures 48 forks for `check-wiring` on a machine without the kickoff skill and 46 on one with it, so
the leg is red on CI and green here. After this unit the script forks 46 times on both, and the counter no longer reads
the operator's home.

## 2. Scope (IN)

- **S1** — `check_write_gate` in `tools/check-wiring.sh` answers whether a PreToolUse scratch-guard group is wired for a
  write tool. It asks `matchers_of` once per run and keeps the answer in `_WG`. `check_routed` and `check_skill_install`
  both call it, and neither spells the pipeline any more. Observed by AC1 and AC3.
- **S2** — `_WG` is unset and then set empty beside `_LS`, so an exported value never stands in for the read.
  Observed by AC4.
- **S3** — In `tools/gate-lint/fork-count.sh` a row's setup and its traced command both run with `HOME` set to the row's
  own scratch directory. Observed by AC2.
- **S4** — New arms, one in `run_selftest` of `tools/gate-lint/fork-count.sh` and one in `tools/check-wiring.test.sh`.
  The first repeats AC2. The second runs the two rows of AC1 and passes where both counts are read, above 1 and equal.
  It types no 46: the suite ships to adopters on other bash versions, where the count differs. Observed by AC1 and AC2.
- **S5** — The header of `tools/gate-lint/fork-count.sh` and its section in `tools/gate-lint/README.md` say what `HOME` is
  for a row and what still reaches a count. Observed by AC5.

## 3. Non-goals (OUT)

- The ceiling stays 46, and `memory/project/fork-ceilings.txt` is not touched.
- No printed line of `tools/check-wiring.sh` changes, and no arm's order changes.
- No other pipeline of that script is folded, and no other environment variable is pinned for a row.
- No kit version is raised here. The lander does that at the push.

## 4. Design

### The one question

```bash
unset _WG; _WG=""
check_write_gate() { # -> 0 where a PreToolUse scratch-guard group fires on a write tool; asked once per run
  if [ -z "$_WG" ]; then
    _WG=no
    matchers_of scratch-guard.js '' PreToolUse 2>/dev/null | grep -qwE 'Edit|Write|MultiEdit|NotebookEdit' && _WG=yes
  fi
  [ "$_WG" = yes ]
}
```

- Both arms run in the main shell, as their writes to `unwired` show. The first call's answer therefore reaches the
  second. A call inside `$(…)` or a pipeline would lose it.
- `check_routed` runs first and keeps its `gated` variable, now `check_write_gate && gated=yes`. Its comment on what
  GATED means moves to the function.
- No mode of the script writes the settings file, which `matchers_of` already relies on, so one answer holds for a run.
- The reset stands with the `_LS` block, above every arm.

### The counter

`run_traced` adds `HOME="$1"` to its `env` words, and the setup line in `check_budgets` adds `HOME="$dir"`. The
calibration goes through `run_traced`, so it runs alike. A row that needs a home builds one in its scratch directory,
where its setup already runs. The `What this does not check` text gains one line: a home found some other way still
reaches a count, such as `USERPROFILE`, `XDG_CONFIG_HOME` or git's system config.

### Measured

At the base, with the two rows of AC1, the counter prints 48 without the skill and 46 with it. With the row of AC2 it
prints 7 under a home that holds the marker and 1 under an empty one. All four are PINNED on node a on 2026-12-30.

### Files touched (estimate)

- `tools/check-wiring.sh` — the function, the reset and the two calls
- `tools/check-wiring.test.sh` — the arm
- `tools/gate-lint/fork-count.sh` — `HOME` in two places, the header, and the arm in `run_selftest` with its count
- `tools/gate-lint/README.md` — the section on the counter
- `memory/project/shell-role.txt` — the rows of the shell files that grow, through a widen record in this build's
  `build/` folder
- `memory/map/generated/symbols.json` — rendered

### Bug classes

- `fixture-inherits-ambient-machine-state` — the counter read the operator's home, and that is the defect.
- `inherited-env-retargets-a-check` — an exported `_WG=yes` would skip the read, so the reset comes first.
- `status-set-in-a-subshell` — an answer kept inside `$(…)` dies there and is asked for again.
- `staged-break-substitutes-a-synthetic-value` — the arm in the wiring suite counts the shipped script, not a stub.

## 5. Acceptance criteria

`<scratch>` is the run's scratch directory. `<bash>` is the running bash as `major.minor`, and `<TAB>` a real tab. The
first two criteria were run at the base and fail there as they say. The third and fourth hold at the base, and guard
what the change could break.

- **AC1** — When `bash tools/gate-lint/fork-count.sh <scratch>/two.txt .` runs, it prints `measured 46` for both rows.
  The file holds the row below twice: once as written, and once with the id `skill` and
  ` && mkdir -p .claude/skills/session-kickoff` at the end of its setup.
  Red when: either arm asks for itself. The base prints 48 for the first row.
  - fixture: the row, written by the pass: `no-skill<TAB><bash><TAB>46<TAB>git init -q . && git config user.email t@t.test && git config user.name t && git config core.autocrlf false && git commit -q -m seed --allow-empty<TAB>HOME="$SCRATCH" bash "$ROOT/tools/check-wiring.sh" --check<TAB>46<TAB>abcdef12<TAB>seeded`
- **AC2** — When `HOME=<scratch>/markerhome bash tools/gate-lint/fork-count.sh <scratch>/home.txt .` runs, with a file
  `marker` in that home, it prints `measured 1`, and it prints the same under an empty home. The one row's setup
  is `[ ! -e "$HOME/marker" ] || : > seen`. Its command is `( : )`, then three more subshells where `$HOME/marker`
  exists and three more where `seen` does.
  Red when: the setup or the command keeps the caller's `HOME`. The base prints 7 with the marker.
- **AC3** — When `HOME=<empty dir> bash tools/check-wiring.sh --check` runs in this repository, its `routed` line and its
  `skill` line are byte for byte what the base prints, captured before the edit: `ok       routed` and
  `UNWIRED  skill`. In an empty git repository both lines open with `skip`, as at the base.
  Red when: the answer is kept inverted, or is lost between the two arms.
- **AC4** — When `_WG=yes HOME=<empty dir> bash tools/check-wiring.sh --check` runs by absolute path in an empty git
  repository, its `routed` and `skill` lines both open with `skip`.
  Red when: the reset is taken out. Both lines then read `UNWIRED` over a repository with no settings file.
- **AC5** — When `grep -n 'HOME' tools/gate-lint/README.md` runs, it finds the sentence that a row's home is its scratch
  directory, where the base prints nothing. The header of `tools/gate-lint/fork-count.sh` names what still reaches a count.
  Red when: a reader is still told that only `GIT_*`, `GATE_*` and `CLAUDE*` are kept out of a row.

## 6. Gates

`spawn budget (forks per hot entrypoint)` · `shell-hygiene selftest` · `straggler-guard arms` · `transition-audit arms` · `govkit selftest` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/gate-lint/fork-count.sh · covers AC2 · each `HOME` taken out in turn, over the row of AC2 run with the marker home and with an empty one · the PASS line's assertion count, from 6 to 7
New arm: tools/check-wiring.test.sh · covers AC1 · the pipeline put back into `check_skill_install`, over the two rows of AC1 · none

The wiring arm finds the counter through the gate-lint kit's folder beside the script and skips aloud where an install
has none. The main loop sees each arm RED at its staged break and GREEN after: the first by the counter's own
`--selftest`, which a role agent is refused, and the second by a direct run of its block.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-30 · initial draft.
- rev-2 · 2026-12-30 · §2 S4 · folds `2026-12-30-build-TOOL-aForeignRunner-2-deviation-1`: the wiring arm compares its
  two counts and pins no figure.
