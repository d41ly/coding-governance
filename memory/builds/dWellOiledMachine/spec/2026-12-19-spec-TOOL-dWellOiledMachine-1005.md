# TOOL-dWellOiledMachine-1005 — the causes check resolves an act id in `Made-by` through the runtime kit's bindings

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 99 · closes TOOL-dTotalRecall-106 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1005-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1005-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1005-deviation-1642.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1005-deviation-1642.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1005-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1005-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

A record's `Made-by` may name the act that wrote it, and nothing checks that the act's binding exists.
The owner-approved ask fold gave this build that read as spec 39's S11 and AC11
(`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-39.md@1365e880:96`), and
no unit built it. This unit adds one arm to the causes check: an act id in `Made-by` resolves only when
the runtime kit's `bindings.py --read` finds its binding, and any other answer is red.

## 2. Scope (IN)

- **S1** — The read. A new function in `tools/memory-tree/record_causes.py`,
  `check_act_binding(root, act)`, returns None where the act's binding resolves and the answer's text
  where it does not, the shape `check_cause_target` has. It runs
  `bindings.py --read <act> --repo <root>` as a subprocess bounded by `NATIVE_BOUND`, the runtime kit
  found with `backlog.resolve_kit_dir("runtime", "bindings.py", KIT)` at call time.
  - Resolved: exit 0 and a `read — <act> · local` or `read — <act> · ref` line.
  - `not-local` or `malformed`: the word that line carries, under exit 1.
  - Any other outcome is the text `refused: <why>`: an exit 2, an exit 1 with no `read —` line, a
    timeout, or a runtime kit the resolver does not find. The verdict is the printed line and the exit
    together, so a crash, which exits 1, is never read as an answer.

  Observed by AC1, AC2 and AC3.
- **S2** — The arm, in `tools/memory-tree/record_causes.py#check_causes`, over its own population less
  the legacy records, which the check never reds. A record of a root kind is graded too, since its maker
  is not its cause.
  - A record whose text holds no `ACT_RE` match is passed over before its header is read.
  - For the rest, each `made-by` target `tools/memory-tree/tree_lib.py#read_header_edges` reads that
    `ACT_RE` matches whole is asked of S1, once per act id in a run.
  - An answer is one finding: `record causes: causes · <path> · Made-by <act> does not resolve: <answer>`.
  - A header that reader refuses is one finding, `its header is refused: <why>`, and never two where the
    cause arm printed it already.
  - A `Made-by` of any other value is graded as today, which is not at all.

  Observed by AC1, AC2 and AC4.
- **S3** — The count. `--check` prints `record causes: <n> act id(s) in Made-by · <k> resolved` on every
  run, beside its record-count line, so an empty population reads as zero and not as coverage.
  Observed by AC1, AC2 and AC4.
- **S4** — Two plants in `record_causes.py`, each joining `PLANTS` and written by `write_fixture` over a
  bare remote of the fixture's own, as `claim-root`'s is. Every planted record carries a resolving
  `Caused-by`, so only the new arm can red it.
  - `made-by-bound`: one record whose act's binding this clone holds, and one whose binding only the
    remote holds. `--check` exits 0.
  - `made-by-not-local`: one record whose act neither holds, the remote holding another act's binding,
    and one whose local binding commit fails the grammar. `--check` exits 1 with one finding for each.

  Observed by AC1 and AC2.
- **S5** — `tools/memory-tree/kit.toml` gains a `requires_if` row naming the kit `runtime`, with no
  condition key. Its `why` says what `check_act_binding` reads, that an unresolved kit is a finding, and
  that the row is a declaration which selects no kit. Observed by AC5.
- **S6** — The pages. The module docstring's THE CAUSES CHECK paragraph, and the causes section and
  table row of `tools/memory-tree/README.md`, gain the arm. The docstring's WHAT IT DOES NOT CHECK line
  keeps that a `Made-by` is not proved true, and adds S2's legacy exemption. `help/runtime.md` says,
  under its paragraph on the drained roots, that an act id in `Made-by` is checked against its binding
  and what to do on `not-local`. Observed by AC5.

## 3. Non-goals (OUT)

- No change to how a `Caused-by` naming an act resolves. That is the `act` native class, read by
  `--print-act-ids` from this clone's refs with no fetch (TOOL-dWellOiledMachine-35).
- No grading of `owner`, `lease-<slug>` or any other `Made-by` value.
- No act-made commit graded here: `bindings.py --check` and its callers keep that, as the fold rules.
- No writer of an act id into `Made-by`. The door writes `owner` or `lease-<slug>` today
  (`tools/memory-tree/build_records.py#read_mint_authority`), and refuses the field from a caller.
