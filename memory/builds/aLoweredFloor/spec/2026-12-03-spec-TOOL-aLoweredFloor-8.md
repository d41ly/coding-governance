# TOOL-aLoweredFloor-8 — `--scope-prove` runs its clone clean, bounds every leg it runs, and contains every write it plants

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-2 · base f2bdee7e · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aLoweredFloor-8-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-8-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-prompt-TOOL-aLoweredFloor-8-brief.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-8-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review found three faults in the `--scope-prove` verb of `tools/run-gates/pass_legs.py`.
An exported `GIT_DIR` points its clone's git commands at the graded repository. A leg past its
ceiling reads as a red verdict, and on Windows the ceiling does not stop it. A plant spelled `.GIT`
writes into the clone's git directory. This unit closes items M1, M5, M8 and L1 of review
`2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, on the owner's answer of
2026-12-03 quoted in brief `2026-12-03-prompt-TOOL-aLoweredFloor-8-brief`.

## 2. Scope (IN)

- **S1** — M1. `run_scope_case` builds one environment, the caller's less every name starting
  `GIT_` or `GATE_`, and passes it to its `git clone`, to every `run_git` call and to both legs. Its
  `env` parameter goes, and `run_scope_prove` stops building one. Observed by AC1.
- **S2** — M5 and M8. `run_leg` starts the leg with `subprocess.Popen`, its output going to an
  unnamed temporary file outside the clone, and waits with the row's ceiling. Past the ceiling it
  kills the leg's process tree with `run_tree_kill`, imported from the sibling `regen.py`, then reads
  the file. It returns the word `timeout` as the status, never a number. Observed by AC2 and AC3.
- **S3** — M5. When either leg's status is `timeout`, `run_scope_case` sets `why` to
  `the parent ran past its ceiling` or `the child ran past its ceiling` before any other rule, the
  parent's word first. The per-case line prints `timeout` as that leg's exit. Observed by AC2 and
  AC3.
- **S4** — L1, the early refusal. `run_scope_prove` refuses a plant or append path any component of
  which, case-folded and stripped of trailing dots and spaces, equals `.git`. Observed by AC4.
- **S5** — L1, the resolved refusal. Before each plant or append write, `run_scope_case` raises
  `Refusal` when the target's parent directory, resolved and case-normalised, is not the clone or
  under it, or is the clone's `.git` or under it. The check precedes every `mkdir` and `open`.
  Observed by AC5.
- **S6** — The arms of §7 in `tools/run-gates/run-gates.evidence.test.sh`, and the fixture copies
  that `--scope-prove` now needs: every suite line copying `pass_legs.py` and `profile_bar.py` into
  a fixture also copies `regen.py`. Observed by AC8, and the arms re-observe AC1 to AC5.
- **S7** — `tools/run-gates/README.md` and `help/pass-legs.md` say what changed where they describe
  `--scope-prove`, and the docstrings of `run_scope_case` and `run_scope_prove` state the same.
  Observed by AC6.
- **S8** — `KIT_RUN_GATES_VERSION` and the README's marker move one step, and the kickoff manifest
  is re-stamped. Observed by AC7.
- **S9** — The unit's acceptance ledger answers AC1 to AC8 with what the pass observed, and records
  the §7 arm's run as owed to the owner's slow-suite opt-in. NOT OBSERVED by a criterion: the ledger
  is where criteria are answered, and `memory hygiene (the pass checks)` grades it.

## 3. Non-goals (OUT)

- No change to which pairs are proven, to `tools/run-gates/scope-proof.txt`, to
  `tools/run-gates/scope-cases.json` or to `tools/run-gates/py_reads.py`.
- No change to the runner `tools/run-gates/run-gates.sh` beyond its `KIT_RUN_GATES_VERSION` line.
- No edit of `SCOPE_REASONS`, which unit 10 owns.
- No change to the environment of the verb's own reads of the caller's repository, the
  `git rev-parse`, `git status` and `git ls-files` calls in `run_scope_prove`. They read the tree
  the caller graded, and a hook's `GIT_DIR` names that tree.
- No new copy of `run_tree_kill`, and no change to it or to `regen.py`.
- No proof run of the three real pairs, no bar, no pass leg and no suite run by the pass.

### Edges

none

## 4. Design

### What the code does today

Read at `f2bdee7e`. `tools/run-gates/pass_legs.py` is blob `e524fe40`, the same blob as at
`18ba23293`, where the brief's red observations are pinned.

- `run_git` calls `subprocess.run` with no `env=` (`tools/run-gates/pass_legs.py@e524fe40:355`),
  and so does the `git clone` (`:376`). The legs' environment drops only `GATE_` names, built in
  `run_scope_prove` (`:491`) and passed in as `env`.
- `run_leg` is `subprocess.run(..., stdout=PIPE, timeout=bound)` and maps a timeout to the status
  124 with the partial output (`:362` to `:369`). The case rules at `:405` to `:413` read 124 as a
  red exit.
- The plant writes `mkdir` the parent and write the file (`:382` to `:385`), and the append opens
  the target (`:386` to `:388`), with no check of where the path lands.
- The only plant-path refusal is in `run_scope_prove`: `parts[0] == ".git"` compared exactly,
  beside the absolute, drive and `..` rules (`:455` to `:459`).
- The run-gates kit already bounds a child through a file. `run_command` in
  `tools/run-gates/regen.py@28f415f8:299` uses `tempfile.TemporaryFile` as the sink, `Popen` with
  `start_new_session` off Windows, `wait(timeout=bound)`, then `run_tree_kill` and a read. Its comment
  records the measured failure of a pipe: 6.5 s for `sleep 6 & wait` under a 1 s (PINNED) bound (`:319`).
- `run_tree_kill` is carried inline in `regen.py` (`:276` to `:296`), byte-identical to
  `tools/lib/run_tree_kill.py#run_tree_kill`, whose docstring says a caller bounds itself by a file,
  never by the kill alone, because `taskkill /T` may miss an MSYS descendant.
