# TOOL-aLoweredFloor-7 — an unguarded leg declares a proven path set under `reads`, and its verdict is keyed on those paths in place of the whole tree

**Status:** INPROGRESS · rev-2 · 2026-12-03 · node a · Tier-2 · base d6688718 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md](../build/2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md) | journal | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 |
| [2026-12-03-build-TOOL-aLoweredFloor-7-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-7-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-build-TOOL-aLoweredFloor-7-2-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-7-2-acceptance-ledger.md) | journal | — |
| [2026-12-03-build-TOOL-aLoweredFloor-7-red-fix-4.md](../build/2026-12-03-build-TOOL-aLoweredFloor-7-red-fix-4.md) | red-fix | — |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-revision.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-revision.md) | research | TOOL-aLoweredFloor-3 |
| [2026-12-03-prompt-TOOL-aLoweredFloor-7-revision.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-7-revision.md) | research | — |
| [2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md) | diff-review | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 |

<!-- /gen:spec-records -->

## 1. Goal

An unguarded leg is keyed on the whole-tree fingerprint, so its recorded green misses on every
commit. This unit lets such a leg declare the paths it reads as a key-only member of `reads`, keys
its verdict on those paths only while a recorded trace of the leg proves the set, and measures a
first population of legs against the trace. A leg that proves has its set declared. The first
population proved no leg, so the mechanism ships built and off.

## 2. Scope (IN)

- **S1** — The `reads` object admits one member beside the four classes, `paths`, a list of plain
  path strings. `tools/run-gates/leg_factory.py` renders it as it renders any `reads` member and
  its `reads` arm grades its shape. Observed by AC1.
- **S2** — `tools/run-gates/py_reads.py` gains `render_trace_hook`, `scan_trace_gaps` and the verb
  `--prove-paths <leg>`. The verb runs the leg once under an audit hook, compares every read,
  listing and spawn with the declared set, and writes the leg's proof row only when nothing falls
  outside it. Observed by AC2, AC3 and AC4.
- **S3** — `tools/run-gates/py_reads.py` gains `derive_paths_digest`, `read_path_proofs` and the
  verb `--paths-check`: the one reading of which declared sets are proven now, from the proof
  record and the bytes it pins. Observed by AC3 and AC5.
- **S4** — `tools/run-gates/paths-proof.txt` is the record `--prove-paths` writes. It is gov's own
  and `tools/run-gates/kit.toml` withholds it from the payload. Observed by AC3 and AC9.
- **S5** — The manifest program inside `tools/run-gates/run-gates.sh` reads the classes of a
  `reads` object without its `paths` member, calls `read_path_proofs`, and appends one field per
  row. The read loop fills `keyspecs` from that field for an unguarded leg whose set is proven, so
  the key composition of TOOL-aLoweredFloor-3 hashes those paths in place of the fingerprint. The
  guard pass never reads the field. Observed by AC6 and AC8.
- **S6** — A row that declares `paths` and is not proven keeps the whole-tree fingerprint and
  prints one stderr line saying why. Observed by AC6 and AC8.
- **S7** — `tools/govkit/govkit.py` gains `derive_impure_reason`, which leaves `paths` out of the
  legacy `impure` it writes into an adopter's row, and writes no `impure` when `paths` is the only
  member. Observed by AC7.
- **S8** — The main loop runs the proving verb once over each leg of section 4's first population,
  declares `paths` for a leg that proves, and commits the rows the verb writes. A leg that does not
  prove gets no declaration. That population was measured on 2026-12-03, and none of its 14 legs (PINNED)
  could be proven, by the acceptance ledger
  `memory/builds/aLoweredFloor/build/2026-12-03-build-TOOL-aLoweredFloor-7-2-acceptance-ledger.md`.
  No row of
  `tools/gate-legs.json` declares `paths`, and `tools/run-gates/paths-proof.txt` holds no row. The
  mechanism stays built and off until the owner decides which further git forms the trace admits,
  section 8's F1. Observed by AC9 and AC10.
- **S9** — The reuse section of `tools/run-gates/README.md` states the `paths` member, how a set is
  proven and what makes a proof stale, and `KIT_RUN_GATES_VERSION` moves. Observed by AC11.

## 3. Non-goals (OUT)