- No change to `tools/runtime/bindings.py`, and no edit to the CLOSED spec 39.
- No other folded item.

### Edges

- **consumes-from** external — built and CLOSED: `bindings.py --read` (TOOL-dWellOiledMachine-39 S7),
  `check_causes` (TOOL-dTotalRecall-19) and `ACT_RE` in `record_causes.py` (TOOL-dWellOiledMachine-35)
- **hands-off** external — whichever later unit makes the door write an act id as `Made-by` finds its
  records graded from the first one

## 4. Design

### The folded rulings, carried as settled

Both are read at the fold's blob, and neither is re-opened here:

- §8 F4: the population is `check_causes`' own records and never a commit range, since the check grades
  records. A binding read as `not-local` is red and never passes.
- §8 F7: the ask fold of 2026-12-04 took (c), the read built in this build, under the owner's direction
  that a build builds its own asks. TOOL-dTotalRecall-106 closes when the unit lands.

Spec 39 as built had reworded 106's accept line to the record-population form
(`memory/builds/dTotalRecall/BACKLOG.md@6e44cd408306:16`). That line is S1 and S2, so the header closes it.

### What is built already

| Part of the folded text | At the base |
|---|---|
| `bindings.py --read <act>` | built, `tools/runtime/bindings.py#run_bindings_cli` |
| the act id pattern in `record_causes.py` | built, `ACT_RE`, for the `act` native class |
| a `made-by` edge admitting an act target | built, the `made-by` row of `tools/playbook/edges.toml` |
| `check_causes` reading `Made-by` | not built: it reads `caused-by` edges only, in `derive_record_cause` |
| the `requires_if` row, the two plants, the README text | not built |

The folded text says `--read` answers `bound local` or `bound ref`. Those are `--check`'s verdicts.
`--read` prints `local` and `ref`, and S1 reads what it prints. Probed at the base, 2026-12-19, in a
scratch clone: a local binding prints `local`, exit 0; one only the remote holds prints `ref`, exit 0;
a bad message prints `malformed`, exit 1; an absent one prints `not-local`, exit 1; and an id that is
not act-shaped exits 2 with a `bindings: refused` line.

### The predicate over the real tree

A probe read every graded record's header through `read_grading` and `read_header_edges` at the base
(PINNED 2026-12-19): 14,850 graded records, 11,697 of them legacy. `Made-by` targets outside the legacy
set: 46 `lease-<slug>`, 40 `owner`, 2 `agent`. Act ids: 0, and the one legacy `Made-by` is a lease.
Headers refused: 0. The arm reds no record at the base, so no closed record needs an edit.

That zero is an empty population and no coverage. The two plants are the arm's whole evidence until a
record names an act, and S3's line says so on each run.

### The arm

```python
def check_act_binding(root, act) -> str | None:
    """Why `act`'s binding does not resolve, or None where the runtime kit's `bindings.py --read`
    answers `local` or `ref`."""
```