- `tools/run-gates/leg_factory.py` and `tools/run-gates/product_tests.py` each import `regen` as a
  sibling module, so the import has two precedents in this kit.
- The `GIT_`-prefix drop has two precedents: `tools/run-gates/py_reads.py@4ae8e33b:284` and
  `tools/gate-lint/fork-count.sh@f33b985a:56`.
- Three fixtures run `--scope-prove` and copy four modules beside `pass_legs.py`:
  `tools/run-gates/run-gates.evidence.test.sh@8d8354e2:3672` and `:3763`, and
  `tools/run-gates/run-gates.test.sh` at its scope arm, the line copying `profile_bar.py` into
  `$SOR`. The evidence suite's `FLOOR_ASSERTIONS` reads 372 at `8d8354e2:371`.
- No selftest holds the plant-path refusal today. The brief's "the selftest that holds the
  plant-path refusal" names nothing in the tree, so S6 adds that assertion as new.

### The environment (S1)

`run_scope_case` computes, once, at its top:

```python
env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GATE_"))}
```

The `git clone`, `run_git` and `run_leg` take it as `env=env`. A caller's `GIT_DIR`,
`GIT_WORK_TREE`, `GIT_INDEX_FILE` or `GIT_CONFIG_PARAMETERS` then reaches nothing the verb starts
inside the clone. The legs keep reading no base range, as the `GATE_` drop already gave them.

### The bound (S2, S3)

```python
def run_leg(argv, bound):
    with tempfile.TemporaryFile() as sink:
        proc = subprocess.Popen(argv, cwd=tmp, env=env, stdin=subprocess.DEVNULL, stdout=sink,
                                stderr=subprocess.STDOUT,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            rc = proc.wait(timeout=bound)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            rc = "timeout"
        sink.seek(0)
        return rc, sink.read().decode("utf-8", "replace").splitlines()
```

`run_tree_kill` is imported from `regen` inside `run_scope_prove`, where `measure_legs` and
`profile_bar` are already imported, and handed to `run_scope_case` through its closure or an
argument at the builder's choice. A bound of `None`, a row with no ceiling, waits as today.

The sink lives in the system temp directory and never in the clone, so neither leg sees it. A
descendant the kill misses keeps its handle and goes on running, but it no longer holds the verb.
Its open files in the clone can still defeat the removal, which the existing note line reports.

