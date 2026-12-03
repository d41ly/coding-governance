# TOOL-aMendedHold-18 — the profiler hands a runner script to bash whole, in the environment, where the command line cut it

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 17

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `measure-legs selftest` fails because the profiler passes each runner script to bash as one
command-line word, and on Windows a multi-line word past 8186 characters arrives cut. The runner's
`resolve_python` is now longer than that, so bash reads half a function and the profiler refuses
before its first leg. The profiler hands the script over in an environment variable, where it
arrives whole.

## 2. Scope (IN)

- **S1** — `tools/run-gates/measure_legs.py#run_bash` passes its script in one environment variable
  of the child, and its `-c` word is a fixed loader that reads the variable, unsets it and evaluates
  it. Observed by AC1.
- **S2** — The script sees what it saw before: `$0` reads `measure-legs`, its positional arguments
  are the caller's, its standard input is the null device, and the variable is unset before the
  first line of the script runs. Observed by AC2.
- **S3** — `measure_legs.py#resolve_leg_python` prints a launcher over the runner's own
  `resolve_python` on node `a`. Observed by AC3.
- **S4** — One new arm of the suite, labelled `a script longer than the command line carries
  arrives whole`, sends `run_bash` a script longer than the cut and owes its output. Observed by
  AC4.
- **S5** — The eleven recorded failing arms that pass through the resolver hold. Observed by AC5.

## 3. Non-goals (OUT)

- **The arm `AC11 a key that does not convert is a refused read` is not closed by this unit.** It is
  a second cause, section 4 states its evidence, and the leg stays red on it after this fix. The
  build's rule is one cause to one unit.
- No edit to `tools/run-gates/run-gates.sh` or to `resolve_python`. The resolver is valid bash and
  runs from a file.
- No change to `measure_legs.py#extract_runner_function`, which returns the whole definition.
- No change to the other callers of `bash -c` under `tools/`. Their scripts are short, and none
  carries a runner function.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The base record holds the leg's lines. Three tests raise `ProfileRefused`, naming `the runner's
resolve_python found no usable python` and bash's own `-c: line 135: unexpected EOF while looking
for matching` a double quote. Eight more arms fail on a run that exited 2, the profiler's refusal
exit, or that left no record.

`run_bash` runs `[bash, "-c", script, "measure-legs", …]`
(`tools/run-gates/measure_legs.py@c2bd1f79c3fa:439`). `resolve_leg_python` builds its script from
the text of the runner's `resolve_python` and one call line
(`tools/run-gates/measure_legs.py@c2bd1f79c3fa:450`).

A probe on 2026-12-03 extracted that definition with the profiler's own function and sent it through
the same `subprocess.run` call to a script that prints its first argument back.

| Reading | Value |
|---|---|
| the definition sent | 163 lines (PINNED), 9618 characters |
| the definition received | 135 lines (PINNED), 8186 characters, cut inside line 135 |
| another line changed | line 18, where each backslash pair arrived as one backslash |
| a multi-line word of 11200 characters | received as 8186 |
| the runner's two other functions, 499 and 693 characters | received whole |
| the definition written to a file and run by bash | exit 0, printing the launcher |

PINNED, measured 2026-12-03 on node `a` with the bash `profile_bar.resolve_bash` returns there.

Line 135 of the definition opens a double-quoted string, and the cut falls inside it, which is the
parse error the leg prints. The definition is whole and valid: `extract_runner_function` returned
all 163 lines (PINNED), ending at the closing brace.

The resolver gained its floor in commit ed135af16, TOOL-dSafePassage-11, and its install hint
after it. Which commit carried the definition past the cut was not measured.

### Product or suite

The defect is in the product code. `measure_legs.py#run_bash` is the profiler's own transport, and
a real run reaches the same refusal before any test does: its main path resolves the legs' launcher
through the same call (`tools/run-gates/measure_legs.py@c2bd1f79c3fa:1869`). The suite reports it
truthfully.

### Candidates tested

Three transports were tried on 2026-12-03 over the resolver's definition. What would make each lose
was written first: bytes that differ from what was sent, a changed `$0` or argument, or a script
that a child can consume.

| Candidate | Reading | Verdict |
|---|---|---|
| the script on bash's standard input, `bash -s` | the resolver ran, `$0` read `/usr/bin/bash`, and a two-line script whose first line is `cat` never ran its second | rejected: a child that reads standard input eats the script |
| the script in a temporary file | the resolver ran, and `$0` read the file's path | not rejected by a test; passed over, since it changes `$0` and owes a file made and removed before the legs' scratch directory exists |
| the script in an environment variable, evaluated by a fixed `-c` loader | 9618 and 28854 characters arrived equal, `$0` read `measure-legs`, `$1` was kept, and the variable read unset inside the script | chosen |

### The fix

`run_bash` adds one variable, `MEASURE_LEGS_SCRIPT`, to the environment it passes, over a copy of
`os.environ` where its caller passed none. Its argument list becomes the loader below, then
`measure-legs` and the caller's arguments.

```bash
s=$MEASURE_LEGS_SCRIPT; unset MEASURE_LEGS_SCRIPT; eval "$s"
```

The variable is unset before the script's first line, so the legs' environment the script reads is
the caller's, byte for byte. A script too long for the platform's environment block makes the launch
raise, which `run_bash` already returns as exit 127 with the reason.