- No guard added to any leg. The `paths` member keys reuse and never scopes a run, so every bar
  runs or reuses each of these legs and none prints `GATE skip` for it.
- No path set for a leg whose reads are not proven. That covers every leg whose head is not
  Python, since the trace reads Python processes only. A trace of a shell leg's own reads is a
  follow-up for a build that brings an operating-system file trace.
- No soundness sample under lineage, by the owner's answer in the revision record.
- No red for a stale or missing proof. It costs the saving and prints S6's line. A leg that reds
  on a stale proof row is a follow-up for the build that adds the plan's ratchet, lever 8.
- No change to `REUSE_SCHEMA`. A leg's key moves only when its own row gains `paths`, and the row
  hash already moves with it.
- No change to `LEG_KEYS`, to `DECLARATIVE_LEG_KEYS`, to the guard pass, to the docs mode or to
  which reuse mode a run takes.
- No static import arm for these legs. The trace records every module a traced process loaded,
  which is section 4's reason.
- No path set reaches an adopter. A set is proven against gov's tree alone.
- No run of the bar, a pass leg or a suite by the pass that builds this unit.

### Edges

- **consumes-from** `TOOL-aLoweredFloor-3` — the `keyspecs` array and the lineage row term. Without
  them the key composition reads `guards` alone and the lineage mode voids every row on a manifest
  edit, which S8's declarations are.
- **consumes-from** external — the post-merge full bar, which runs with no reuse mode. It is the
  one execution that sees a read the trace did not.

## 4. Design

### Where the code was read

| Fact | Where |
|---|---|
| The runner's class reader takes any key outside the four as `impure,remote` | `tools/run-gates/run-gates.sh@4d21462399e0:3075-3082` |
| The manifest program emits eleven fields per row, the last two the row hash and the record name | `tools/run-gates/run-gates.sh@4d21462399e0:3108-3145` |
| The read loop that fills `guards` and `legreads` | `tools/run-gates/run-gates.sh@4d21462399e0:3163-3171` |
| An unguarded leg's inputs are `FPRINT_START` | `tools/run-gates/run-gates.sh#build_key_text` |
| The plain-pathspec rule | `tools/run-gates/run-gates.sh#check_plain_guard` |
| The manifest program's sibling import with a fallback | `tools/run-gates/run-gates.sh@4d21462399e0:2998-3000` |
| The row hash leaves out the declarative keys, and `reads` is not one | `tools/run-gates/held_halves.py@396b210f9165:211` |
| The factory's `reads` arm and its four classes | `tools/run-gates/leg_factory.py#check_declarations`, `tools/run-gates/leg_factory.py@29bce5462571:225` |
| The render resolves tokens inside a nested list or object | `tools/run-gates/leg_factory.py#resolve_row_tokens` |
| The factory's selftest plants a class outside the four | `tools/run-gates/leg_factory.py@29bce5462571:1095-1096` |
| govkit joins every `reads` member into an adopter's `impure` | `tools/govkit/govkit.py@ad28cb669b10:4522-4525` |
| `py_reads.py` imports the standard library alone at load, and is withheld from adopters | `tools/run-gates/py_reads.py@19b628883a3c:36-45`, `tools/run-gates/kit.toml` |
| What the static walk does not read | `tools/run-gates/py_reads.py@19b628883a3c:91-92` |
| The argv the runner would run | `tools/run-gates/measure_legs.py#derive_leg_argv` |
| `KIT_RUN_GATES_VERSION=1.64` | `tools/run-gates/run-gates.sh@4d21462399e0:46` |

### The member (S1)

```toml
reads = { paths = ["{prefix}/playbook/", "memory/project/"] }
```

`paths` sits beside any of `base` and `clock`. A path is a file, or a directory ending in `/`.
The render leaves `{prefix}` in place and the runner resolves it, as for a `guard`.

The `reads` arm of `check_declarations` stops counting `paths` as a class and grades it instead.
Each of these is one finding under the arm's existing `reads` label.

| Finding | Why |
|---|---|
| `paths` is not a non-empty list of strings | the runner would read it as a legacy `impure` |
| an element is not plain once its tokens are resolved | the key slices by plain prefix, `check_plain_guard`'s rule |
| the rendered row also carries a `guard` | a guarded leg is keyed on its guard |
| the same `reads` carries `history` or `remote` | that leg's key takes `HEAD`, so the set could never save a run |