In `run_scope_case`, the first rule of the `why` chain is new: a `timeout` parent gives
`the parent ran past its ceiling`, else a `timeout` child gives `the child ran past its ceiling`.
The other four rules follow unchanged, and none of them compares against a `timeout` status,
because the chain stops at the first rule that fires. The returned dict carries `timeout` in its
`parent` or `child` field, and the per-case line prints it as it prints a number.

### The containment (S4, S5)

The early refusal in `run_scope_prove` keeps its four rules and widens the `.git` one to every
component: `any(p.casefold().rstrip(". ") == ".git" for p in parts)`. It refuses before any clone is
made, with the existing message.

`run_scope_case` gains a nested `check_contained(path)`, called before each plant's `mkdir` and
each append's `open`:

```python
def check_contained(path):
    where = os.path.normcase(os.path.realpath(path.parent))
    top = os.path.normcase(os.path.realpath(tmp))
    git = os.path.join(top, os.path.normcase(".git"))
    if not (where == top or where.startswith(top + os.sep)) or where == git or where.startswith(git + os.sep):
        raise Refusal(f"case `{case.get('name')}` writes `{path.relative_to(tmp)}` outside the clone's tracked tree")
```

`realpath` resolves the components that exist, so on NTFS a case variant or a short alias of `.git`
resolves to the real directory and is caught by where it lands, not by how it is spelled. The
message prints the path as the case wrote it when `relative_to` cannot express it; the builder
keeps the message free of an exception from that call. A `Refusal` here leaves the clone removed by
the existing `finally` and the record unwritten, since the record is written after every case.

### What this does not check

- The early refusal makes the resolved one unreachable through the verb for every spelling it
  catches. The resolved check is therefore observed by calling `run_scope_case` directly (AC5), and
  no arm stages a short alias, since 8.3 names may be off on the volume a fixture uses.
- The process-group half of `run_tree_kill` is not exercised on this Windows node. Only the
  `taskkill` half is.
- A descendant the tree kill misses outlives the verb. The verb is bounded, the node is not cleaned.
- On a case-sensitive file system a `.GIT` directory is not the git directory. The early refusal
  still refuses it, which is stricter than needed and costs no real case.
- The verb's own reads of the caller's tree keep the caller's environment by design (§3).

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_contained` | nested function of `run_scope_case` | `py.function`, answered OK by `tools/lexicon/lexicon.py --suggest check_contained --as py.function` |
| `timeout` | a leg status word of `run_scope_case`'s result and its per-case line | none |
| `the parent ran past its ceiling`, `the child ran past its ceiling` | `why` texts | none |

### Files touched (estimate)

- `tools/run-gates/pass_legs.py`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/run-gates.test.sh`, the one fixture copy line of its scope arm
- `tools/run-gates/README.md`
- `help/pass-legs.md`
- `tools/run-gates/run-gates.sh`, the `KIT_RUN_GATES_VERSION` line alone
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since the runner is a watched path

### Alternatives rejected

- **`communicate(timeout=bound)` on a pipe, as the brief words it.** After the tree kill the final
  `communicate` reads to end of file, and a descendant `taskkill /T` missed holds the pipe open, so
  the read is unbounded again. `tools/lib/run_tree_kill.py` states that a caller bounds itself by a
  file, and `regen.py` measured the pipe's failure. The file sink meets the brief's goal, that the
  docstring's bound holds on Windows, where the pipe does not.
- **A third inline copy of `run_tree_kill` with a parity row.** `pass_legs.py` ships in the same kit
  directory as `regen.py`, and two modules of that kit already import it.
- **The twelve names of `tools/lib/git_env_leaks.py` in place of the prefix.** That tuple omits
  `GIT_CONFIG_PARAMETERS` and `GIT_CONFIG_COUNT`, through which a parent git's `-c` reaches the
  clone's commit, and the review and the two precedents drop the prefix.
- **Returning 124 for a timeout.** A leg may exit 124 itself, and the review rejected it.
- **A case-folded name comparison alone.** The review's skeptic judged it instance-only: the NTFS
  short alias `GIT~1` passes any comparison of spellings.

## 5. Production-readiness checklist

- security: S1 keeps a hook's git location off every command inside the clone, and S4 and S5 keep
  every plant inside the clone's tracked tree. The case file is tracked and project-owned, so no
  trust boundary moves.
