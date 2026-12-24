# TOOL-dFurnishedOrders-39 — the roles kit's one bounded runner writes its child's output to files, never a pipe, so a descendant holding stdout cannot outlive the bound, from one canonical block the run-gates kit already proves

**Status:** CLOSED · rev-6 · 2026-12-23 · node d · Tier-2 · base 08e30fef · streams tooling · order 24 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md) | research | TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-10-27-build-TOOL-dFurnishedOrders-39-deviation-391.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-39-deviation-391.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-39-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-39-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-856.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-856.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-857.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-857.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-39-widen-56.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-39-widen-56.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-39-widen-57.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-39-widen-57.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-39-deviation-920.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-39-deviation-920.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md) | research | TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.md) | research | TOOL-dFurnishedOrders-38 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-39-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-39-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-39-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-39-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-39-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-39-fold.md) | research | — |
| [2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-2 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`)
confirmed finding **id 27 at HIGH**, report item **H2**. Id 21 reports the same mechanism at MEDIUM
as item M16 and takes `TOOL-dFurnishedOrders-42`, which observes it on the posture read.

`run_slot_reader` of `tools/roles/roles_lib.py`, landed by `TOOL-dFurnishedOrders-29` S24, is the roles
kit's bounded reader, and `TOOL-dFurnishedOrders-37` S12 and S26 make it the one runner of the posture
read and of every read its answer fits. It is a `subprocess.run` with `capture_output` and a `timeout`. On
a timeout, CPython 3.14.5's `run()` kills the direct child and then, on Windows, calls `communicate()`
with no timeout, which waits until every holder of the pipe closes it (`Lib/subprocess.py`, the `except
TimeoutExpired` branch of `run`, read 2026-10-27). A child that exits at once while a descendant keeps
stdout open waits on the same pipe. So `lifecycle.py attendance`, the `turns` read, a git read or the bash
kickoff checker that leaves a descendant holding the pipe holds `derive_attended`, and the dispatch that
asked the owner door, past any bound on this project's platform. Unit 34 AC2 and unit 37 AC8 stub only a
sleeping direct child, so both pass.

The run-gates kit met this defect and closed it: `run_command` of `tools/run-gates/regen.py` writes
output to a `tempfile.TemporaryFile`, waits on the direct child with `Popen.wait(timeout)`, and kills on
expiry through the inline `run_tree_kill`, its comment recording 6.5 s under a 1 s bound through a pipe.
Other files have written the same shape by hand since (§4 "Which runners convert"), and none is shared.
This unit makes that shape one canonical block, which the run-gates kit and the roles kit carry. It
repairs `TOOL-dFurnishedOrders-37` and builds one step after it (order 24).

## 2. Scope (IN)

Each item is read against `507b3cf9a6`, and unit 37's part against its spec's rev-8, since that unit is
still building. "Held" means that commit carries it, so the pass owes its observation alone; "Left"
names what is still to build.

- **S1** — One canonical block. Held: the tree kill is a block of its own, `run_tree_kill_py`, canonical
  in `tools/lib/run_tree_kill.py`, and this unit moves no line of it. Left, whole:
  `tools/lib/run_bounded.py` holds `run_bounded(argv, cwd, bound, env=None, merge=False, stdin=None,
  text=True)` between `# >>> run_bounded_py` and `# <<< run_bounded_py` markers, and calls the
  `run_tree_kill` its host binds. It sends each output stream to a `tempfile.TemporaryFile`, or stderr
  into stdout's under `merge`; starts the child with `subprocess.Popen`, in a new session on POSIX, its
  stdin `DEVNULL`, or for a text `stdin` a third such file holding that text in UTF-8; waits with
  `wait(timeout=bound)`; kills through `run_tree_kill` on expiry; then reads each file from its start. The
  output is decoded as UTF-8 with `errors="replace"` and its `\r\n` and lone `\r` turned to `\n`, as text
  mode gave, or handed over as bytes under `text=False`. It returns `(status, out, err)`, status the exit
  code or `TIMEOUT`, and lets `OSError` from the start reach its caller. No `communicate()`, no
  `subprocess.PIPE` and no `capture_output` appear in the block. Observed by AC1 and AC3.
- **S2** — The run-gates kit carries it. Held: `run_command` is file-backed, inlines the `run_tree_kill_py`
  block, and starts a `python` head as this interpreter, a `bash` head as the resolved `BASH` alone and
  any other head as `PATH` finds it, under its own environment, `GIT_OPTIONAL_LOCKS=0` and no `PWD`. Left:
  the block is inlined after the kill's, and `run_command` calls it with `merge=True` and that
  environment in place of its own `Popen`, keeping the head resolution, the `127` answer for a start
  that fails and the timing. `run_checks`, and `run_writes` for a write and for the check that decides a
  declined one, get the same `(status, output, seconds)`: each reads the output through `splitlines` or
  not at all, so the folded line ends change no line they print. Observed by AC3.
- **S3** — The roles kit carries it. Left, whole. `tools/roles/roles_lib.py` inlines both blocks and binds
  their imports at module level. `run_slot_reader` runs its child through `run_bounded`, handing on its
  environment, `program` and `stdin`; every other answer is as landed, `refusal`'s raise and the
  expired bound's `<script> passed its <bound> s bound` among them. This item rests on unit 37: the
  keywords `env` and `answers` and the words for a run that did not start are its S12's and stay, and the
  reads its S26 moves are bounded here through the one function. Each read that unit leaves outside, and
  that takes its output through a pipe, calls `run_bounded` itself, by §4 "The calls unit 37 leaves in
  place". Observed by AC1 and AC2.
- **S4** — The parity row. Held: the `run_tree_kill_py` row grades the copy `roles_lib.py` gains. Left:
  `PARITY_ROWS` of `tools/lib/resolve-python.test.sh` gains
  `run_bounded_py|$ROOT/$KIT_REL/run_bounded.py|$KIT_REL/run_bounded`, and the comment under the table
  names the row's carriers. A copy that drifts from the canonical then reds, as does an empty population
  of copies, and the suite's free-name read reds a host that binds no `run_tree_kill`. Observed by AC3.

## 3. Non-goals (OUT)

- Reaping a descendant that outlives a child which exited 0: the call returns on the child's exit,
  and a lingering process is the process-monitor kit's to find. On expiry the tree kill is best-effort,
  as `run_tree_kill` documents; the bound does not rest on it, because `taskkill /T` walks the Windows
  tree and misses MSYS parent edges (the module docstring of `tools/process-monitor/reap.py`).
- The posture read observed under a descendant holding stdout, and a bound a test can lower: the
  minors batch `TOOL-dFurnishedOrders-42`, for ids 21 and 26.
- The card's shell bound: `run_verb_bounded` of `skills/session-kickoff/manifest-check.sh` already writes
  the renderer's output to a scratch file.
- The file-backed runners §4 "Which runners convert" leaves as they are.
- `scan_bash` of `tools/roles/handoff.py`: it sits in the `resolve_bash_py` block, whose bytes are
  `tools/lib/resolve_bash.py`'s and every carrier's.
- The report's left-shift gates, the bug-class entry and the `capture_output` lint: no clause of this
  build names them; AC1's walk is this kit's instance of the lint.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-29` — `run_slot_reader` and its rendered answers, whose body S3 runs through the canonical block (id 27)
- **consumes-from** `TOOL-dFurnishedOrders-37` — S12's one runner with its `env` and `answers` keywords, S26's table of the calls that move and stay, and AC8's stub readers, which S3 bounds against a descendant holding stdout (id 27)
- **hands-off** `TOOL-dFurnishedOrders-42` — the file-backed `run_slot_reader`, whose bound a test lowers and whose posture read unit 42 observes under a descendant holding stdout (ids 26, 21)
- **hands-off** `TOOL-dFurnishedOrders-46` — the `run_bounded_py` block, `run_slot_reader` and the run-gates version move, which unit 46 S1 to S3, S9 to S13, S15 and S17 settle (ids 2, 3, 8, 29, 4, 11, 12, 17, 24, 30 of the fourth audit)

## 4. Design

### The block

```python
# >>> run_bounded_py -- canonical copy: run_bounded.py in the gov lib dir (byte-identical; gated)
def run_bounded(argv, cwd, bound, env=None, merge=False, stdin=None, text=True):
    """`(status, out, err)` of `argv` run in `cwd` for at most `bound` seconds: status the exit code, or
    'TIMEOUT' for a run cut off, its tree killed. Output goes to files, so a descendant holding it never
    holds the call. `merge` puts stderr in `out`, `stdin` is a text to hand over, `text=False` gives bytes.
    A start that fails raises OSError."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err, tempfile.TemporaryFile() as sent:
        if stdin is not None:
            sent.write(stdin.encode("utf-8", "replace"))
            sent.seek(0)
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL if stdin is None else sent,
                                stdout=out, stderr=subprocess.STDOUT if merge else err,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            status = proc.wait(timeout=bound)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            status = "TIMEOUT"
        said = []
        for sink in (out, err):
            sink.seek(0)
            data = sink.read()
            said.append(data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n") if text else data)
    return status, said[0], said[1]
# <<< run_bounded_py
```

The canonical file imports `run_tree_kill` from its sibling above the marker, as `tools/lib/compare_base.py`
imports what its block calls. A carrier inlines the `run_tree_kill_py` block beside this one.

### Why a file bounds what a pipe cannot

`wait()` returns when the direct child exits; it does not read. A pipe is drained by a reader that
blocks until every writer closes, and a descendant is a writer. A file has no reader to block: the
parent reads what was written once the child is gone. Stdin follows the same rule: a child that never
reads would hold a write into a full pipe, and a file is written before the child starts. On Windows,
`TemporaryFile` opens with delete-on-close, so a descendant still holding the handle delays the file's
deletion, never the call.

### Which runners convert

A runner converts where the goal needs its bound, or where leaving it would make the canonical a second
copy of its source (§8 F4).

| File-backed or bounded runner | This unit |
|---|---|
| `tools/run-gates/regen.py#run_command` | converts: the block is its shape |
| `tools/roles/roles_lib.py#run_slot_reader` | converts: the goal |
| `run_leg` in `tools/run-gates/pass_legs.py#run_scope_case` | stays: file-backed, on the kill it is handed |
| `tools/memory-tree/gotchas.py#run_bounded` | stays: file-backed; it answers an exit alone and drops the output |
| `tools/govkit/steps/unattended_dissolve.py#run_bounded` | stays: file-backed; a Windows job object ends its tree |
| `tools/loop/loop_witness.py#run_witness_commands` | stays: file-backed; it kills after every command and hashes the file |
| `tools/memory-tree/deviation_join.py`, its awk pass | stays: one stderr file beside a streamed pipe, and no bound |
| `tools/roles/handoff.py#run_breaker_draw` | stays: file-backed and bounded; the next table says why |

### The calls unit 37 leaves in place

Unit 37 §4 "Which calls move" keeps these outside `run_slot_reader`, whose pair does not answer them.
`run_bounded` returns the status and both streams, so it does (§8 F5). Each keeps its bound, its
environment and the words it says.

| Call | How it meets the bound |
|---|---|
| `check_load_set`, `check_memory_reads`, `run_runlog_verb` | through `run_bounded`; `TIMEOUT` takes the branch `TimeoutExpired` took |
| `write_intake_message` | through `run_bounded`, both streams relayed as today |
| `read_base_source` | through `run_bounded` with `text=False`, so a blob's bytes stay its bytes; under `CODE_BOUND_S`, as unit 37 gives it |
| `run_breaker_draw` | already: its output goes to a file under a `timeout`. It is an act, and a tree kill could cut the commit it started |
| `scan_bash` | outside this unit: a canonical block's bytes, under a `timeout` of its own |
| `check_return_arm`, `check_no_spawn_arm`, `check_framing_arm`, `check_frame_arm`, `run_role_act_fixture` | outside this unit: self-test code over scratch repositories |

AC1 reads the table as one rule: in the roles kit's Python, a call that takes its output through a pipe
stands in `scan_bash` or in the self-test row, and nowhere else.

### Inventory

Minted: `tools/lib/run_bounded.py`, the function `run_bounded`, the marker stem `run_bounded_py` and
its `PARITY_ROWS` row. `run_tree_kill` keeps its name, its block and its canonical file.

### Migration

None: no stored data, and every caller's return shape is unchanged.

### Rollout

Live at landing, at order 24. The pass leaves the version lines of the roles kit and the run-gates kit
as it found them, and the lander mints both moves.

### Files touched (estimate)

- `tools/lib/run_bounded.py`
- `tools/lib/resolve-python.test.sh`
- `tools/run-gates/regen.py`
- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/check_roles.py`
- `tools/roles/adopt-roles.test.sh`

### Alternatives rejected

- **A second copy of `regen.py`'s shape in `roles_lib.py`.** The charter's reuse rule extracts at a
  kind's second instance, and two ungated copies of a bound drift the way the pipe shape did.
- **Move `run_tree_kill` into the new block.** It is a canonical block with carriers that need the kill
  and no runner, the runtime kit's `spike.py` among them, and one function in two blocks is two sources.
- **Keep the pipe and add a tree kill.** `taskkill /T` killed one of four in the measured MSYS tree
  (the module docstring of `tools/process-monitor/reap.py`), and a child that exits 0 with a lingering
  descendant is never killed at all.
- **Import `regen.py` from the roles kit.** `<prefix>/lib/` and a sibling kit's module travel to no
  copy-installed adopter, which is why the inline-parity table exists.

## 5. Production-readiness checklist

- security — no new write path beyond the anonymous temp files of one call, deleted on close; a caller
  that hands no text leaves stdin at `DEVNULL`.
- perf / scale — the call returns at the direct child's exit, or at the bound plus the kill grace of
  `run_tree_kill`.
- error / empty / loading states — a start failure is `OSError` to the caller, as each handles it today;
  an expired bound is `TIMEOUT`.
- observability — unchanged answers: regen's timed-out verdict line, and the roles slot's `passed its
  <bound> s bound`.
- risks — a descendant that outlives a child's exit keeps running, and AC2 leaves one alive for its own
  sleep length. An expired `write_intake_message` now ends the mailbox writer's tree and not its bash
  alone. An interrupt of the wait leaves the child running, which `subprocess.run` killed; unit 46 S17
  adds that branch.
- testing — AC1 to AC3 by probes and stub children; the arms of §7 at the close.
- migration — none.
- user docs — none: no user-facing step changes.

## 6. Acceptance criteria

- **AC1** — When `python -c` walks `tools/roles/*.py` with `ast` and prints, with its file and outermost
  function, each call that passes `capture_output` or `subprocess.PIPE` or that calls `.communicate` or
  `check_output`, every row names `scan_bash` of `handoff.py`, `run_role_act_fixture` of `roles_lib.py`, or
  `check_return_arm`, `check_no_spawn_arm`, `check_framing_arm` or `check_frame_arm` of `render_agents.py`;
  the same walk over the canonical run_bounded.py S1 creates in gov's lib dir prints nothing; and
  `check_roles.read_base_source` on a role source at `HEAD` returns the bytes `git cat-file blob` prints.
  Red when: any other roles subprocess still reads its output through a pipe a descendant can hold, or a
  blob is decoded on its way. The walk is red before this unit is built: it prints `run_slot_reader` at
  `507b3cf9a6`, and unit 37 leaves it there. The bytes hold at that commit.
- **AC2** — When `python -c` calls `roles_lib.run_slot_reader` with `bound=2` on a stub that starts
  `python -c "import time; time.sleep(30)"` with its stdout inherited, prints `x` and exits 0, the
  call returns in under 20 seconds with the stub's `x` and no why; on a stub that starts the same
  sleeper and then sleeps 30 seconds itself, it returns in under 20 seconds with the why
  `<stub> passed its 2 s bound`; and with `stdin` holding two lines of non-ASCII text, on a stub that
  copies its stdin to its stdout, it returns that text unchanged.
  Red when: the call waits for the sleeper, so a descendant holding stdout holds the owner door, or a
  handed text does not reach the child. At `507b3cf9a6` the first two fail and the third holds.
  fixture: three stub scripts under `%TEMP%`, built by the pass.
  figure: the 20-second verdict is RELATIVE to the 30-second sleeper, the form the
  `TOOL-aMeteredSweep-1` comment of the kickoff checker's own suite records for a loaded node; PINNED. On node d both calls took 30.1 s at `507b3cf9a6` (PINNED, measured 2026-12-23).
- **AC3** — When `bash -c` extracts the `run_bounded_py` block, by the `print_block` of
  `tools/lib/region.sh` that the parity suite's `blk` calls, from the canonical run_bounded.py S1 creates,
  `tools/run-gates/regen.py` and `tools/roles/roles_lib.py`, each block is non-empty and the three compare
  equal with CRs dropped; and `python -c` that sets `regen.BASH` to `regen.resolve_bash` of a tracked file
  and calls `regen.run_command` on `bash -c "sleep 6 & echo y"` with bound 1 returns in under 4 seconds,
  and on a program that does not exist answers status 127.
  Red when: one copy drifts or is absent, as all three are at `507b3cf9a6`, or regen's own bound or its
  start refusal, which hold there, is lost in the move.
  figure: the 4 seconds are PINNED, under the 6-second sleeper.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `roles catalogue` · `roles adopter self-test` · `run-gates canary` · `run-gates gov canary` · `run-gates turnstile` · `run-gates run-log line` · `pre-push run-log line` · `measure-legs selftest` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `spawn-guard self-test` · `unattended-build self-test` · `govkit selftest`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 · the walk of the kit's pipe reads, a stub that leaves a sleeper holding stdout and exits, one that sleeps past the bound beside it and one that copies its stdin, staged by restoring `capture_output` in `run_slot_reader` · none
New arm: tools/lib/resolve-python.test.sh · covers AC3 · the `run_bounded_py` parity row over the canonical and its two copies, staged by editing one copy's decode line · none
New arm: tools/roles/adopt-roles.test.sh · covers none · arm 74, moved: its `bounded` case, which reds a `subprocess` call of the kit with no `timeout` keyword, also admits `run_bounded`, whose `Popen` takes none and whose `wait` holds the bound, staged by leaving `run_bounded` out of the names it admits · none

## 8. Open questions

- **F1 — Where does the file-backed runner live?** Options: (a) a canonical block in `tools/lib/`,
  inlined byte-identical into `regen.py` and `roles_lib.py` under a `PARITY_ROWS` row; (b) a second
  copy in `roles_lib.py` with no parity; (c) the roles kit importing `regen.py`. (b) is the copy the
  charter's reuse rule forbids at a second instance; (c) reaches a sibling kit no copy-install
  carries. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the charter's `[reuse]` rule and
  the seam M5 found. The block stands beside `run_tree_kill_py`, a block of its own since
  `TOOL-dDeclaredLoop-42` S4. widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F3 — How does this unit meet the units it repairs?** Both were unbuilt at `08e30fef`. RESOLVED
  (agent, 2026-10-27, delegated): the build run re-grounds on each at the pass, rung 1, the brief's rule
  for unbuilt parents. Re-grounded at `507b3cf9a6`: unit 29's `run_slot_reader` is landed, and unit 37 is
  building, so S3 names what rests on it. widens: none · relaxes: none
- **F4 — Which runners does this unit convert?** Options: (a) `run_command`, whose shape the block is,
  and the roles kit's reads; (b) (a) and `run_leg` of `pass_legs.py`, in the kit that carries the block;
  (c) every file-backed runner of the tree. (b) moves a second program whose bound already holds, for no
  criterion of this unit; (c) also folds away contracts the block does not have, a kill after every
  command and a job object. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor whose
  every conversion a criterion here observes. options: (a) > (b) > (c) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none
- **F5 — How do the reads unit 37 leaves outside `run_slot_reader` meet the bound?** Options: (a) each
  that reads a pipe calls `run_bounded` where it stands; (b) they keep their pipes and are named out;
  (c) they move into `run_slot_reader`. (b) leaves a load check, a read budget and the mailbox writer
  each holdable by a descendant; (c) undoes unit 37 F8. RESOLVED (agent, 2026-12-23, delegated): (a),
  rung 3, the survivor that closes the class. options: (a) > (b) > (c) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none
- **F6 — How does the block take a text and give bytes?** Options: (a) two keywords, `stdin` from a file
  and `text`; (b) stdin through a pipe the parent writes; (c) neither, the callers that need them
  keeping a pipe. (b) blocks on a child that never reads, before the wait starts; (c) leaves
  `run_slot_reader`'s own `stdin` callers unbounded. RESOLVED (agent, 2026-12-23, delegated): (a), rung
  3, the survivor. options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-2 promotions, id 27
  (HIGH, item H2, related to id 21 at MEDIUM).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-46, promoted from the spec audit of the round-3 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test` and `unattended-build self-test`, legs whose guard a Files touched path trips, as the spec-token checker named them at 7c685cecc; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief, no row of the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck naming this spec.
- rev-4 · 2026-12-22 · §7 · the leg line gains `govkit selftest`, whose guard the Files touched path `tools/run-gates/regen.py` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-1-leg-lines.
- rev-5 · 2026-12-23 · §1 to §8, §10 · re-grounded on the parents at `507b3cf9a6` and on unit 37 rev-8: `run_tree_kill` stays the block it is and the new one calls it; the block takes a text and gives bytes; S3 keeps the landed answers and names what rests on unit 37; each call that unit leaves in place meets the bound or is named out, which AC1's walk observes; §4 names which runners convert; the posture read is `lifecycle.py attendance`; AC3 binds the resolved bash; a pass moves no version line; F4 to F6 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-38-landed-runner.
- rev-6 · 2026-12-23 · §4 The block, §7 · folds two deviation records of the built unit, read at `8706d5083e`: `2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-856` (the block opens on a docstring, in the canonical and both copies), `2026-12-23-build-TOOL-dFurnishedOrders-39-deviation-857` (the `bounded` case of arm 74 also admits `run_bounded`); nothing else moved, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-39-fold.

## 10. Reuse audit

The seam extended: `tools/run-gates/regen.py#run_command`, the shape measured against this defect, made
a canonical block under the inline-parity table, `PARITY_ROWS` of `tools/lib/resolve-python.test.sh`,
beside the `run_tree_kill_py` block it calls. It is no longer the one file-backed runner:
`git grep -n "TemporaryFile" -- 'tools/*.py'` also names the memory-tree kit's `gotchas.py` and
`deviation_join.py`, `pass_legs.py`, the roles kit's `handoff.py` and govkit's `unattended_dissolve.py`,
and `loop_witness.py` writes to a named file. Each is a hand-written copy of the shape or a contract of
its own, and none is importable from the roles kit, so no existing seam fits but the parity table; §4
"Which runners convert" says what becomes of each. The behaviour-to-seam lookup this section quoted
before rev-5 was retired by `TOOL-dLinkedLibrary-3`. The recall probe returned the audit's H2 text and
TOOL-cMendedVintage-12, the same class closed in a shell reader by a scratch file, neither
disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "how is a subprocess bounded when a
grandchild holds its stdout pipe on Windows" --terms "bounded runner pipe grandchild stdout timeout
communicate TemporaryFile run_slot_reader regen run_tree_kill"`