The same probe replaced `run_bash` in memory with this form and called the profiler's own
functions. `resolve_leg_python` printed the node's `python3.exe`, and `measure_spawn_us` returned a
reading. PINNED, measured 2026-12-03 on node `a`.

No help page moves. `help/measure-legs.md` describes the tool's flags and records, and none changes.

### The second cause, which this unit leaves

The arm `AC11 a key that does not convert is a refused read, never an empty one` reads a converted
key where it owes an empty pair. It calls `measure_legs.py#resolve_turnstile_dir` with `PATH` set to
`/nonexistent`, so that `cygpath` cannot be found
(`tools/run-gates/measure_legs.py@c2bd1f79c3fa:2806`).

A probe on 2026-12-03 ran that call. The bash `profile_bar.resolve_bash` returns on node `a` is
`C:/Program Files/Git/bin/bash.exe`, and under that `PATH` it printed `/ucrt64/bin:/usr/bin` ahead
of `/nonexistent` and found `/usr/bin/cygpath`. The key converted. The reading was the same under
the old transport and the new one, so the transport is not its cause.

That cause needs its own unit: the arm's staging does not remove `cygpath` under this launcher. It
is named in this unit's return for the roster.

### Alternatives rejected

- Shortening `resolve_python`. The cut would return at the resolver's next line, and the backslash
  loss on line 18 would stay.
- Raising nothing and listing the leg for the owner. The cause is a transport defect with a tested
  fix inside the build's rules.

### Files touched (estimate)

- `tools/run-gates/measure_legs.py`

## 5. Acceptance criteria

- **AC1** — When a scratch script imports `measure_legs` and calls `run_bash` with a script of 200
  comment lines of 62 characters followed by `printf '%s' "$1"`, and the argument `marker`, it
  returns exit 0 and `marker`.
  Red when: the script travels as the `-c` word, where it arrives cut inside a comment and prints
  nothing, the base reading.
  - `fixture:` the scratch script goes under the run's scratch directory and edits nothing.
  - `figure:` PINNED. That script is 12617 characters, and the base form returned exit 0 with no
    output, measured 2026-12-03 on node `a`.
- **AC2** — When the same script calls `run_bash(bash, 'printf "%s|%s|%s" "$0" "$1"
  "${MEASURE_LEGS_SCRIPT-unset}"', ["a b"])`, it returns exit 0 and `measure-legs|a b|unset`.
  Red when: the loader leaves the variable set, or `$0` or `$1` moved.
- **AC3** — When the same script calls `resolve_leg_python` over
  `extract_runner_function(read_runner_text(), "resolve_python")` and a copy of `os.environ`, it
  returns a path and raises nothing.
  Red when: the definition arrives cut, where it raises `ProfileRefused` naming `unexpected EOF`,
  the base reading.
- **AC4** — When `grep -c 'a script longer than the command line carries arrives whole'
  tools/run-gates/measure_legs.py` runs, it prints `1`, and that arm sends the script of AC1 and
  owes its marker.
  Red when: the arm's script is shorter than 8186 characters, where the base transport passes it.
  - `figure:` PINNED. 8186 is the received length measured 2026-12-03 on node `a`.
- **AC5** — When the leg `measure-legs selftest` runs alone at the fix commit, none of the eleven
  arms below reads `FAIL`, and the new arm reads `ok`: `test_app_alias`, `test_serial_run`,
  `test_resolution_disabled`, `test_concurrent_run`, `test_stall_run`, `test_turnstile_run`, `AC32
  the forked processes are counted`, both `AC35` arms, `AC38 a dead run's raw capture is redacted,
  recorded and deleted` and `AC1 the recovered log lands in this run's own record`.
  Red when: any of them reads `FAIL`.
  - `permission:` the main loop runs the leg under the owner's typed opt-in; a role agent runs no
    suite.
  - `fixture:` the base record is cut at twelve lines, so a failing arm past the twelfth is not
    known. The leg's exit stays 1 while the `AC11` arm stands, so this criterion reads the arm
    lines and not the exit.
  - `figure:` DERIVED. The count of `ok` lines is read from the two runs' logs, and the fix run's
    is not below the base run's.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes the eleven arms of AC5 held at the fix commit against failed at the
base. Its exit is 1 at both while the second cause stands, and every arm still failing at the fix
commit goes to the main loop with its line. Both readings land under `build/`. The suite carries
the slow-suite block, so the run needs the owner's typed opt-in, and the new arm is observed RED by
a direct check: the arm's script sent through the base form of `run_bash`.

`measure-legs selftest`

New arm: tools/run-gates/measure_legs.py · covers AC1 AC4 · `run_bash` restored to passing its script as the `-c` word, where the arm's script arrives cut and prints no marker · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/run-gates/measure_legs.py#run_bash`, the one function every runner script of the
profiler already passes through, so the fix lands once for its ten call sites and builds nothing
beside it. `tools/codebase-map/reuse_lookup.py "run a shell function extracted from the runner's
source text in bash from python"` ranked `run` and `run_git`, neither of which carries a script to
bash. Recall returned TOOL-dSafePassage-11 for the resolver's growth and TOOL-dRedressedBar-18 for
the suite's budget row.

Recall terms used: resolve_python floor probe deadpy coverage_join requires memory-tree
extract_runner_function run_bash no-govkit leg_factory intake apply
