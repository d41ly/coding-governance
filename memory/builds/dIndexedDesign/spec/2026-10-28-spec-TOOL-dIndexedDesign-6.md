# TOOL-dIndexedDesign-6 — agreement and tier checks: the interface and scope axes, the tier rule as a predicate, and sibling specs read from unmerged refs

**Status:** CLOSED · rev-6 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams tooling · order 7 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0388@deaac21c whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-a.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-a.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-16 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-10-28-build-TOOL-dIndexedDesign-6-deviation-61.md](../build/2026-10-28-build-TOOL-dIndexedDesign-6-deviation-61.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-6-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-deviation-554.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-deviation-554.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-deviation-555.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-deviation-555.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-deviation-556.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-deviation-556.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-deviation-557.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-deviation-557.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-widen-11.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-widen-11.md) | widen | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-widen-12.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-widen-12.md) | widen | — |
| [2026-12-26-build-TOOL-dIndexedDesign-6-widen-29.md](../build/2026-12-26-build-TOOL-dIndexedDesign-6-widen-29.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-6-red-fix-10.md](../build/2026-12-27-build-TOOL-dIndexedDesign-6-red-fix-10.md) | red-fix | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-6-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-6-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-6-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-6-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-6-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-6-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-6-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-6-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

gap-design-09 (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`, Register):
sub-spec agreement, tier assignment and unpushed specs are prose or invisible. Check 12 already grades
M2's ordering axis and the mirror of every §3 edge (its edge joins, `tools/memory-tree/check-memory-hygiene.sh`),
so the record calling the whole check "prose only" overstates the gap (scout A, "Where a record and the
source disagree"). This unit adds the rest of the deterministic half the walkthrough's candidate 6 names
(`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-walkthrough.md`, section 5): the
interface and scope axes of M2's cross-read (`memory/guides/BUILD-METHOD.md`, M2), the tier rule as a
predicate over the change's class (`memory/guides/SESSION-KICKOFF.md`, "Tier rule"), and the same build's
specs read from other nodes' pushed, unmerged branches.

## 2. Scope (IN)

Build-run preconditions this unit calls and does not build: `read_spec_section(text, tag)` in
`tools/memory-tree/design_lib.py` and the tag `section.non-goals` (TOOL-dIndexedDesign-9, I1); the overlap
record's row grammar, its `**overlaps**` acknowledgement and its join (TOOL-dIndexedDesign-2, I7).

- **S1** — The axes, one function. `check_spec_agreement(specs)` in `tools/memory-tree/design_lib.py`
  takes one build's specs, each `{path, uid, tier, order, text}`, and returns findings
  `(axis, path, detail)`, axis one of `interface`, `scope`, `tier`, in a stable order. It reads section
  bodies only through `read_spec_section`, write sets only through `read_spec_writes`, and edges
  only through `read_spec_edges`; it adds no section walk, no write-set reader and no edge grammar
  (I16). Observed by AC1, AC2 and AC3.
- **S2** — The interface axis. For each `**hands-off**` bullet a Tier-2 spec declares to a sibling in
  the graded population, the bullet's backticked tokens other than unit ids are its handed names; when
  NONE of them appears backticked anywhere in the target's text, the pair is a finding naming the
  producer's path, the target id and the handed names. The mirror bullet itself is check 12's existing
  reciprocity join, not this axis. Observed by AC1.
- **S3** — The scope axis. A bullet in a Tier-2 spec's `section.non-goals` body above `### Edges` that
  names exactly one sibling id `C` and a backticked path `P` (`check_dir_shaped`, or a token
  holding `/` and no trailing `/`) is a finding when some other sibling's write set holds `P` and `C`'s
  does not: the bullet hands `P`'s scope to a unit that does not write it. Observed by AC2.
- **S4** — The tier predicate. `derive_tier_classes(writes, root, conf)` in `design_lib.py` returns
  the change classes a write set falls in: `cross-kit`, its paths under two or more directories that
  hold a `kit.toml` in `root`; `kit-contract`, a path that is a `kit.toml`; and `declared`, a path
  equal to or under one of the `TIER2_PATHS` values in `.memory-tree.conf`. A Tier-1 spec whose classes
  are non-empty is a `tier` finding naming each class and the path that put it there. A Tier-2 spec is
  never a finding, because a stricter tier than the rule demands is legal. Observed by AC3.
- **S5** — The CLI. `python design_lib.py --agreement [<slug>] [--ref <sha>]...` grades every build, or
  the one named, over its specs whose filename date is on or after `SPEC_AGREEMENT_CUTOFF` and whose
  status is not `CLOSED` or `WONTDO`. It prints `design-lib: agreement <axis> <path> — <detail>` per
  finding, then one population line naming the specs graded, the refs read and what it does not check
  (§4 "What it does not check"); it exits 1 on a finding, 0 on none, 2 on a spec or ref it could not
  read. With the key blank it prints one `off` line and exits 0. Observed by AC4 and AC5.
- **S6** — The unmerged refs. Each `--ref <sha>` adds the named build's specs at that commit, listed by
  one `git ls-tree` and read in one `git cat-file --batch`, both per ref, the second through
  `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's one reader of a path at a commit; a unit id
  present at HEAD keeps HEAD's text, and a unit id only on a ref joins the population with its path
  printed as `<sha8>:<path>`. The same call also announces, in the
  overlap record's row grammar, each pair between a ref's live spec and a live spec at HEAD, through
  TOOL-dIndexedDesign-2's join over that widened population; nothing is written to the record, which is
  unit 2's on the default branch. Observed by AC4.
- **S7** — Check 12 runs it. After the §3 edge joins, `check-memory-hygiene.sh` runs `"$_PY"
  "$HERE/design_lib.py" --agreement` when `SPEC_AGREEMENT_CUTOFF` is set, and a non-zero exit is
  `fail 12` with the printed findings. Under `--staged` it is held with one announce line, because this
  call grades whole builds and takes no staged population; the edge joins beside it do grade a staged
  spec's whole build there, so the line says the push-boundary run grades the axes. Under `--spec`, a
  writer's run over named files, it is held the same way. Observed by AC6.
- **S8** — The driver reads unpushed specs. `tools/unattended/unattended.sh#check_cross_run_overlap`,
  when it has a slug and no `acquire` argument, which is preflight's call, passes every ref it read and
  did not age out to `design_lib.py --agreement <slug> --ref <sha>...`, resolved beside the generator
  `resolve_index_generator` finds, and prints each output line under the prefix
  `unattended: agreement — `. The agreement call never moves the walk's return: preflight's call always
  returns 0, and the walk's one refusal, status 1 at a lease acquisition under `leases: refuse`, stays the
  shared-path join's alone. Observed by AC7.
- **S9** — The keys and the prose. `SPEC_AGREEMENT_CUTOFF` and `TIER2_PATHS` join the defaults block of
  `check-memory-hygiene.sh` and `tools/memory-tree/.memory-tree.conf.example`, beside
  `SPEC_EDGES_CUTOFF` in each, both blank, and `.memory-tree.conf`, where the cutoff is blank too, with
  its blank row in `memory/project/date-cutoffs.txt` and that row's widen record, so only the fixture
  confs arm it, and where `TIER2_PATHS="coding-governance-agents.template.md skills/session-kickoff/manifest-check.sh"`. The
  Tiers section of `tools/memory-tree/SPEC-TEMPLATE.template.md` gains one paragraph naming
  `derive_tier_classes` and its three classes; the fleet-inventory note of its status-header section names
  `--agreement --ref` as the read of unmerged specs; check 12's catalogue entry in
  `tools/memory-tree/HYGIENE.template.md` names the three axes and the key. `memory/TEMPLATE-SPEC.md`
  and `memory/HYGIENE.md` re-render from them. Observed by AC8.

## 3. Non-goals (OUT)

- M2's acceptance axis ("the overview's is implied by the union of the sub-specs'"): a judgement no
  deterministic predicate makes, left to the spec audit.
- The scope axis against the build README: the README canon has no OUT slot, so there is nothing to
  join; only siblings are read.
- The cross-build overlap join, its record, kickoff cell and `design.overlap`: TOOL-dIndexedDesign-2.
  S6 widens its population for one announcement and adds no pair rule.
- The manifest template's tier prose (`skills/session-kickoff/MANIFEST-TEMPLATE.md`, "Tier rule"): another kit's
  carrier; the predicate's home is the spec template, and the kickoff prose stays a pointer-free
  summary.
- Retiring or re-tiering any landed spec: every axis grades only specs at or after the new cutoff.
- Specs no remote ref carries: a spec never pushed is unreadable from another node, and S6 says so in
  its population line rather than implying coverage.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-9` — `read_spec_section` and the tag `section.non-goals`, the one section reader S1 and S3 read the Non-goals body through; without it the scope axis has no body to read
- **consumes-from** `TOOL-dIndexedDesign-2` — `record.overlap`, the row grammar and `**overlaps**` acknowledgement S6 announces ref pairs in, through unit 2's join; without it S6 announces agreement findings only
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 11, 25 and 30, each a scope item of that batch unit
- **hands-off** `TOOL-dIndexedDesign-40` — S9's `SPEC_AGREEMENT_CUTOFF`, which that unit's S1 writes blank in this unit's pass commit, armed only in this unit's fixture confs, so `cutoff_keys_armed` stays at its pin, the armed rows of `memory/project/date-cutoffs.txt`; the key's blank row, which that unit's S5 widens there, is not one (id 2)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- Check 12's `extract_edges` emits one `E` record per bullet with its verb, target and backticked prose
  and one `U` record per graded spec; the edge joins of `tools/memory-tree/check-memory-hygiene.sh` read
  them, refuse a missing mirror, and refuse an edge against the declared order. Under `--staged` they read
  each staged spec's whole build from the worktree (TOOL-dPavedRoad-4) and are no longer held.
- The unit model already carries `tier`, `writes` and `consumes`
  (`tools/memory-tree/gen_build_index.py#parse_spec_head`); nothing compares tier with the write set. Its
  `writes` also holds each `New arm:` suite path (`tools/memory-tree/design_lib.py#extract_spec_head`),
  which S3 and S4 do not read, since they read `read_spec_writes` itself.
- `check_cross_run_overlap` lists remote-tracking refs merged into neither the anchor nor HEAD, ages
  them out past `OVERLAP_AGE_DAYS` (14, PINNED there), reads each ref's specs' Files touched through
  `read_files_touched` and announces shared paths, reduced as `leases.overlap` says. Preflight calls it
  with the run's slug, `--overlaps` with none, and a lease acquisition with `acquire`.
- The template's fleet inventory says unpushed specs on other nodes are invisible
  (`memory/TEMPLATE-SPEC.md`, "The status header"); the Tiers section is prose.

### The predicates, measured over the tree before choosing

A read-only probe at HEAD `4bf0f400d` ran each candidate over every spec dated on or after the cutoff it
would grade (PINNED at that commit; re-derived by re-running the same predicates through S5 once built):

| Axis | Candidate | Population | Findings |
|---|---|---|---|
| interface | none of a hands-off bullet's names backticked in the target | 2032 bullets naming a sibling | 28 |
| interface | any one name missing | 2032 | 100 |
| scope | a non-goal path some sibling writes, the bullet not naming that writer | 1361 | 1299 |
| scope | S3: the bullet names one sibling, which does not write the path | 54 | 7 |
| tier | S4 over Tier-1 specs dated from `SPEC_TIER1_CUTOFF` | 80 | 19 (15 `cross-kit`) |

The 1299 is the vacuous shape: non-goals name other units' paths as a matter of course, so that
candidate measures the template, not a disagreement. The S3 hits are real misattributions, for example
a pre-push hook a bullet hands to one sibling while another writes it. One of the seven named the root
`tools/`, which S3's `check_dir_shaped` rule excludes.

### What it does not check

Stated on the population line and here: whether a handed name means the same thing in both specs; any
section but Non-goals for scope; the acceptance axis; a tier class the write set cannot show (a changed
signature inside one kit's file, which review owns); and specs on refs nobody passed or nobody pushed.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_spec_agreement`, `derive_tier_classes` | functions in `design_lib.py` | `py.function`, asked at the pass |
| `--agreement`, `--ref`, `--agreement-fixture`, `--plant` | flags of `design_lib.py` | `cli.flag`, asked at the pass |
| `SPEC_AGREEMENT_CUTOFF`, `TIER2_PATHS` | conf keys | none |
| `interface`, `scope`, `tier`; `cross-kit`, `kit-contract`, `declared` | finding axes and tier classes | none |

`--agreement-fixture <dir> --plant interface|scope|tier|ref|clean` writes a scratch repository holding a
fixture build `tAgree` with the planted case, its conf setting the cutoff, so a pass observes each axis
without the suite.

### Migration

None: the cutoff ships blank in this repository's conf, so no spec is graded until an owner-attended
landing arms it (TOOL-dIndexedDesign-40).

### Rollout

Off at landing: with the key blank, check 12 makes no agreement call, and a driver's walk that read an
unmerged ref prints the CLI's `off` line; only the fixture confs arm it. Once a conf sets the key, specs
dated from it are graded, and check 12's announce line for an empty population follows the edge arms'
("the §3 edge arms graded NO spec"), so an empty population is said aloud.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S1-S6
- `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`: S7, S9
- `tools/memory-tree/.memory-tree.conf.example`, `.memory-tree.conf`: S9
- `memory/project/date-cutoffs.txt`, and one widen record in `memory/builds/dIndexedDesign/build/`: the blank row
  of S9's key (TOOL-dIndexedDesign-40 S5)
- `tools/memory-tree/SPEC-TEMPLATE.template.md`, render `memory/TEMPLATE-SPEC.md`: S9
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: S9
- `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`: S8
- `memory/project/shell-role.txt`, and one widen record in `memory/builds/dIndexedDesign/build/`: the row of each
  shell file grown here
- `memory/guides/SESSION-KICKOFF.md`: its audit stamp alone, since the kickoff manifest watches the hygiene gate
  and `.memory-tree.conf`; its body stands

### Alternatives rejected

- **The axes in check 12's awk** — lost to the brief's interface rule and to I16: the awk would hold a
  second section walk and write-set read beside `design_lib`'s ·
  `tools/memory-tree/design_lib.py#read_spec_writes`
- **Any handed name missing, for the interface axis** — lost to the probe: 100 findings against 28,
  the extra 72 being producers that list several names of which the consumer reads one · the table above
- **Every non-goal path a sibling writes, for the scope axis** — lost to the probe: 1299 of 1361, the
  vacuous selector M3's counter-rule refuses · the table above
- **Reading remote refs inside the hygiene check** — lost to determinism: the bar's verdict would turn
  on the last fetch; the driver's walk already owns that read and passes its refs ·
  `tools/unattended/unattended.sh#check_cross_run_overlap`

## 5. Production-readiness checklist

- security — reads a ref's blobs by `git cat-file --batch`, every git call an argv list; a ref sha
  is validated as 40 hex before any git call; nothing is written outside a fixture's scratch directory.
- perf / scale — one pass over the graded specs, none while the key is blank; per ref, one `ls-tree`
  and one `cat-file` batch.
- error / empty / loading states — exit 2 naming an unreadable spec or ref; the `off` line; the
  population line on an empty population.
- observability — every finding names axis, path and detail; the population line names what is not
  checked.
- risks — a false interface finding where a consumer paraphrases a name; the blank cutoff
  grades no spec here, and once armed it confines the finding to new specs, whose writers can backtick
  the name.
- testing — each axis planted red and clean green, the ref read, the hygiene wiring and the walk.
- migration — none.
- user docs — the spec template's Tiers section and check 12's catalogue entry; `help/` has no page on
  spec checks.

## 6. Acceptance criteria

- **AC1** — When `python design_lib.py --agreement-fixture <dir> --plant interface` runs and then
  `python design_lib.py --agreement tAgree` runs in `<dir>`, it exits 1 with one `agreement interface`
  line naming the producer spec, its target and `fixture_token`, which the target spells only as
  `fixtureToken`; under `--plant clean` the target backticks `fixture_token` and it exits 0.
  Red when: the interface plant exits 0, or the clean plant prints a finding.
- **AC2** — When `design_lib.py --agreement tAgree` runs over `--plant scope`, it exits 1 with one
  `agreement scope` line naming the bullet's spec, the named sibling and the planted path `a.py`
  under the fixture's kit directory, which a third sibling writes; under `--plant clean`, where the
  named sibling writes it, it exits 0.
  Red when: the misattributed bullet passes, or a bullet naming the real writer is a finding.
- **AC3** — When `design_lib.py --agreement tAgree` runs over `--plant tier`, it exits 1 with `agreement
  tier` lines naming `cross-kit` for the Tier-1 spec writing under two `kit.toml` directories,
  `kit-contract` for the one writing a `kit.toml`, and `declared` for the one writing a `TIER2_PATHS`
  value; the Tier-1 spec writing inside one kit and the Tier-2 spec writing across two print nothing.
  Red when: any of the three classes is missed, or the one-kit or the Tier-2 spec is a finding.
- **AC4** — When `design_lib.py --agreement tAgree` runs over `--plant ref`, whose producer spec sits only
  on `refs/remotes/origin/other`, it exits 0; with `--ref <that sha>` it exits 1, the finding's path
  printed as `<sha8>:` and the spec's path, and an overlap row in the `record.overlap` grammar for the
  ref spec's shared path.
  fixture: the plant writes the ref; nothing in the tree holds one.
  Red when: the ref spec is invisible with `--ref`, or visible without it.
- **AC5** — When `design_lib.py --agreement tAgree` runs over the interface plant with
  `SPEC_AGREEMENT_CUTOFF` blanked in the fixture's conf, it prints one line holding `off` and exits 0;
  with the key set, its last line names the specs graded and the words `does not check`.
  Red when: a blank key grades, or the population line is missing.
- **AC6** — When `bash check-memory-hygiene.sh --only 12` runs in the interface plant's directory, it
  fails check 12 printing the `agreement interface` line; run there with `--staged` alone, which
  the engine refuses beside `--only`, it prints the held line and no agreement finding.
  fixture: the plant's conf arms `SPEC_FORMAT_CUTOFF`, `SPEC_EDGES_CUTOFF` and `SPEC_AGREEMENT_CUTOFF`.
  Red when: the finding does not fail check 12, or the staged run grades it.
- **AC7** — When the driver's preflight overlap probe runs with the slug `tAgree` in the ref plant,
  fetched as a remote-tracking ref, its output carries an `unattended: agreement —` line naming the
  ref's sha8, and the probe still returns 0; called with `acquire`, it prints no such line.
  cost: a fixture remote and a preflight-shaped call, under a minute.
  Red when: no agreement line prints, or the probe refuses.
- **AC8** — When `grep -n "SPEC_AGREEMENT_CUTOFF" TEMPLATE-SPEC.md HYGIENE.md .memory-tree.conf.example`
  runs over the renders and the kit's example conf, each names the key, and `grep -n
  "derive_tier_classes" TEMPLATE-SPEC.md` names the predicate in the Tiers section.
  Red when: a render or the example conf omits the key or the predicate.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `kit/dogfood doc parity` · `policy fixtures` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `unattended kit gate` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `branch-guard self-test` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 · each plant red under check 12 and clean green, staged by dropping the backtick on the consumer's name · none
New arm: tools/unattended/unattended.test.sh · covers AC7 · the overlap probe over a fixture remote whose unmerged ref carries the planted sibling, staged by withholding `--ref` · none

## 8. Open questions

- **F1 — Where do the new axes run?** Options: (a) one Python function in `design_lib.py`, called by
  check 12 and by the driver's walk; (b) new awk arms in check 12's pass, beside the edge records; (c) a
  new hygiene check number. (b) cannot be called by the driver and needs a second section and write-set
  reader; (c) splits M2's axes across two checks while check 12 holds the ordering axis.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the most feature-rich survivor and the reuse of
  the readers I1 and I16 name.
  grants: PLAY-dClosedLoop-3 check 12 and the overlap walk gain the agreement call. widens: none · relaxes: none
- **F2 — How is a change's class declared?** Options: (a) derived from `kit.toml` positions for
  `cross-kit` and `kit-contract`, plus a conf list `TIER2_PATHS` for project files the rule names; (b)
  every class hard-coded to gov's paths; (c) a per-spec declared class field. (b) breaks an adopter,
  whose governance template has another name; (c) is typed beside what it describes, which `[derive]`
  refuses. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3; the conf list ships blank in the
  example, so an adopter derives only the kit classes until it names its own.
  grants: PLAY-dClosedLoop-3 `.memory-tree.conf` gains `TIER2_PATHS`. widens: none · relaxes: none
- **F3 — Where are unpushed specs read?** Options: (a) the driver's walk passes the refs it read to
  `--agreement --ref`; (b) the hygiene check lists remote refs itself; (c) only the template's
  inventory note changes. (b) makes the bar depend on the last fetch; (c) leaves the specs invisible.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 3: one ref selection, the walk's, and a
  deterministic bar.
  grants: PLAY-dClosedLoop-3 the overlap walk announces agreement lines. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 6, gap-design-09, the walkthrough's
  candidate 6, BUILD-METHOD M2's four axes, scout A's row for this unit, and a read-only probe of each
  candidate predicate over the tree at `4bf0f400d`.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from edge of TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from
  edge of TOOL-dIndexedDesign-40, promoted by the round-1 spec audit of units 31 to 38; nothing else
  moved.
- rev-4 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `branch-guard self-test`, `scratch-guard self-test`, `tier2-review self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-26 · §1 · §2 S1, S3, S7, S8, S9 · §3, its Edges · §4 Evidence, Rollout, Files touched, Alternatives rejected · AC7 · §10 · code re-cited by symbol; the edge joins now run under `--staged`, so S7's hold stands on its own ground and covers `--spec`; the overlap walk refuses at a lease acquisition, so S8 keeps to preflight's call and leaves the walk's return alone; the armed-cutoff pin is read from its ledger; that pin counts the armed rows alone, so S9's blank key owes a blank ledger row and a widen record, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-6 · 2026-12-26 · §2 S6, S9 · §4 Migration, Rollout, Files touched · §5 · AC6 · folds
  `2026-12-26-build-TOOL-dIndexedDesign-6-deviation-554`,
  `2026-12-26-build-TOOL-dIndexedDesign-6-deviation-555`,
  `2026-12-26-build-TOOL-dIndexedDesign-6-deviation-556` and
  `2026-12-26-build-TOOL-dIndexedDesign-6-deviation-557`: the agreement cutoff ships blank in this
  repository's conf and only the fixture confs arm it; a ref's specs are read through the kit's one blob
  reader; AC6's staged run carries the staged flag alone; the pass writes the shell-role ledger, its widen
  record and the kickoff manifest's audit stamp.

## 10. Reuse audit

The seams extended are check 12's `extract_edges` and edge joins in
`tools/memory-tree/check-memory-hygiene.sh`, `read_spec_writes`, `read_spec_edges`, `check_dir_shaped` and
`read_design_conf` of `tools/memory-tree/design_lib.py`, and the driver's unmerged-ref walk
`tools/unattended/unattended.sh#check_cross_run_overlap`, each verified at `04fefcde5c`. Scout A's row
held at `4bf0f400d`. `python tools/codebase-map/reuse_lookup.py "check that sibling specs of one build agree
on interface tokens scope and tier"` (retired since by TOOL-dLinkedLibrary-3) ranked name stems (`check`, `build`, `scope`, `read_spec_revisions`,
`parse_spec_h1`); none compares two specs, so no existing seam fits the comparison itself and S1 adds it
beside the readers it calls. `tools/memory-tree/gen_build_index.py#derive_parallel_step` pairs one step's write
sets for the order render and grades nothing, so it was not extended.

Recall terms used: `python tools/memory-recall/query.py "how do sibling specs of one build agree on interface scope and tier, and how are unpushed specs seen" --terms "sub-spec agreement interface axis scope axis tier rule check 12 edges reciprocal unpushed specs cross-run overlap"`