- perf / scale: one temporary file per leg run, no new spawn on the success path, and one
  `taskkill` spawn per timed-out leg.
- error / empty / loading states: a timed-out leg fails its case with a named word, and a refused
  plant exits 2 with nothing written, as today's refusals do.
- observability: the per-case line prints `timeout`, and the UNPROVEN line names which leg ran past
  its ceiling.
- risks: a fixture or adopter that copies `pass_legs.py` without `regen.py` gets an `ImportError`
  from `--scope-prove`. S6 updates the three fixtures, and the kit ships both files.
- testing: AC1 to AC8 are probes and greps of the unit's own code. The §7 arm is the close's.
- migration: N/A — no stored shape changes, and `scope-proof.txt` rows stay valid.
- user docs: `help/pass-legs.md`, by S7.

## 6. Acceptance criteria

The fixture probes run in a scratch repository `$F` under a short `%TEMP%` path, made by `git init`,
outside the worktree. It holds `pass_legs.py`, `held_halves.py`, `measure_legs.py`,
`profile_bar.py` and `regen.py` in its own kit directory, and a two-row manifest as that
directory's sibling: `kid` carrying `scope_of` naming `big`, each with ceiling 60 unless a criterion
says otherwise. The `big` stub prints `ROW <name>` per file under `bad/` and exits 1 when it printed
any, and the `kid` stub does the same for `bad/one` alone. The case file's entry for `kid` has
`rows` set to `^ROW ` and one case, `two-bad`, planting `bad/one` and `bad/two` with `expect`
holding `ROW one`. Every command runs from `$F` with `GOV_NODE=f`, and the tree is committed first.
A red observation at `18ba23293` copies that commit's `pass_legs.py` into `$F` in place of the
built one.

- **AC1** — When `python tools/run-gates/pass_legs.py --scope-prove kid` runs in `$F` with
  `GIT_DIR` exported as the absolute git dir `git rev-parse --absolute-git-dir` prints there, it
  exits 0 on `scope-prove: PROVEN kid under big`. `git rev-parse HEAD` and the output of
  `git ls-files --stage` are byte-identical before and after, and `git log -1 --format=%s` does not
  read the case's subject.
  Red when: the clone, a `run_git` call or a leg inherits `GIT_DIR`, so the verb either refuses for
  a failed clone or stages and commits the case into `$F`.
- **AC2** — When the `big` stub prints its rows and then runs `sleep 4`, its ceiling is 1, and the
  change is committed, `python tools/run-gates/pass_legs.py --scope-prove kid` exits 1. Its case line
  reads `parent exit timeout`, it prints
  `scope-prove: UNPROVEN kid · case two-bad: the parent ran past its ceiling`, and the record holds
  no `kid` row. With `big` restored and `kid` given the same sleep and ceiling instead, it exits 1
  on `the child ran past its ceiling`.
  Red when: a timed-out leg is read as a red exit, so the parent's timeout satisfies "the parent
  exits non-zero wherever the child does" and the pair reads PROVEN, as it does at `18ba23293`.
- **AC3** — When the `big` stub starts `sleep 30 &`, prints its rows and runs `wait`, its ceiling is
  2, and the change is committed, `python tools/run-gates/pass_legs.py --scope-prove kid` returns
  within 12 s (PINNED) of its start, measured by the shell's `SECONDS`, and prints the UNPROVEN line naming
  the parent's ceiling.
  Red when: the verb waits on a pipe a descendant holds, so it returns after about 30 s (PINNED), as it does
  at `18ba23293` on this node.
  figure: 12 s is PINNED, the ceiling of 2 s plus 10 s for the kill and the reap. The worst case
  `run_tree_kill` allows is 40 s (DERIVED), its `taskkill` and `wait` timeouts, so a slow kill reds this.
- **AC4** — When the case file's `two-bad` case plants `.GIT/x` instead of `bad/two`,
  `python tools/run-gates/pass_legs.py --scope-prove kid` exits 2 on a `REFUSED —` line naming that
  path, and the proof record is byte-identical. The same holds for a plant of `sub/.git./x`.
  Red when: a component spelled in another case, or with a trailing dot, passes the early refusal,
  as `.GIT/x` does at `18ba23293`.