The selftest gains one plant per finding beside the plant at the cited lines, and one passing row.

### The trace (S2)

`render_trace_hook` returns the text of a `sitecustomize.py`. Loaded, it registers a
`sys.addaudithook` hook and an exit handler, and it does nothing when its output variable is
unset. The hook records these events, each path resolved against the working directory at the
time of the event.

| Event | Row |
|---|---|
| `open` whose mode reads, on a path | `read <path>` |
| `os.listdir`, `os.scandir`, `os.walk`, `pathlib.Path.glob`, `pathlib.Path.rglob` | `list <directory>` |
| `glob.glob` | `list <the pattern's directory before its first wildcard>` |
| `subprocess.Popen`, `os.system`, `os.exec`, `os.spawn`, `os.posix_spawn`, `os.startfile` | `spawn <argv>` |

At exit the handler appends the process's rows to the output file under its process id, with one
`module <path>` row for each entry of `sys.modules` that has a file. A Python child inherits the
environment, so it writes its own block.

A probe on node `a` under Python 3.15.2 saw each event of the table fire, a child interpreter
write its own block, and neither `os.stat` nor `os.path.exists` raise an event [PINNED, measured
2026-12-02 by a scratch script, not kept].

`--prove-paths <leg>` does this, in order.

1. It refuses with exit 2 and writes nothing when the row is absent, when it carries a `guard`,
   when its first argv word is not `python` or `python3`, when `GOV_NODE` is unset, or when the
   manifest differs from `HEAD`.
2. It writes the hook into a fresh `tempfile.mkdtemp` directory and runs the argv
   `derive_leg_argv` gives, from the repository root, bounded by the row's `ceiling`. The
   environment is the caller's with that directory at the head of `PYTHONPATH`, the output
   variable set and `PYTHONDONTWRITEBYTECODE=1`. A run that writes no block is a refusal, exit 2.
3. It keeps the rows whose path is inside the repository root, as root-relative paths, and passes
   them to `scan_trace_gaps` with the declared set.
4. `scan_trace_gaps` returns one gap for each of the rows below.

   | Gap | Row |
   |---|---|
   | `read` | a `read` path that is not a declared file and not under a declared directory |
   | `list` | a `list` directory that is not a declared directory and not under one |
   | `spawn` | a `spawn` that is neither a Python interpreter nor an admitted git form |
   | `untraced child` | more Python spawns than child blocks |
   | `dead path` | a declared path no `read` or `list` row falls under, or no tracked file matches |

   The admitted git forms are closed. One is `rev-parse` carrying only flags that print a
   location. The other is `ls-files` carrying `--` and only pathspecs the declared set covers.
5. With no gap and a leg that exited 0, it replaces the leg's row, prints
   `prove-paths: PROVEN <leg>` with the read and path counts, and exits 0. Otherwise it removes
   the leg's row and exits 1. It prints `prove-paths: UNPROVEN <leg>`, then one
   `prove-paths: gap · <kind> · <detail>` line per gap, then one `prove-paths: observed · <path>`
   line per distinct file read and directory listed. A leg that exited non-zero is unproven
   whatever it read, since a red run may stop before its later reads.

A leg with no `paths` yet is run the same way with an empty declared set. Every read is then a
gap, and the `observed` lines are the set an author declares from. The scratch directory is
removed either way.

### The proof record (S3, S4)

`tools/run-gates/paths-proof.txt` holds `#` header lines naming its columns, then one TAB row per
proven leg, sorted by leg: leg, digest, code files, reads counted, node, date. The code files are
the `module` rows inside the repository root, sorted and comma-joined.

`derive_paths_digest(row, code, root)` is the SHA-1 of a JSON object with sorted keys and two
members: `row`, the manifest row less `DECLARATIVE_LEG_KEYS`, and `code`, each code file beside
the SHA-1 of its bytes with every CRLF folded to LF. A file that does not read yields no digest.

`read_path_proofs(legs, root, home=HERE)` returns one entry per row carrying a `paths` list: proven,
or a reason. The reasons are closed: `no proof row` and `proof stale`. A missing or malformed
record reads as `no proof row` for every leg, and the function raises nothing.