`check_causes` keeps its answers in one dict on the grading, keyed by act id, so a build whose records
share an act asks once, and S3 counts that dict. Each distinct act costs one process. The first act
missing locally fetches the whole binding namespace, so later ones in the run read locally; an act the
remote lacks fetches again. The code marks that ceiling: one call reading several acts is the upgrade
once a tree holds enough distinct acts to matter.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_act_binding` | Python function, `tools/memory-tree/record_causes.py` | `py.function`, OK by `lexicon.py --suggest`, 2026-12-19 |
| `made-by-bound`, `made-by-not-local` | plants of `record_causes.py` | none |

### Files touched (estimate)

- S1 to S4, S6: `tools/memory-tree/record_causes.py`
- S4, the arms: `tools/memory-tree/check-memory-hygiene.test.sh`
- S5: `tools/memory-tree/kit.toml`
- S6: `tools/memory-tree/README.md`, `help/runtime.md`
- the map's render of the new function: `memory/map/generated/symbols.json`, by the map
  generator's `--write`

No leg row moves, since the record-causes leg runs `--check` already, so the leg manifest is not
rendered. No path the kickoff manifest watches is edited, so its `last-audit` line is not re-stamped.

### Alternatives rejected

- **The `act` native class as the resolver.** `read_native_members` already answers for a `Caused-by`.
  It lists local refs only, so a binding on the remote reads as missing, and it never parses the message,
  so a malformed binding passes.
- **`bindings.py` imported in process.** A kit imports no sibling kit, and the ruling names a subprocess.
- **An `optional` row in place of `requires_if`.** An `optional` row declares a core kit's edge to an
  expansion, and `layer.runtime` is a core layer (`tools/playbook/layers.toml`).

## 5. Production-readiness checklist

- security — no new write path. The act id reaches an argv only after `ACT_RE` matches it whole, and the
  one fetch is `bindings.py`'s own, bounded and with no credential prompt.
- perf / scale — a regex search per record text at the base, and no subprocess. Then one process per
  distinct act id, at most `NATIVE_BOUND` seconds each.
- error / empty / loading states — every failure to read is a finding naming why, never a pass. An
  offline clone reads a remote-only binding as `not-local` and reds, as the fold rules.
- observability — S3's count line on every run, and one line per unresolved act.
- risks — once the door writes act ids, a clone with no network reds on records made elsewhere. The fix
  is a fetch of `refs/gov/bindings/*`, which `help/runtime.md` names. `<n> causeless` in the check's last
  line counts these findings too, as it counts every cause that does not resolve.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no record changes, and the measured population is empty.
- user docs — `help/runtime.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_causes.py --fixture --plant made-by-not-local` runs, it
  prints `Made-by <act> does not resolve: not-local` for the first record and
  `Made-by <act> does not resolve: malformed` for the second, each on a `record causes: causes · <path>`
  line, then `2 act id(s) in Made-by · 0 resolved`, and exits 1.
  Red when: a `Made-by` naming an act the remote lacks passes.
- **AC2** — When `python tools/memory-tree/record_causes.py --fixture --plant made-by-bound` runs, it
  prints no `record causes: causes ·` line, prints `2 act id(s) in Made-by · 2 resolved`, and exits 0.
  Red when: a binding only the remote holds reads as missing, or the arm never asks.
- **AC3** — When a probe sets `record_causes.KIT` to an empty scratch directory and calls
  `check_act_binding` with a well-formed act id, the answer opens `refused: ` and names the `runtime` kit.
  With `subprocess.run` stubbed to exit 1 printing nothing, it opens `refused: ` too.
  Red when: an unreadable binding returns None.
- **AC4** — When a probe calls `check_causes` over the live tree and filters its findings on `Made-by`,
  it finds none, and the run's count of act ids is the number of distinct act ids the headers name.
  Red when: the arm reds a landed record, or counts an `owner` or `lease-<slug>` value.
  cost: about 80 seconds, one `read_grading` of the live tree.
  figure: the count is DERIVED at observation time; it was 0 at the base.
- **AC5** — When `grep -c '{ kit = "runtime", why = ' tools/memory-tree/kit.toml` runs, it prints 1; and
  `grep -n 'Made-by' help/runtime.md` prints a line, absent at the base, that names `not-local`.
  Red when: the edge is undeclared, or a reader who meets the red line has no page.

## 7. Gates

`record causes (causes and orphans over the legacy population)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `policy fixtures`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 · the `made-by-not-local` plant, staged against a `check_causes` that skips the `made-by` edge · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC2 · the `made-by-bound` plant, staged against a `check_act_binding` that accepts `local` alone · none

What these gates do not check. Neither proves that the act named in `Made-by` wrote the record: a forged
id with a real binding passes. A legacy record's `Made-by` is never graded. The leg's green run at the
base grades no act id, and S3's line is how a reader sees that.

## 8. Open questions

none — the folded F4 and F7 are settled (§4), and the code at the base decides the rest.

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1005-adopt-brief:
  the folded spec 39's S11 and AC11 at blob 1365e880, its two answer words corrected to the ones
  `bindings.py --read` prints, and the count line of S3 added because the measured population is empty.
  Each symbol was read at base ce47cf6a0.

## 10. Reuse audit

The seams extended are `tools/memory-tree/record_causes.py#check_causes`, its `write_fixture` plants and
its `ACT_RE`; `tools/memory-tree/tree_lib.py#read_header_edges`, the one header reader; and
`tools/runtime/bindings.py#read_binding` through its `--read` verb. The subprocess follows
`read_cause_natives` in the same module, which reaches the playbook kit the same way. The scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md` names `refs/gov/bindings/<act>` as unit 39's to write
and no second reader of it. The recall probe returned TOOL-dTotalRecall-106 first, the ask this unit closes.

Recall terms used: `python tools/memory-recall/query.py "how does the causes check resolve a record's Made-by act id through its binding" --terms "causes check Made-by act id binding refs/gov/bindings not-local bindings.py read record_causes check_causes stand-in lease"`