- **AC5** — When a `python -c` probe imports the built `pass_legs` from `$F`'s kit directory and
  calls `run_scope_case` directly with a case planting `.git/x`, it raises `Refusal`, and a case
  appending to `../scp-probe-<random>` raises `Refusal` too. No file of either name exists after
  either call.
  Red when: `check_contained` is removed or tests the spelling, so the write reaches the clone's git
  directory or the temp directory beside the clone.
- **AC6** — When `grep -c 'ran past its ceiling' tools/run-gates/README.md help/pass-legs.md` runs,
  each file prints at least 1. When
  ``grep -c 'every `GATE_` variable removed' tools/run-gates/README.md`` runs, it prints 0, and
  `grep -c 'GIT_' tools/run-gates/README.md` prints more than it does at `f2bdee7e`.
  Red when: either page still describes the verb's environment or its ceiling as before.
- **AC7** — When `git diff f2bdee7e -- tools/run-gates/run-gates.sh` runs, its only changed line is
  `KIT_RUN_GATES_VERSION`, and `bash tools/check-kit-versions.sh` exits 0.
  Red when: the runner changes beyond its version line, or the README marker and the version
  disagree.
- **AC8** — When
  `grep -nE 'cp .*pass_legs\.py.*profile_bar\.py' tools/run-gates/run-gates.evidence.test.sh tools/run-gates/run-gates.test.sh`
  runs, it prints three lines, and each carries `regen.py`.
  Red when: a fixture that runs `--scope-prove` lacks `regen.py`, so its arm dies on an
  `ImportError` at the close.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `kickoff-manifest ratchet` · `shell hygiene (a fork spent on builtin work)` · `encoding posture (text IO names its encoding)` · `docs` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `memory hygiene (the pass checks)` · `spec tokens (the pass's own spec)`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC2 AC3 AC4 AC5 · in the scope-proof fixture beside the aLF6 arms: a run with GIT_DIR exported to the fixture's git dir, asserting PROVEN and an unmoved HEAD and index; a parent sleeping past a 1 s ceiling, asserting the timeout word; a parent leaving a sleeping child past a 2 s ceiling, asserting the bound and the word; plants of .GIT/x and sub/.git./x refused; a direct run_scope_case call planting .git/x refused — staged RED by restoring the 18ba23293 run_leg and plant checks · FLOOR_ASSERTIONS rises by 8

The arm reuses `run_sp` and adds no command substitution over a pipe, so the
`shell hygiene (a fork spent on builtin work)` count unit 12 holds does not grow. The pass verifies
with AC1 to AC8. The close observes the arm RED then GREEN by a direct check and runs the bar once.
The evidence suite is slow and runs only on the owner's typed opt-in, which the owner left owed on
2026-12-03.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft from brief `2026-12-03-prompt-TOOL-aLoweredFloor-8-brief`,
  closing review items M1, M5, M8 and L1. Grounded at `f2bdee7e`.

## 10. Reuse audit

The seams extended: `tools/run-gates/regen.py#run_command`'s bound through a file and its
`run_tree_kill`, imported as `leg_factory.py` and `product_tests.py` already import `regen`; the
`GIT_`-prefix drop of `tools/run-gates/py_reads.py@4ae8e33b:284` and
`tools/gate-lint/fork-count.sh@f33b985a:56`; and the existing `Refusal` path of
`run_scope_prove`. `tools/codebase-map/reuse_lookup.py` "kill a timed-out child process tree and
read its output bounded" returned name-stem matches only, none a kill; `run_tree_kill` was found by
grep and read in source. Recall's nearest records were the review item itself, TOOL-dQuietDisk-38 on
fixtures exporting `GIT_DIR`, and TOOL-dTrueNorth-26's `GIT_ENV_LEAKS` drop, rejected in §4. Where a
hit disagreed with source: the brief names a selftest holding the plant-path refusal, and none
exists at `f2bdee7e`.

Recall terms used: `python tools/memory-recall/query.py "how does a verb that runs a leg in a scratch clone stay bounded and keep git env from retargeting the graded repository" --terms "scratch clone GIT_DIR inherited env run_tree_kill taskkill timeout pipe ceiling scope-prove plant containment"`