`--paths-check` prints `paths: <leg> · proven` or `paths: <leg> · unproven · <reason>` for each row
carrying a `paths` list, and exits 0. A manifest that does not read is the module's Refusal, exit 2.

A proof goes stale when the row's argv, `reads` or any other non-declarative key moves, and when
any module the traced run loaded moves. A new import needs an edit to a loaded module, so it
stales the proof too.

### The runner (S5, S6)

- The class reader computes `known` and the joined classes over the keys of `reads` less `paths`.
  A `paths` that is not a list of strings makes the row `impure,remote`, the reader's existing
  answer to a shape it does not know.
- The manifest program imports `read_path_proofs` from `py_reads` the way it imports
  `held_halves`. An `ImportError` or any exception leaves every declaring row unproven with the
  reason `no proof reader`, which is what an adopter's tree reads.
- One field is appended after the last field the row carries when this unit is built. It is empty
  for a row with no `paths`, the comma-joined resolved paths for a proven row with no `guard`, and
  `!` followed by the reason otherwise. A row carrying both `paths` and a `guard` reads `!guarded`.
- The read loop fills `keyspecs` for an unguarded leg whose field is a path list: the paths,
  followed by each argv word that names a regular file, the rule TOOL-aLoweredFloor-3 applies to a
  guarded leg. A list that fails `check_plain_guard` is treated as `!not plain`.
- `input_key`, `build_key_text` and `build_input_keys` take the pathspec branch when `keyspecs` is
  non-empty and the fingerprint branch otherwise. Where the built code of TOOL-aLoweredFloor-3
  still tests `guards` at a branch, this unit moves that test to `keyspecs`.
- For each leg whose field opens with `!`, the read loop prints
  `run-gates: paths — <leg> is keyed on the whole tree: <reason>` to stderr.
- The kit's version line moves by the rule the deployer's selfcheck applies to a shipped file.

Declaring `paths` moves the row hash, so the leg's old key misses once and the first clean full
run re-earns it. No stored shape changes.

### The adopter row (S7)

`derive_impure_reason(reads)` returns the join the cited lines build today, over the members of
`reads` other than `paths`, and an empty string when none is left. `write_gate_legs` writes
`impure` only for a non-empty return. A descriptor row that declares classes beside `paths`
therefore reaches an adopter exactly as it does today.

### The first population (S8)

