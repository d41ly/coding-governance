# TOOL-dLightToll-4 — the packet door answers the packet's git reads from one process and starts its asks read first

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-4-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-4-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-4-deviation-1.md](../build/2026-12-20-build-TOOL-dLightToll-4-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-4-deviation-2.md](../build/2026-12-20-build-TOOL-dLightToll-4-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-4-widen-1.md](../build/2026-12-20-build-TOOL-dLightToll-4-widen-1.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-5 TOOL-dLightToll-6 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/chain-packet.py --check` still spawns one git process per record the packet's run-kind read
opens at a run's base, and it waits for the index generator's open asks only when it reaches them.
Answer those git calls from one `cat-file --batch` process and start the asks child at the outset, so
a packet check stops paying for process starts and every byte it prints stays the instrument's own.

## 2. Scope (IN)

Below, "the door" is `tools/chain-packet.py` and "the instrument" is the packet instrument it runs.

- **S1** — The run reads. `set_reads` puts a stand-in at the standard library's `subprocess.run`, for
  the door's process alone. It answers two git calls from one `history_store.BatchReader`:
  `git -C <dir> show <sha>:<path>` and `git -C <dir> rev-parse --verify --quiet <sha>^{commit}`.
  Observed by AC1 and AC2.
- **S2** — The answer rule of §4. The stand-in answers only a call whose shape, keywords, directory and
  object it can answer byte for byte, and hands every other call to the real `subprocess.run`
  untouched. Any error while it answers is such a hand-over. Observed by AC3.
- **S3** — The asks read. `set_reads` starts the instrument's own `--asks` command before anything
  else, and gives the child's exit status, stdout and stderr to the one call that asks for exactly that
  command. Observed by AC1 and AC4.
- **S4** — Ending what the door started. At exit the door closes the batch process, and kills and reaps
  an asks child nobody read. Observed by AC5.
- **S5** — The switch-off. With a variable of `tree_lib.GIT_ENV_LEAKS` set, or with `history_store.py`
  failing to load, the run reads are not installed and one stderr line says so. Observed by AC6.
- **S6** — The door's docstring states the four reads it answers, the rule of S2, and what it does not
  check. NOT OBSERVED by a criterion: it is prose, and the closing review reads it.
- **S7** — The arms of §7 in `tools/chain-packet.test.sh`. NOT OBSERVED by a criterion: AC3 to AC6 make
  the same observations directly, and the main loop sees each arm red and then green at the close.

## 3. Non-goals (OUT)

- Any byte of an instrument under `memory/builds/dClosedLoop/build/`, of
  `memory/builds/dTrackedAtlas/build/`, or of `INSTRUMENT_BLOBS`.
- `tools/memory-tree/history_store.py`. The door uses `BatchReader` as it stands.
- `--parity` and its output line. Its first render must stay the instrument's own, unassisted.
- The other git calls of a render: each `ls-tree`, `log`, `diff` and `HEAD:<path>` read stays a process.
- Any stored answer. The door keeps nothing between runs.
- The parent read `read_git`, which no call reaches at today's schedule blob. Removing it is not needed
  here.
- Which packets the checker renders, and how many at once. That is the dispatch check's unit.
- A flag or variable that turns the batching on or off.

### Edges

- **consumes-from** external — the three instruments at the blobs `INSTRUMENT_BLOBS` names. A moved one
  turns every shortcut off, as today.
- **hands-off** external — the main loop's timing of a whole dispatch, taken once the build's last unit
  is in. This unit alone does not reach the build's bound.

## 4. Design

### What the code does today

| Fact | Where |
|---|---|
| The door rebinds names inside two loaded modules, so a call made from any other module is not seen | `tools/chain-packet.py#set_reads` |
| The parents' state comes from the chain derivation, which classes each run by its base | `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py#tree_state` |
| Classing one run reads the build's README, its backlog and each of its specs at the base, one `git show` each | `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py#derive_run_kind` |
| Each base is first checked with a `rev-parse` that captures bytes and reads the exit status alone | `memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py#run_git_ok` |
| The derivation changes the working directory while it loads its kits | `memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py#load_kits` |
| The asks are read once per render, by a child whose print modes write no file | `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py#read_asks`, `tools/memory-tree/gen_build_index.py#cmd_asks` |
| A batch reader restarts a dead process once, then answers by single spawns, and runs its git less the leak variables | `tools/memory-tree/history_store.py#BatchReader` |

A trace of one `--check dLinkedLibrary` at the base counted 834 such `git show` calls and 33 such
`rev-parse` calls among 979 child processes (PINNED, 2026-12-20). All of them came from the
main thread.

### The order inside `set_reads`

1. Start the asks child (S3).
2. Rebind `packet.subprocess` as today. Its `run` gains the asks answer ahead of its fall-through.
3. Read the leak variables as today. With one set, print the notice and return.
4. Rebind `schedule.git` as today.
5. Load `history_store.py` from the folder `tree_lib.py` was loaded from, and put the stand-in at
   `subprocess.run`.

`check_parity` calls `set_reads` only after its first render, so that render runs the instrument's own
processes. It clears the packet's two caches before the second, and no other cache on this path holds
a git answer: a trace of `--parity dLinkedLibrary` saw the second render make all 834 `git show` calls
again (PINNED, 2026-12-20). Parity therefore compares batch answers with git's.

### The answer rule

The reader is opened on the absolute path of the directory the door runs in, taken inside
`set_reads`, because the derivation changes the working directory later. The stand-in answers when
every row holds.

| Part | Admitted |
|---|---|
| Positional arguments | one, a `list`; a tuple is handed over |
| Show form | `["git", "-C", <dir>, "show", "<40 hex>:<path>"]`, the path not opening with `./` or `../` and holding no line break and no NUL |
| Commit form | `["git", "-C", <dir>, "rev-parse", "--verify", "--quiet", "<40 hex>^{commit}"]` |
| Directory | `os.path.samefile(<dir>, <the reader's directory>)` |
| Keywords | none outside `capture_output`, `text`, `encoding`, `errors`, `env` and `timeout`; `capture_output` is True and `env` is absent or None |
| Text mode | `text` is True and `encoding` is `"utf-8"` |
| Bytes mode | `text`, `encoding` and `errors` each absent or falsy |
| Object | the reader answers, with type `blob` for the show form and `commit` for the commit form |

A call in neither mode is handed over, since an `encoding` with no `text` also switches the real call
to text. A path holding a NUL is handed over because `git cat-file --batch` cuts its question at the
NUL and answers the shorter path, where the real call raises `ValueError`.

The answer is `subprocess.CompletedProcess(args, 0, out, err)`:

- `out` is the blob's bytes, or the commit's id and a line feed.
- In text mode `out` is decoded with the call's own `errors`, `strict` where none is given, and then
  CRLF and a lone CR each become LF, which is what `text=True` gives. Where the decode raises, the call
  is handed over, so the real call fails in its own way.
- `err` is empty, of the same type as `out`.

A missing path, a tree, a short sha and a `HEAD:` operand are all handed over, so git's own exit status
and stderr are the ones the caller reads.

One lock is held around the reader's question and answer, because the protocol is one stream and a
module the instrument loads may run git from more than one thread. The stand-in keeps the real `run`
it replaced and calls that for every hand-over. The reader's own single spawns pass an `env`, so they
are handed over and never loop.

### The asks child

The command is `read_asks`'s own: the running Python, the path of `gen_build_index.py`, then
`--asks --build dClosedLoop --json`. `set_reads` derives that path from where `tree_lib.py` was
loaded, relative to the folder holding the tool root, and never spells it. The
`install-prefix (shipped surface)` gate bans a spelled kit path in any file under the tool root, the
door included. The child is started with both streams piped, `text=True`, `encoding="utf-8"` and
`env=packet.UTF8`, as `read_asks` runs it. The comment beside the packet role in `INSTRUMENT_BLOBS`
gains this command, its path written with the `<prefix>` token, and its keywords as a reliance point.

The child's answer is given when the argument list equals that command and the keywords equal
`read_asks`'s own four. It is given once. A second such call, a call that differs in anything, and a
child that failed to start each run the real command.

The child inherits the same environment either way, so it starts whether or not a leak variable is set.

### Ending the two processes

`set_reads` registers one `atexit` function. It calls the reader's `remove`, and where the asks child
was not read it kills it, waits for it and closes its pipes. A refusal before the asks are read, such
as a slug outside the chain, then costs no wait. `atexit` covers the schedule instrument's `sys.exit`
and a caller that uses `set_reads` without `main`, as the suite's CP8 probe does.

### The notices

Both go to stderr, one line each:

```
chain-packet: <NAME>[, <NAME>] set, so the parent specs and the run reads are read by the instrument's own git
chain-packet: history_store.py did not load (<type>), so the run reads are read by the instrument's own git
```

### What it does not check

- A change to `BatchReader`'s own reading, which no blob binds. The suite's arm and `--parity` see it.
- git's stderr on a call that succeeds, such as a warning that a ref is named like a sha. The answer's
  is empty, and no reader of these calls looks at it on success.
- The tree moving during a run. The asks are read at the start and the rest after, as two processes
  already read it at two moments.
- A repository whose ids are not 40 hex digits. Every instrument reads as moved there.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `build_batched_run` | function, returns the stand-in over a reader and the real `run` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `run_batched` | function, the stand-in itself | the same (`--suggest`: OK) |
| `read_batched_answer` | function, the answer or None | the same (`--suggest`: OK) |
| `remove_asks_child` | function, registered with `atexit` | the same (`--suggest`: OK) |
| `SHOW_SPEC`, `COMMIT_SPEC`, `READ_KEYS` | module constants | none |

### Files touched (estimate)

- `tools/chain-packet.py`
- `tools/chain-packet.test.sh`
- `memory/map/generated/symbols.json`, re-rendered because the door gains functions

### Alternatives rejected

- **Rebind `run_git` inside each loaded module.** The derivation loads its own copy of the deviations
  module from a file the door does not pin, so the door would rely on that file's internals. The
  stand-in relies on the shape of a git call alone.
- **Read every wanted blob ahead in one batch.** The door would have to derive the run bases and the
  spec paths itself, a second copy of the derivation.
- **The prototype's stand-in as it is.** It raises on a blob that does not decode under `strict`, where
  the real call does not raise in the caller. Its commit form checks neither the other keywords nor
  `encoding`, so a text call can get bytes. It compares the directory with the current one, which the
  derivation changes, and it leaves an unread asks child running.

## 5. Production-readiness checklist

- **security** — No new write path and no new input. The stand-in reads objects of the repository the
  caller named, and the asks child is a command the instrument already runs.
- **perf / scale** — One process for the run reads in place of one each. `--check dLinkedLibrary`, one
  run each on node d: 9.7 s for a scratch build of this rule, 30.1 s for the base (PINNED, 2026-12-20).
  The base's count grows with each chain run and each spec at its base.
- **error / empty / loading states** — A dead batch process is the reader's to restart. Every other
  failure is a hand-over to git. An empty blob is an answer.
- **observability** — The two notices above. A run with no `chain-packet:` line on stderr used every
  shortcut.
- **risks** — The stand-in sits at a process-wide name, as `tools/check-spec-tokens.py#run_traced`
  already does in its own process. A module that bound `run` at import keeps the real one and is only
  slower.
- **testing** — The two arms in §7, and `--parity` on a live chain build.
- **migration** — None.
- **user docs** — N/A — no page under `help/` names the door, and its usage does not change.

## 6. Acceptance criteria

The probes are Python run from the worktree root with no `GIT_*` variable set, each loading the door by
path as the suite's CP8 probe does. A probe that counts processes wraps `subprocess.Popen` and records
each argument list. "The base's door" is the file at `5de5f342:tools/chain-packet.py`, saved in the
run's scratchpad and loaded with its `HERE` set to the tree's `tools/` folder.

- **AC1** — When `python tools/chain-packet.py --check dLinkedLibrary` runs, its stdout and exit status
  equal those of the base's door on the same tree, and its stderr holds no `chain-packet:` line. The
  counting probe sees no process for either admitted form of §4, one `git -C <dir> cat-file --batch`,
  and one `--asks` child, started before any git process `set_reads` or the render starts.
  Red when: the stand-in is not installed, where the base starts one process per call, or the child is
  started when it is asked for.
  - fixture: dLinkedLibrary, a live chain build with a packet in this tree today.
- **AC2** — When `python tools/chain-packet.py --parity dLinkedLibrary` runs, it prints one
  `chain-packet: parity dLinkedLibrary · identical ·` line with a byte count and exits 0.
  Red when: one answered read differs from git's in a byte the packet carries.
  - cost: the instrument's own walk, 856 s on node d (PINNED, 2026-12-20), so it runs in the
    background.
- **AC3** — When a probe hands each row of the table below to the stand-in that `build_batched_run`
  returns and to the real `subprocess.run`, in a scratch repository, every pair agrees on exit status,
  stdout, stderr and their types, or raises the same exception type. Each row is answered from the
  batch or handed over as the table says, by the count of processes started.
  Red when: a row of §4's answer rule is dropped, the CR fold is left out, or a failed decode escapes.

  | Answered | Handed over |
  |---|---|
  | a blob holding CRLF and a lone CR, in text mode and in bytes mode | the same read as a tuple, with `cwd`, with an `env` mapping, or with `encoding` and no `text` |
  | a blob that is not UTF-8, under `errors="replace"` | that blob under no `errors` |
  | an empty blob, one with a byte-order mark, one at a path that is not ASCII | a missing path, a folder, a `./` path, a `HEAD:` operand and a 12-digit sha |
  | a blob through an annotated tag's id | a `-C` naming a subfolder |
  | the commit form for a commit and for a tag's id, in both modes | the commit form for a blob's id, for an absent id, and with `encoding` and no `text` |

  The probe then makes the first answered read again after `os.chdir` to another folder, with `-C`
  naming the repository absolutely, and it is still answered.
- **AC4** — When, in a scratch clone, a tracked build README is left with no status the index generator
  can derive, the door's `--check dLinkedLibrary` prints the line the base's door prints there, opening
  `packet: refused: gen_build_index.py --asks exited 1`, and exits 1. When a probe calls the installed
  `packet.subprocess.run` twice with the asks command, the process count rises on the second call only,
  and both results are equal.
  Red when: the child's status or stderr is dropped, or its output is given twice from a closed pipe.
  - fixture: a clone under the system temp folder's short path, made with `git clone --shared`.
- **AC5** — When `python tools/chain-packet.py --check tNone` runs through the counting probe, it prints
  `packet: tNone is no build of v2's [chain]` and exits 2. An `atexit` function the probe registered
  before loading the door then finds the recorded asks child ended. After AC1's run the same function
  finds the batch process ended.
  Red when: the exit function is not registered, where the recorded process is still running.
- **AC6** — When `GIT_DIR` is set to this worktree's own git directory, the door's `--check
  dLinkedLibrary` prints the stdout it prints without it, its stderr is the one line opening
  `chain-packet: GIT_DIR set`, and the counting probe sees no batch process on the door's reader. When
  the probe makes `load_module` raise for `history_store`, stdout is again the same and stderr is the
  second notice of §4.
  Red when: the stand-in is installed under a leak variable, or a failed load ends the run.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `chain-packet self-test` · `recall floor` · `recall floor arms`

New arm: tools/chain-packet.test.sh · covers AC3 · CP10, the two columns of AC3's table in a scratch repository, the expected results taken from git before the stand-in is installed; staged by removing the keyword row, then by removing the CR fold · `FLOOR_ASSERTIONS` 9 -> 10 (PINNED, `tools/chain-packet.test.sh@85faf684:119`)
New arm: tools/chain-packet.test.sh · covers AC4 AC5 AC6 · CP11, the asks answer given once, the unread child ended, and no reader under `GIT_DIR`; staged by removing the `atexit` registration, then by installing the stand-in ahead of the leak test · `FLOOR_ASSERTIONS` 10 -> 11

`chain-packet self-test` is a held suite. No pass runs it: the main loop sees each new arm red and then
green by a direct check of its probe, and names the suite's run as owed until the owner types a
`slow suites:` line.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLightToll-1-brief` item 4 and the
  prototype in `2026-12-20-build-TOOL-dLightToll-1-baseline`, grounded at `5de5f342`.
- rev-2 · 2026-12-20 · §4 · folds `2026-12-20-build-TOOL-dLightToll-4-deviation-1`, the answer rule's
  show form also hands over a path holding a NUL, and `2026-12-20-build-TOOL-dLightToll-4-deviation-2`,
  the asks child's path is derived from where `tree_lib.py` was loaded, and the comment writes it with
  the `<prefix>` token.

## 10. Reuse audit

The seams extended are `tools/chain-packet.py#set_reads`, which TOOL-aBatchedPacket-1 built to answer
the instrument's reads without moving its bytes, and `tools/memory-tree/history_store.py#BatchReader`,
which the brief's Reuse section names. For a stand-in at the process-wide `subprocess.run` that answers
some calls, no existing seam fits: `tools/check-spec-tokens.py#run_traced` records each call and always
makes it.

Two claims of the records read differently in the code. The baseline calls the packet's `git show`
calls one per revision; the trace shows they come from `derive_run_kind`, one per record at a run's
base. The door's docstring still describes the parent read as live, while the comment beside
`INSTRUMENT_BLOBS` says no call reaches it, and the trace agrees with the comment.

The answer rule was tried in the scratchpad. Over a scratch repository 26 calls (PINNED, 2026-12-20)
each agreed with git, and the batch answered the 10 admitted ones. `--check dLinkedLibrary` then
printed the base's bytes with 867 calls (PINNED, 2026-12-20) answered.

Recall terms used, through `python tools/memory-recall/query.py "how does the chain packet door answer the instrument's git reads in one process" --terms "chain-packet door packet instrument set_reads cat-file batch BatchReader parity asks child git show spawn INSTRUMENT_BLOBS"`:
chain-packet door packet instrument set_reads cat-file batch BatchReader parity asks child git show spawn INSTRUMENT_BLOBS
