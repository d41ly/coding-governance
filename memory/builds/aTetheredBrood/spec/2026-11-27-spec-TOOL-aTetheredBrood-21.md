# TOOL-aTetheredBrood-21 — the Git Bash identity reader survives the bar's own load: a row that ended during the read has no verdict, an unanswering one is unsure, and one hangup is read again

**Status:** CLOSED · rev-1 · 2026-11-27 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 12 · advances TOOL-aTetheredBrood-19

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md](../build/2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md) | research | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-2-acceptance-ledger.md](../build/2026-11-27-build-TOOL-aTetheredBrood-21-2-acceptance-ledger.md) | journal | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-canary.py](../build/2026-11-27-build-TOOL-aTetheredBrood-21-canary.py) | research | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-chain-rounds.md](../build/2026-11-27-build-TOOL-aTetheredBrood-21-chain-rounds.md) | journal | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-close.py](../build/2026-11-27-build-TOOL-aTetheredBrood-21-close.py) | research | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-defunct.py](../build/2026-11-27-build-TOOL-aTetheredBrood-21-defunct.py) | research | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-probe.py](../build/2026-11-27-build-TOOL-aTetheredBrood-21-probe.py) | research | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-red-fix-9.md](../build/2026-11-27-build-TOOL-aTetheredBrood-21-red-fix-9.md) | red-fix | — |
| [2026-11-27-build-TOOL-aTetheredBrood-21-shape.py](../build/2026-11-27-build-TOOL-aTetheredBrood-21-shape.py) | research | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-21-1-researcher.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-21-1-researcher.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-21-2-spec-writer.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-21-2-spec-writer.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-21-3-builder.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-21-3-builder.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-21-brief.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-21-brief.md) | research | — |
| [2026-11-27-review-TOOL-aTetheredBrood-21-diff-round1.md](../reviews/2026-11-27-review-TOOL-aTetheredBrood-21-diff-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

The leak shapes leg reads 33 shapes and 14 cases ok alone on a quiet node and reds under the bar's own
load, on members the identity read cannot answer for. The research record
`2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md` found the cause: those members had ended during
the read. It also found a C1 gap beside them and recommended a retry for the exit 256 the reader shell
dies of. This unit builds its three recommendations, A2 with A1, D1 and B3, each with the test the record
says could reject it, so the leg reads under load as it reads alone and still ends nothing it cannot answer for.

## 2. Scope (IN)

- **S1** — `owner.py#read_identities` gives no identity to a row that ended during the read. A row
  is ended when its pid is gone from the second table read, or when its first start was read and the
  second read shows another one. A row whose first start was refused and whose second start reads keeps
  today's unread identity. Observed by AC1.
- **S2** — `owner.py#derive_ownership` judges a row that has no identity exactly as today, as the unread
  default, and then returns no verdict for that row. `owner.py#render_ownership` prints no line for a row
  with no verdict and counts the judged rows in its summary. Observed by AC1 and AC2.
- **S3** — `MSYS_BODY` reads a lone `<defunct>` environment entry as no environment, so the shell row's
  count is 0 and the row is unread and UNSURE, never FOREIGN. Observed by AC5.
- **S4** — `owner.py#read_msys_identities` starts the shell once more, at once, when the first one exits 256.
  A second 256 is blind and its line names exit 256. Any other exit is blind at once, as today. Observed
  by AC6.
- **S5** — `leak_shapes.py#read_settled` takes the job's member list. A member a later read lacked is
  left out of its answer when the job no longer lists it at its start, and keeps its earlier answer while
  the job does. A member no read judged that the job still lists answers `UNJUDGED`, which reds.
  `Fixture.check_verdicts` passes its oracle's member read. Observed by AC3 and AC4.
- **S6** — `leak_shapes.py#check_rereads` gains three staged rows, `ended`, `lacked-listed` and `unjudged`,
  and its three rows read through the new parameter. Observed by AC3.
- **S7** — `tools/process-monitor/selftest.py` gains `test_an_ended_row_has_no_verdict` and
  `test_an_unanswering_shell_reads_unsure`, and `test_a_shell_read_survives_sighup` gains three staged rows.
  Observed by AC2, AC5 and AC6.
- **S8** — The docstrings of `owner.py` and `leak_shapes.py` and the comment above `MSYS_BODY` say what an
  ended row, a `<defunct>` environment and a hangup now read as. Observed by AC8.
- **S9** — Under the record's load, 16 CPU burners and 8 Git Bash fork loops, the shapes the record saw red
  read green in three runs. Observed by AC7.

## 3. Non-goals (OUT)

- Naming the SIGHUP sender. The record could not measure it, and the ask `TOOL-aTetheredBrood-19` carries
  it. This unit advances that ask and does not close it. A retry loses if hangups keep coming.
- Widening rule 8's stub join from `windows` to `both`. Observation 3 of the brief rejected it, and the
  record shows why: the exec'd child is born during the read, after the first table.
- Any fixed wait or longer settle (A4), and reading only the rows asked for (A5).
- Starting the read through a HUP-ignoring go-between (B1) or with no console (B2). The record rejects
  both on mechanism.
- `read_posix_identities`. It has no second table read, it is exercised by captured fixtures only, and the
  record measured the Windows read. Its ended row keeps today's unread identity.
- `tether.py`, `reap.py`, `census.py`, `procmon-hook.js` and the template conf. `tether.py#run_end`
  already reads a target with no verdict as gone or changed, and is not edited.
- Any change outside the process-monitor kit, and any gate ceiling.
- `help/process-cleanup.md`. Its Unsure row already says a process whose environment could not be read
  is named and never ended, and no help page names `owner.py --print`.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-8` — the `trap '' HUP` first line of `MSYS_BODY`, and the
  `BASH_ENV` staging of `test_a_shell_read_survives_sighup`, which S7 extends
- **consumes-from** `TOOL-aTetheredBrood-18` — `read_settled`, `REREADS` and the row shape of
  `check_rereads`, which S5 and S6 extend
- **hands-off** external — the sender of the SIGHUP, carried by the ask this unit advances; the record's
  canary is to be run through a full bar before anything beyond the retry is decided

## 4. Design

### Where the code was read

At `8777b65e`, the run branch's head. The blobs are `owner.py` `82f3e897`, `leak_shapes.py` `7f1efed8`,
`selftest.py` `04ed7b60` and `tether.py` `09f45c2e`, all under `tools/process-monitor/`.

### Item 1, A2: a row that ended during the read has no identity and no verdict

`read_identities` takes a second process table after both reads, and a row that is not in it at its
first start gets `build_identity()`, whose source is `unread` (`tools/process-monitor/owner.py@82f3e897:683`).
Rule 8a then answers UNSURE `no reader's answer for its environment could be taken`
(`tools/process-monitor/owner.py@82f3e897:894`). The record's red member, `nohup.exe` 31132, was such a row:
it was gone at the read's end, 4.79 s after the member list was taken (PINNED, the record). The reader did
answer. The process had ended.

The arm splits in two:

```python
        if pid not in later or (row["start"] is not None and later[pid] != row["start"]):
            del out[pid]  # it ended during the read; derive_ownership gives it no verdict
            continue
        if later[pid] != row["start"]:
            out[pid] = build_identity()  # its start was refused, and nothing says this is the same process
            continue
```

A pid absent from the second table ended, whatever its start was. A known start that differs is a reused
pid, so the first process ended too. A start that was refused at the first read and reads now proves
nothing, so it keeps today's answer.

`derive_ownership` defaults a missing identity to `build_identity()`
(`tools/process-monitor/owner.py@82f3e897:792`). That line stays, so the whole judgement runs as today,
with the ended row in the table as an unread row. The new step is the last one before `return out`:

```python
    for pid in table.keys() - identities.keys():
        del out[pid]  # it ended during the read: judged as unread above, so it still held what stands under it
```

The row is dropped only after the judgement, and that order is the safety argument. An unread row is
UNSURE or a stub, and closing step 2 holds every LEFTOVER under an UNSURE ancestor
(`tools/process-monitor/owner.py#derive_ownership`). So the ended row still protects its tree exactly as it
does today. Taking the row out of `table` instead would make `derive_owner_state` read an ended owner as
GONE. That would turn its session's rows LEFTOVER, which is more ending, and AC2 reds on it.

`render_ownership` indexes `verdicts` by every row (`tools/process-monitor/owner.py@82f3e897:973`). It
skips a row with no verdict, and its summary's `%d row(s)` counts `len(verdicts)`, so the five tallies add
up to it.

The other readers of the verdicts were read against a missing key:

| reader | what a missing verdict does |
|---|---|
| `tether.py#derive_targets` and `tether.py#derive_counts` | they iterate `verdicts.items()`, so the row is no target and no count |
| `tether.py#run_end` | `verdicts.get(pid, (None, None))`, then `already gone` when its handle shows it ended, else `changed` (`tools/process-monitor/tether.py@09f45c2e:453`); nothing is ended |
| `leak_shapes.py#Fixture.check_verdicts` | `got` keeps members present in `verdicts` alone; S5 adds the red for one the job still lists |
| the census selftest's live arms | each indexes identities of fixtures alive past the read, or its own pid |

The record's rejecting test asked for a selftest that wants a verdict for a row that ended mid-read. None
exists: `build_owner_fixture` and `build_owner_tree` give every row an identity, and `render_ownership` is
the only reader that indexes by row.

### Item 1, A1: a member a later read lacks is dropped once the job no longer lists it

`read_settled` keeps a member's earlier answer when a re-read lacks it
(`tools/process-monitor/leak_shapes.py#read_settled`). The record's two re-reads, at 5.26 s and 5.59 s, left
the ended member at its stale UNSURE (PINNED, the record). The function gains the job's member read and one
pass after the reads:

```python
# leak_shapes' own word for a member no read judged; never an owner verdict.
UNJUDGED = "UNJUDGED"


def read_settled(read, members, tick, listed, turns=REREADS):
    """`read()`'s `(verdicts, identities)`, each member UNSURE for an unread environment read again,
    at most `turns` times, `tick` seconds apart. `listed()` is the job's `{pid: (start, image)}`, read once
    after the reads. A member a later read lacked is dropped when the job no longer lists it at its start,
    and keeps its earlier answer while it does. A member no read judged that the job still lists answers
    UNJUDGED."""
    verdicts, idents = read()
    lacked = set()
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
                lacked.discard(p)
            else:
                lacked.add(p)
    now = listed()
    for p, (start, _image) in members.items():
        here = now.get(p, (None,))[0] == start
        if p in lacked and not here:
            verdicts.pop(p, None)
            idents.pop(p, None)
        elif p not in verdicts and here:
            verdicts[p] = (UNJUDGED, None, "no read judged it, and the job still lists it")
    return verdicts, idents
```

`check_verdicts` passes `self.oracle.read_members` as `listed`. That read is the job's own list less the
helpers and the console hosts (`tools/process-monitor/leak_shapes.py#JobOracle.read_members`), with the
start in the unit `members` already carries. Nothing else in `check_verdicts` moves, so an `UNJUDGED`
member reds through `wrong` with its reason in the message.

The `UNJUDGED` answer is the record's rejecting test for A2 and A1, an 8a member the job still lists at the
read's end, made permanent in the leg. Without it, a live member wrongly left without a verdict would
drop out of `got` silently, and a green leg would be an empty population read as coverage.

### Item 2, D1: a lone `<defunct>` environment is no environment

A Git Bash process that does not answer Cygwin's environment request reads `<defunct>` from
`/proc/<pid>/environ` (PINNED, the record, 1 of 1 suspended target, by its reading of Cygwin's
`format_process_environ`). `mapfile` makes that one element (`tools/process-monitor/owner.py@82f3e897:454`),
so the row prints count 1 with no names. The join reads count 1 as an answered environment naming no
owner (`tools/process-monitor/owner.py@82f3e897:696`). With a nearly empty Windows block the row falls to
rule 1, FOREIGN, rather than UNSURE. `MSYS_BODY` gains one line after the `mapfile` line:

```bash
  [[ ${#t[@]} == 1 && ${t[0]} == '<defunct>'* ]] && t=()
```

The count is then 0, so `read_identities` reads the Git Bash image `unread`, and rule 8a answers UNSURE.
An environment entry is `NAME=VALUE`, and no variable name begins with `<`. The trailing `*` admits any
bytes after the marker. A real environment misread here would only read UNSURE, which ends nothing.

The record says nothing is ended by today's reading, and that holds for a row under no leftover. Under a
LEFTOVER, closing step 3 joins only FOREIGN rows into the end, and a FOREIGN row whose evidence is whole
joins as LEFTOVER (`tools/process-monitor/owner.py#derive_ownership`). An unanswering child of a leftover
reads UNSURE under D1, so step 3 passes it by.

### Item 3, B3: one more shell at once on exit 256 alone

A native parent sees signal 1 shifted eight bits for a Git Bash child ended by SIGHUP, so exit 256 is a
hangup (the record, by Cygwin's `pinfo::exit`). Git's `bin/bash.exe` is native, so the first Cygwin process
always has a window before `trap '' HUP` runs, and a hangup inside it ends the read. `run_shell` raises
`"%s: exit %s"` and keeps no code (`tools/process-monitor/owner.py@82f3e897:511`). It now sets the exit on
the refusal it raises:

```python
        if proc.returncode != 0:
            refused = OwnerRefused("%s: exit %s" % (argv[0], proc.returncode))
            refused.exit = proc.returncode
            raise refused
```

`read_msys_identities` asks once more on that code alone:

```python
# A native parent reads a Git Bash child a hangup ended as signal 1 shifted eight bits.
HUP_EXIT = 1 << 8


def read_msys_identities():
    """Every Git Bash process by winpid, through one bounded shell, started once more when a hangup ended
    it. Raises OwnerRefused."""
    bash, refusal = resolve_shell()
    if not bash:
        raise OwnerRefused(refusal)
    argv = [bash, "-c", MSYS_BODY]
    try:
        text = run_shell(argv, SHELL_BOUND_S)
    except OwnerRefused as exc:
        # The shell has a window before `trap '' HUP`, and what sends the hangup is unknown
        # (TOOL-aTetheredBrood-19). One more start; a second hangup is blind and names exit 256.
        if getattr(exc, "exit", None) != HUP_EXIT:
            raise
        text = run_shell(argv, SHELL_BOUND_S)
    return parse_msys_identities(text)
```

The comment above `MSYS_BODY` drops "and what sends it is unknown" for one sentence: a hangup before the
trap line ends the read, and the read starts once more. It gains a second sentence for D1's line.

The second start takes its own `SHELL_BOUND_S`. A shared deadline could end the second shell by timeout and
blind it with `did not answer`, which the brief rules out: a second 256 names 256. A 256 can only arrive
before the trap line, so the first shell costs its start-up alone.

### The staged rows

`check_rereads` drives `read_settled` over a stub read, with a `0.05` s tick. A source `absent` makes the
stub answer `{}, {}`, and each row also names what its stub `listed` answers:

| row | the stub's reads | job lists 7 | turns | wanted | reads |
|---|---|---|---|---|---|
| `settles` | unread, then windows | yes | `REREADS` | LEFTOVER | 2 |
| `stays-blind` | unread on every read | yes | `REREADS` | UNSURE | `1 + REREADS` |
| `break` | unread, then windows | yes | 0 | UNSURE | 1 |
| `ended` | unread, then absent | no | `REREADS` | no verdict | `1 + REREADS` |
| `lacked-listed` | unread, then absent | yes | `REREADS` | UNSURE | `1 + REREADS` |
| `unjudged` | absent | yes | `REREADS` | `UNJUDGED` | 1 |

A row prints the verdict as `verdicts.get(7, ("no verdict",))[0]`. Each row still wants every gap between
reads at least one tick.

`test_an_ended_row_has_no_verdict`, pure and live:

- Over `build_owner_fixture` and over `build_owner_tree`, for every pid, `derive_ownership` with that
  pid's identity taken out equals `derive_ownership` with it set to `owner.build_identity()`, less that pid.
  `render_ownership` over the first prints no line for the pid, and its summary counts one row fewer.
- On Windows, a sleeper this arm starts in `build_kill_job`'s job is in a table read, is ended and waited
  for, and `read_identities` over that table holds no identity for it while it holds this process's own.

`test_an_unanswering_shell_reads_unsure`, live, on Windows with a Git Bash, every process in one
`build_kill_job` job before it starts another, as `run_gated` does:

- A Git Bash `exec /usr/bin/sleep 120`, started with `derive_scrubbed_env` plus a session id and this
  process's pid as `CLAUDE_PID`. A registry names that pair with this process's own start. The sleeper is
  found in `read_msys_identities` by the msys pid it echoed.
- Running, the read names its session, and its verdict is neither FOREIGN nor 8a.
- Suspended through `NtSuspendProcess` on a `0x0800` handle, `read_msys_identities` gives it count 0, and
  `read_identities` with `derive_ownership` reads it `unread` and UNSURE with an `8a` reason. It is resumed
  in a `finally`.

`test_a_shell_read_survives_sighup` gains three rows after its five. Each `BASH_ENV` file appends one line
to a count file, under `tmp` with forward slashes, on every reader start, then:

| row | the `BASH_ENV` file sends | wanted | starts |
|---|---|---|---|
| hangup each start | `kill -HUP $$` on every start | `exit 256` | 2 |
| hangup first start | `kill -HUP $$` when the count file holds one line | rows answered | 2 |
| terminate each start | `kill -TERM $$` on every start | `exit 3840` | 1 |

A `BASH_ENV` file is sourced before the `-c` string, so before the trap line, which is what the record
says the real window is.

### What the arms and criteria do not check

- Who sends the hangup. A retry that answered leaves no trace, because `owner.py` writes nothing, so how
  often it fires is not measured. The ask carries both.
- A hangup that arrives twice in a row, other than as the staged red.
- `bar-stopped`'s 8a members, which the record could not reproduce, and `post-merge-detached`, whose
  launcher leaves the job by design.
- An empty environment of a live answering process. The record saw none in 13 reads under load (PINNED).
- The POSIX half.
- The load runs prove the fix only as far as three green runs can. The base read `nohup` red in 2 of 6
  in-process runs under the same load (PINNED, the record).

### Inventory

| identifier | where | what |
|---|---|---|
| `HUP_EXIT` | `tools/process-monitor/owner.py` | 256, the exit a hangup leaves |
| the `exit` attribute of `OwnerRefused` | `run_shell` | set on a nonzero exit only |
| `UNJUDGED` | `tools/process-monitor/leak_shapes.py` | the answer of a listed member no read judged |
| `test_an_ended_row_has_no_verdict` | `tools/process-monitor/selftest.py` | the A2 arm |
| `test_an_unanswering_shell_reads_unsure` | `tools/process-monitor/selftest.py` | the D1 arm |

The test names follow the selftest's own `test_` prefix, which `main` discovers by name.

### Rollout

The change lands live, not behind a switch. Three of the four changes move a row toward no verdict or
UNSURE, and both answers end nothing. The fourth, B3, returns a read the code already trusts when the
first shell answers. An unread row's protection of its tree is kept by construction, and AC2 reds on its
loss.

### Migration

None. No stored record, conf key or file format moves.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/leak_shapes.py`
- `tools/process-monitor/selftest.py`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write` for the two new arms

Also this unit's acceptance ledger in this build's `build/` folder.

### Alternatives rejected

- **The ended row taken out of the table before the judgement**: an ended owner then reads GONE, and its
  session's rows turn LEFTOVER.
- **The verdict dropped inside each caller**: three callers, `owner.py#main`, `tether.py#build_readers` and
  `Fixture.read_verdicts`, would each repeat the rule.
- **A second source word such as `gone`**: it adds a member to the source vocabulary that `READ_SOURCES`,
  the render's counts and every rule would have to answer for, to carry what an absent key already says.
- **The retry matched on the refusal's text**: a reworded message would turn it off silently.
- **One deadline shared by both shells**: a second shell can then be blind by timeout and not name 256.
- **A re-read for a member no read judged**: if A2 is right it never happens, and if it is wrong the leg
  should red.

## 5. Production-readiness checklist

- security — no new input, write path or surface; the shell keeps only the three names; the second start
  is the same argv in the same kind of job; no change makes a row easier to end
- perf / scale — B3's worst case is two shells, 40 s (DERIVED, twice `SHELL_BOUND_S`), and the first one
  costs its start-up alone; D1 is one test per row inside the shell's loop; A1 reads the job once per
  `check_verdicts`
- error / empty / loading states — a second 256 is blind and named; a member set the reads leave empty
  still reds `no member`; an `UNJUDGED` member reds with its reason
- observability — the blind line names exit 256 when both starts fail; a retry that answered leaves no trace,
  stated in §4
- risks — the read decides what is ended, so the diff goes to an adversarial review before the bar, as the
  brief requires; the dangerous form of A2, the row taken out of the table, is the one AC2 reds on
- testing — each item has a staged red: an ended sleeper, a suspended Git Bash target, a staged hangup and
  three stub rows; the load runs are evidence rather than proof, as §4 says
- migration — none; no stored data or conf key moves
- user docs — N/A: `help/process-cleanup.md` already says an unsure process is one whose environment could
  not be read and is never ended, and the one output that moves, `owner.py --print`, is named by no help page

## 6. Acceptance criteria

Each probe runs the kit's own code from the repository root on node a, which has a Git Bash. Each one ends
only what it started, in a kill-on-close job, with the session's `CLAUDE_` and `PROCMON_` keys scrubbed.
The arm criteria call one arm directly:

```bash
arm() { python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import selftest as s; s.init_owned_tempdir(); getattr(s, sys.argv[1])(); sys.exit(1 if s.FAIL else 0)" "$1"; }
```

- **AC1** — When the probe below runs, it prints `ended False False self True True`.
  Red when: `read_identities` keeps `build_identity()` for the ended row, as at `8777b65e`, and the probe
  prints `ended True True`, the ended sleeper read UNSURE `8a`. That is the record's measured defect.

  ```bash
  python - <<'EOF'
  import ctypes, os, subprocess, sys
  sys.path.insert(0, "tools/process-monitor")
  import owner
  job = owner.K32.CreateJobObjectW(None, None)
  limit = (ctypes.c_ubyte * 144)()
  ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(ctypes.c_ulong))[0] = 0x2000
  owner.K32.SetInformationJobObject(job, 9, limit, 144)
  env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE_", "PROCMON_"))}
  gone = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(300)"], env=env)
  assert owner.K32.AssignProcessToJobObject(job, int(gone._handle))
  rows = owner.read_process_table()
  gone.kill(); gone.wait(30)
  idents, blind = owner.read_identities(rows)
  verdicts = owner.derive_ownership(rows, idents, {"blind": [], "sessions": [], "launchers": []},
      {"common_dir": owner.derive_repo_common(os.getcwd()), "keep": (), "self": os.getpid()}, blind)
  owner.render_ownership(rows, idents, verdicts, blind)
  print("ended", gone.pid in idents, gone.pid in verdicts, "self", os.getpid() in idents, os.getpid() in verdicts)
  owner.K32.CloseHandle(job)
  EOF
  ```

- **AC2** — When `arm test_an_ended_row_has_no_verdict` runs, it prints
  `ok   test_an_ended_row_has_no_verdict` and exits 0.
  Red when: the drop at the end of `derive_ownership` is taken out, and the arm names every pid of both
  fixtures. Red too when the ended row is taken out of `table` instead, and the pure half names the pids
  whose verdict moved, owner 100's rows among them.
- **AC3** — When
  `python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import leak_shapes; print(leak_shapes.check_rereads())"`
  runs, it prints six `reread` lines, each ok. `ended` reads no verdict after 3 reads, `lacked-listed` reads
  UNSURE after 3 and `unjudged` reads `UNJUDGED` after 1, and the list holds no red.
  Red when: the drop of a lacked member is taken out of `read_settled`, and `ended` prints `RED` reading
  UNSURE after 3 reads. Red too when the `UNJUDGED` branch is taken out, and `unjudged` prints `RED` reading
  no verdict.
  figure: DERIVED, the read counts are `1 + REREADS` and 1.
- **AC4** — When the probe below drives `Fixture.check_verdicts` over a stub read that judges member 8
  LEFTOVER and gives member 7 no verdict, while the stub job still lists both, it prints a `RowRed` naming
  `7 sleep UNJUDGED`.
  Red when: `check_verdicts` does not pass `self.oracle.read_members` to `read_settled`, or the `UNJUDGED`
  branch is taken out, and the probe prints `judged ok`.

  ```bash
  python - <<'EOF'
  import os, shutil, sys, tempfile, types
  sys.path.insert(0, "tools/process-monitor")
  import leak_shapes as L
  fix = L.Fixture.__new__(L.Fixture)
  fix.root, fix.print_line = tempfile.mkdtemp(), print
  shutil.copy("tools/process-monitor/process-monitor.template.conf", os.path.join(fix.root, ".process-monitor.conf"))
  members = {7: (1, "sleep"), 8: (2, "sleep")}
  fix.oracle = types.SimpleNamespace(read_members=lambda: dict(members))
  fix.read_verdicts = lambda: ({8: ("LEFTOVER", None, "6a probe")}, {8: {"source": "windows"}})
  try:
      fix.check_verdicts("LEFTOVER", members); print("judged ok")
  except L.RowRed as exc:
      print("RowRed:", exc)
  EOF
  ```

- **AC5** — When `arm test_an_unanswering_shell_reads_unsure` runs, it prints
  `ok   test_an_unanswering_shell_reads_unsure` and exits 0: the suspended sleeper reads count 0, `unread`
  and UNSURE `8a`, and the running one names its session.
  Red when: the `<defunct>` line is taken out of `MSYS_BODY`, and the suspended sleeper reads count 1 with
  no session, as the record measured.
  figure: the suspended count 1 is PINNED, the record, 1 of 1 target. Its FOREIGN verdict is DERIVED from
  the join and the comment that a Git Bash image's own Windows block is nearly empty, and the main loop
  observes it at the base.
  cost: a few seconds; each suspended target slowed a read by about 1.6 s (DERIVED, the record).
- **AC6** — When `arm test_a_shell_read_survives_sighup` runs, it prints
  `ok   test_a_shell_read_survives_sighup` and exits 0, its three new rows reading `exit 256` after 2
  starts, rows answered after 2, and `exit 3840` after 1.
  Red when: `read_msys_identities` raises on the first 256, and the first-start row reads `exit 256` after 1
  start.
- **AC7** — When the load wrapper below runs, each of its three runs prints `exit 0`.
  Red when: the base's `owner.py` and `leak_shapes.py` are run under it, and a run reds `nohup` on a member
  read UNSURE `8a`. The base did so in 2 of 6 in-process runs under this load, so three green runs are
  evidence rather than proof.
  figure: PINNED, 2 of 6, the record, node a, 2026-11-27.
  cost: at most 27 min (DERIVED, three runs times `RUN_WALL_S`, 540 s), and the load slows every other
  session on the node.
  permission: the main loop runs it, and only while no other session's bar or lander runs on node a.

  ```bash
  python - <<'EOF'
  import ctypes, os, subprocess, sys
  from ctypes import wintypes
  K = ctypes.WinDLL("kernel32", use_last_error=True)
  K.CreateJobObjectW.restype = K.GetCurrentProcess.restype = wintypes.HANDLE
  K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
  K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
  job = K.CreateJobObjectW(None, None)
  lim = (ctypes.c_ubyte * 144)()
  ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000  # kill on close, no breakaway
  assert K.SetInformationJobObject(job, 9, lim, 144) and K.AssignProcessToJobObject(job, K.GetCurrentProcess())
  env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE_", "PROCMON_"))}
  bash = "C:/Program Files/Git/usr/bin/bash.exe"
  load = [subprocess.Popen([sys.executable, "-c", "while 1: pass"], env=env) for _ in range(16)]
  load += [subprocess.Popen([bash, "-c", "while :; do /usr/bin/true; done"], stdin=subprocess.DEVNULL, env=env)
           for _ in range(8)]
  for turn in (1, 2, 3):
      done = subprocess.run([sys.executable, "tools/process-monitor/leak_shapes.py", "--shape", "nohup",
                             "bar-stopped", "bar-wall"], env=env, capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
      print("load run %d: exit %d" % (turn, done.returncode), flush=True)
      if done.returncode:
          print(done.stdout[-3000:], flush=True)
  for p in load:
      p.kill()
  EOF
  ```

- **AC8** — When `grep -n 'ended during the read' tools/process-monitor/owner.py tools/process-monitor/leak_shapes.py`
  runs, it prints one line inside each module docstring, and
  `grep -n 'defunct' tools/process-monitor/owner.py` prints the comment line above `MSYS_BODY` and the body's
  own line.
  Red when: either docstring is left as it stands, and that file prints nothing.

## 7. Gates

The kit's suites are held, so the main loop runs them directly at the close. The diff goes to an
adversarial review first, because the read decides what is ended. Also at the close, the main loop runs the
leg's own argv, `--check` in place of `--shape` and its names, under AC7's load wrapper: three runs, each
green. That is the brief's whole-catalogue criterion. It is not a criterion here, because a gate leg's own
run is not an acceptance observation.

`process-monitor census selftest` · `leak shapes (every leftover ends within its bound)` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC2 · `test_an_ended_row_has_no_verdict` over a copy of `owner.py` without the drop, then one that takes the row out of the table · none
New arm: tools/process-monitor/selftest.py · covers AC5 · `test_an_unanswering_shell_reads_unsure` over `owner.py` at `8777b65e`, whose body keeps the `<defunct>` entry · none
New arm: tools/process-monitor/selftest.py · covers AC6 · the three new rows of `test_a_shell_read_survives_sighup` over `owner.py` at `8777b65e`, which raises on the first 256 · none
New arm: tools/process-monitor/leak_shapes.py · covers AC3 · the `ended` and `unjudged` rows over a copy of `read_settled` without the drop and without the `UNJUDGED` branch · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-27 · initial draft.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "retry a git bash shell read once when it exits 256 from SIGHUP before its trap"`
  and `python tools/codebase-map/reuse_lookup.py "a process that ended during the identity read gets no verdict instead of unread"`
  ranked generic readers only, none in the process-monitor kit. No existing seam fits beyond the ones this
  unit extends: `owner.py#read_identities` and `owner.py#derive_ownership`, which own the identities and the
  verdicts; `owner.py#run_shell` and `owner.py#read_msys_identities`, which own the shell and its exit;
  `MSYS_BODY`; `leak_shapes.py#read_settled` and the row shape of `leak_shapes.py#check_rereads` from
  TOOL-aTetheredBrood-18; and the `BASH_ENV` staging of `test_a_shell_read_survives_sighup` from
  TOOL-aTetheredBrood-8. The arms reuse `build_kill_job`, `run_gated`, `derive_scrubbed_env`, `check_until`,
  `build_owner_fixture` and `build_owner_tree`. The task's other reuse names, `census.py`, `scope.py`,
  `reap.py`, the hook, `scratch-guard.js`, the runner's teardown reap and the process ledger, hold no part of
  the identity read and are not edited.
- `python tools/memory-recall/query.py` returned TOOL-aTetheredBrood-19's ask, unit 8's spec and this unit's
  own brief and research record, and nothing that disagrees with the code read at `8777b65e`.
- Recall terms used: `SIGHUP exit-256 git-bash MSYS_BODY read_identities unread 8a defunct environ read_settled reread blind`