The candidates are the default-tier rows with no `guard`, no legacy `impure`, no `history` or
`remote` class and a Python head, at 8.0 s or more on the push run [DERIVED, a script over
`tools/gate-legs.json` joined to aDietedBar's leg table, 2026-12-02]. Seconds are `push_s`
[PINNED, the same table, measured 2026-12-02 on node `a`].

| Leg | `push_s` | Push verdict |
|---|---|---|
| `tags (the resolver's checks)` | 199.5 | fail |
| `edges (every declared edge parses, is registered and resolves)` | 45.8 | fail |
| `edge cardinality (per source and per target, over the merged tree)` | 35.8 | ok |
| `python reads (a name never bound, an import outside its guard)` | 32.6 | ok |
| `record causes (causes and orphans over the legacy population)` | 32.5 | fail |
| `record-kinds` | 25.6 | ok |
| `writing practice (records and units)` | 20.9 | fail |
| `instruction render (one renderer of record)` | 15.4 | ok |
| `product-test contract (tests.product)` | 13.8 | ok |
| `portability (a bare shell name launched)` | 13.2 | ok |
| `layer dependencies (the core never depends on an expansion)` | 12.7 | ok |
| `portability (the interpreter floor, run for real)` | 10.4 | ok |
| `one-owner` | 9.3 | ok |
| `runlog record schema` | 8.0 | ok |

Each leg's named proof is its `--prove-paths` run and the row it writes. The main loop runs the
verb once per leg with no declaration. Only for a run that printed no `spawn`, `list` or
`untraced child` gap does it author `paths` from the `observed` lines, render the manifest and run
the verb again. A leg whose second run does not print PROVEN has its declaration removed before
the commit.

The first runs were taken on node `a` on 2026-12-03 at `26dd4fcf0`, and every one of the 14 printed
`prove-paths: UNPROVEN` [PINNED, ledger 7-2]. Four legs exited 1 on that tree, and a red run is
unproven whatever it read. Each of the other ten spawned a child outside the two admitted git
forms: `git config`, `git remote`, `git rev-list`, `git log`, `git cat-file`, `git grep`, a
wildcard `git ls-files`, or `bash`. So no first run qualified for a second, no leg declares
`paths`, and the proof record holds its header alone. Ledger 7-2 keeps each run's first line, its
gap counts by kind and its first spawn outside the admitted forms. The whole outputs were too long
to keep, the largest at over 17000 read gaps.

Admitting `git config` and `git remote` loses no read, since neither reads a tracked file. The forms
that read history or the whole tree mean the leg reads more than a path set can name. Which forms
count as proof is the owner's decision, section 8's F1, carried by the backlog ask
`TOOL-aLoweredFloor-11`. This unit admits no further form.

### Figures

- Before: none of the 14 legs (PINNED) can reuse across a commit, since each is keyed on the whole tree.
  The push run reused 0 legs [PINNED, aDietedBar's measurement record, 2026-12-02].
- After, an upper bound: 475.5 leg-seconds for all 14, 59.4 s of work-bound wall at width 8
  [DERIVED, the table's `push_s` summed, over 8]. For the 10 that were green on the push run it is
  176.8 and 22.1.
- The realised figure is the seconds of the legs that prove, on a run whose commits touched none
  of their declared paths. It is 0 legs and 0 seconds, since none proved [PINNED, ledger 7-2,
  2026-12-03]. The wall does not move while the bar is floor-bound.
- The proving runs cost each leg's seconds twice, about 16 minutes in sequence [DERIVED, twice
  475.5 s].

### What this does not check

- A trace is one run over one tree. A read on a branch that run did not take is not in it.
- `os.stat` and `os.path.exists` raise no audit event, so a leg whose verdict turns on whether an
  undeclared file exists is not seen.
- A read made by a child that is not Python, other than the two admitted git forms. Such a spawn
  is a gap, so the leg stays unproven. It is never read as covered.
- A read set that a declared file's content selects. A conf under the set that names a new
  directory moves the key once, and edits under that directory do not move it afterwards.
- An extension module or a file opened through a descriptor the hook did not see open.
- Whether a proof is ever refreshed. A set whose proof stays stale is a mechanism that has stopped
  firing, and S6's line is the only thing that says so.
- The arm of AC8 uses stub legs. It proves the runner's rule, and S8 proves the real sets.
- A too-narrow set that passed its trace returns a stale green under lineage until its key moves
  or a run with no reuse mode executes the leg. The post-merge full bar is that run.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `render_trace_hook`, `scan_trace_gaps`, `derive_paths_digest`, `read_path_proofs`, `run_prove_paths`, `check_path_rows` | functions of `py_reads.py` | `py.function`, each answered OK by the lexicon's `--suggest` |
| `derive_impure_reason` | function of `govkit.py` | `py.function`, answered OK by the lexicon's `--suggest` |
| `--prove-paths`, `--paths-check` | verbs of `py_reads.py` | none |
| `paths` | member of the `reads` object | none |
| `tools/run-gates/paths-proof.txt` | file | none |
| `keypaths` | shell array of the runner, the appended field | none |

### Rollout

On by default: a proven declaration is keyed on its paths in every reuse mode from the commit
that carries its row. The switch is the proof record, and a leg with no row is off. The record
holds no row, so the mechanism is off for every leg until F1 is decided.

This unit edits `tools/run-gates/run-gates.sh`, which TOOL-aLoweredFloor-3 and TOOL-aLoweredFloor-6
also edit, so it is sequenced after both and never dispatched beside either.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/py_reads.py`
- `tools/run-gates/leg_factory.py`
- `tools/run-gates/paths-proof.txt`
- `tools/run-gates/kit.toml`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`
- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since the runner and the manifest
  are watched paths

S8 also edits the descriptor that declares each proven leg, a kit's own `kit.toml` where the leg
is not a registry row. The first population proved no leg, so S8 edited none.

### Alternatives rejected

- **A clone stripped to the declared set, its output compared with the full tree's.** A checker
  that scans files and finds nothing prints the same lines over fewer files, so the comparison
  cannot produce a negative for the commonest leg shape.
- **The static import walk, `py_reads.py#derive_closure`, as the proof.** Its own closing line
  lists what it does not read: a data file, a subprocess and a dynamic import. The trace sees all
  three and the modules too, so a second arm over the same legs would add no finding.
- **Red on a stale proof.** Every landing in a traced module would red the bar until the main
  loop re-ran a leg under trace. The runner's rule is that a missing term costs work and never a
  verdict.
- **A manifest key marking a set proven.** A typed claim outlives the bytes it was made from. A
  digest the runner recomputes cannot.
- **Pinning the proof to the entry script alone.** A helper that starts reading a new directory
  would leave the proof fresh.

## 5. Production-readiness checklist

- security: the verb runs a leg's own argv, which every bar already runs, and writes one scratch
  directory and one tracked record. No declared path reaches git unless it is plain.
- perf / scale: the manifest program hashes the code files of each proven row at run start, a few
  small files per leg and no spawn. The saving is in section 4, Figures.
- error / empty / loading states: no record, a malformed record, a missing module and a stale
  digest each read as unproven, and the leg is keyed on the whole tree.
- observability: a reused leg prints `GATE reuse` as today, S6's line names each declaring leg
  that fell back, and `--paths-check` lists both.
- risks: a set narrower than the truth returns a green the leg would have refused. The gap rows,
  the non-zero-exit rule and the `dead path` liveness are the guard, and section 4 states the
  limit.
- testing: AC1 to AC7 are selftest plants and fixture probes of the unit's own code. AC8 is a
  suite arm, and AC9 and AC10 are the main loop's at the close.
- migration: N/A — no stored shape changes. An older runner reads a row carrying `paths` as
  never reusable, which runs the leg.
- user docs: no page under `help/` states the reuse terms. The kit README's reuse section is the
  operator's reference and S9 keeps it current.

## 6. Acceptance criteria

The fixture probes run in a scratch repository `$F` under the system temp directory, made by
`git init`, with `GOV_NODE` set to `f`. It holds a copy of the kit directory at
`$F/tools/run-gates/` and a one-row manifest `$F/tools/gate-legs.json` for the leg `pp`, whose
argv runs the fixture's `fx/reader.py`. That script imports `fx/helper.py`, opens `gp/f` and lists
`gp/`, and exits 1 when `gp/f` holds the word `broken`. The row declares `paths` as `fx/` and
`gp/`. Every command runs from `$F`.

- **AC1** — When `python tools/run-gates/leg_factory.py --selftest` runs, its output holds one
  held plant for each finding of section 4's member table and one for a passing `paths` row.
  Red when: the `reads` arm still counts `paths` as a class outside the four, or admits a `paths`
  that is no list.
- **AC2** — When `python tools/run-gates/py_reads.py --selftest` runs, its output holds a held
  plant for each gap kind of section 4's gap table, and one for a traced run with no gap.
  Red when: `scan_trace_gaps` passes a read outside the declared set, or a spawn that is neither
  Python nor an admitted git form.
- **AC3** — When `python tools/run-gates/py_reads.py --prove-paths pp` runs in `$F`, it exits 0 and
  prints `prove-paths: PROVEN pp`, the record gains one row for `pp` whose code files name both
  fixture scripts, and `--paths-check` then prints `paths: pp · proven`.
  Red when: the verb writes a row without running the leg, or the check reads another digest than
  the verb wrote.
- **AC4** — When each of these six changes is made alone to `$F` and committed, then
  `python tools/run-gates/py_reads.py --prove-paths pp` exits 1, prints `prove-paths: UNPROVEN pp`
  and the named gap, and the record holds no row for `pp`. The reader also opens `other/b`: a
  `read` gap naming it. The reader lists the repository root: a `list` gap. The reader spawns
  `git ls-files` with no pathspec: a `spawn` gap. The reader spawns `bash`: a `spawn` gap. The row
  also declares `unused/`: a `dead path` gap. `gp/f` holds `broken`: the line names the exit
  status.
  Red when: any of the six still writes a row.
- **AC5** — When each of these three edits is made alone to the proven `$F` and
  `python tools/run-gates/py_reads.py --paths-check` runs, it prints
  `paths: pp · unproven · proof stale`: a byte added to the reader, a byte added to the helper,
  and a word added to the argv of `pp`. When the `purpose` of `pp` is reworded instead, it still
  prints proven. With the record deleted it prints `unproven · no proof row`.
  Red when: a traced module or the row moves and the set stays proven.
- **AC6** — When `grep -c 'read_path_proofs' tools/run-gates/run-gates.sh` runs, it prints at
  least 1. When `grep -c 'is keyed on the whole tree' tools/run-gates/run-gates.sh` runs, it
  prints at least 1. When `grep -n 'keypaths' tools/run-gates/run-gates.sh` runs, no hit sits
  between the line opening the guard pass and the comment line opening `input_key`.
  Red when: the manifest program never asks for the proofs, an unproven set falls back in silence,
  or the guard pass reads the field.
- **AC7** — When
  `python -c "import sys; sys.path.insert(0, 'tools/govkit'); import govkit; print(repr(govkit.derive_impure_reason({'paths': ['a/']})), repr(govkit.derive_impure_reason({'clock': 'c', 'paths': ['a/']})))"`
  runs in the worktree, it prints `''` and then `'clock: c'`.
  Red when: a path list is joined into an adopter's `impure`, which would stop that leg's reuse in
  every adopter.
- **AC8** — When the close runs the arm section 7 declares, over a lineage fixture holding the
  unguarded leg `pp` of `$F` with its proof row, it observes all of these after one earning full
  run. A commit under `other/` alone: the lineage run and the `GATE_REUSE` run each print
  `GATE reuse pp`. A commit adding a line to `gp/f`: `GATE ok    pp`. A commit setting `gp/f` to
  `broken`: `GATE FAIL  pp` and no `GATE reuse pp`, in both modes. A byte added to the reader and
  committed, then a commit under `other/`: `pp` executes and stderr carries
  `run-gates: paths — pp is keyed on the whole tree: proof stale`. A scoped run whose diff is
  under `other/` alone prints no `GATE skip  pp`.
  Red when: the read loop's fill of `keyspecs` from the field is deleted, so `pp` executes after
  the commit under `other/`.
  permission: the suite runs only from the main loop, on the owner's typed opt-in.
- **AC9** — When the main loop runs `python tools/run-gates/py_reads.py --prove-paths <leg>` once
  for each leg of section 4's population table, each run prints `prove-paths: PROVEN` or
  `prove-paths: UNPROVEN`. The unit's acceptance record keeps, per leg, that first line and the
  run's gap counts by kind, in place of its whole output. A second run is owed only for a leg whose
  first run printed no `spawn`, `list` or `untraced child` gap. The proof record then holds a row
  for exactly the legs whose last run printed PROVEN, and
  `python tools/run-gates/py_reads.py --paths-check` prints `proven` for each of them and no
  `unproven` line.
  Red when: a row of `tools/gate-legs.json` carries `paths` for a leg whose run did not print
  PROVEN, or the record keeps no gap count for a leg that printed UNPROVEN.
  cost: about 8 minutes in sequence on node `a` for the first runs, DERIVED from section 4's
  475.5 s.
  permission: the runs start gate checkers, so they are the main loop's, with no other bar on the
  node.
  figure: 0 of 14 proved, so no second run was owed [PINNED, ledger 7-2, 2026-12-03].
- **AC10** — With AC9's population empty, no leg is keyed on a path set. When
  `grep -c '"paths"' tools/gate-legs.json` runs it prints 0, and
  `python tools/run-gates/py_reads.py --paths-check` prints no `paths:` line. When the close's bar
  runs, its stderr holds one `run-gates: paths — <leg> is keyed on the whole tree` line for each
  manifest row that declares `paths` and is unproven, which is none while no row declares one. The
  acceptance record states the reused count and their summed seconds beside the before-figure.
  Red when: a row of `tools/gate-legs.json` declares `paths` while the proof record holds no row
  for that leg and the bar prints no fallback line naming it, or the runner keys a leg on a path
  set the proof record holds no row for.
  permission: the bar is the main loop's, once, at the close.
  figure: before, 0 of the 14 [PINNED, section 4]. After, 0 legs and 0 seconds [PINNED, ledger
  7-2, 2026-12-03], until F1 is decided.
- **AC11** — When `grep -c 'prove-paths' tools/run-gates/README.md` runs, it prints at least 1,
  and `grep -n 'a class outside the four' tools/run-gates/README.md` prints a line that names
  `paths` as the member that is not a class. `git diff HEAD~1 -- tools/run-gates/run-gates.sh`
  holds one added `KIT_RUN_GATES_VERSION=` line at the unit's commit.
  Red when: the README still says every `reads` member is a class, or the shipped bytes moved
  under an unmoved version.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `measure-legs selftest`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC8 · the stub leg of section 6 run through the runner in the five states AC8 lists, staged RED by deleting the read loop's fill of keyspecs from the appended field, so the leg executes after a commit outside its paths · FLOOR_ASSERTIONS raised by the count of new pass lines
New arm: tools/govkit/selftest.py · covers AC7 · an applied fixture row whose descriptor declares paths alone carries no impure, staged RED by joining every member as today · the suite's assertion floor rises by the arm's count

The pass verifies with AC1 to AC7. AC9's first runs were taken and are kept in ledger 7-2. The
close observes both arms RED then GREEN, then runs the bar once, which answers AC10. Both suites
are slow and run only on the owner's typed opt-in.

## 8. Open questions

- **F1 — Does this unit admit further git forms so that a candidate leg can prove, or ship the
  mechanism off?** Ledger 7-2 measured 0 of 14 legs (PINNED) provable under the two admitted forms.
  - (a) Admit `git config` and `git remote`, which read no tracked file. It loses no read, and
    which legs it would free is UNVERIFIED, since each leg spawns other forms too.
  - (b) Admit the forms that read history or the whole tree as well. A leg that needs them reads
    more than a path set can name, so its proof would pass reads it never declared.
  - (c) Ship the mechanism built and off, with no row declaring `paths`, and carry the choice of
    forms as a backlog ask.
  Recommendation: (c), since (a) changes what counts as proof and that is the owner's call.
  RESOLVED (owner, 2026-12-03): (c), "Leave unit 7 off but document it so it doesn't get lost."
  Which further forms the trace admits stays open outside this unit, as the backlog ask
  `TOOL-aLoweredFloor-11`, with ledger 7-2 as its evidence.

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft from the revision record
  `2026-12-02-prompt-TOOL-aLoweredFloor-3-revision`, items 2 to 4. Grounded at `d6688718`.
- rev-2 · 2026-12-03 · §1 · S8 · §4 · AC9 · AC10 · §7 · §8 · the first population is measured
  and none of its 14 legs (PINNED) proved, so the mechanism ships built and off. AC9 keeps each run's first
  line and gap counts by kind, and AC10 reads an empty population. F1 records the owner's answer of
  2026-12-03 and its ask `TOOL-aLoweredFloor-11`. Closes item M9 of
  `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, from the revision record
  `2026-12-03-prompt-TOOL-aLoweredFloor-7-revision`. No code change.

## 10. Reuse audit

The seams extended are the `reads` object and its arm in
`tools/run-gates/leg_factory.py#check_declarations`, the `keyspecs` composition TOOL-aLoweredFloor-3
leaves in `tools/run-gates/run-gates.sh`, the manifest program's sibling import of `held_halves`,
and `tools/run-gates/py_reads.py`, the module that already answers what a leg's Python reads.
`python tools/codebase-map/reuse_lookup.py "declare the paths an unguarded leg reads so its verdict
reuse key is narrower than the whole tree"` ranked name stems only, `read`, `key` and `leg`, and
no path-set reader. For the trace no existing seam fits: `grep -rn addaudithook` over the tool
root and the skill root finds no caller, and the static walk's own closing line lists the reads it
cannot see. Three proof mechanisms were weighed, and the design section records the test that rejected the
stripped clone and the static walk. The audit hook was kept on a scratch probe that would have
refuted it had an `open`, a listing or a child's block gone unrecorded. The sibling spec
TOOL-aLoweredFloor-6 writes a digest-pinned proof record of its own, with other columns and
another digest. This unit follows its shape and shares no code with it, since that unit is unbuilt.

The recall probe returned TOOL-aFrugalTurnstile-4, whose spec states that lineage reuse does not
check a guard's completeness, and the open ask TOOL-aPacedTurnstile-9, which names
under-declaration as unchecked. The records and the code agree on every term cited here.

Recall terms used: `python tools/memory-recall/query.py "a key-only path set under reads for an unguarded leg, proven by tracing what the leg opens" --terms "reads guard unguarded gate-legs leg_factory py_reads import closure GATE_REUSE lineage fingerprint impure audit hook"`
