# TOOL-dWellOiledMachine-50 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-50
**Caused-by:** TOOL-dWellOiledMachine-50

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/graph_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is `lifecycle_fixture.LifeWorld`, the builder
`limits_fixture.py` extends: a bare remote, the clone `a` as session `o48-s1` on fleet tag `a` and the clone `b` as
session `w18-b` on fleet tag `b`, each with a scratch `GOV_NODE_HOME`. No world touched this repository's refs,
mailbox or node home. The base was `74590207`, on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S3, F1: the canonical walk already exists at this base as `tools/lib/needs_graph.py#scan_cycles`
  (TOOL-dDeclaredLoop-12), carried inline by `backlog.py`, `loop_lib.py` and `govkit.py` under the
  `needs_graph_py` row of `tools/lib/resolve-python.test.sh`. `wait_graph.py` carries that block as one more copy,
  which the existing row's population grep reads; no `tools/lib/scan_cycles.py` was made and `backlog.py` was not
  touched. Its walk, once `_scan_cycles`, is `backlog.scan_cycles`, so AC5 compares that with the inline copy.
- S2 with S5: a parent whose state reads `incomplete` or `withdrawn` is terminal, so it makes no `parent hold`
  edge; the parent read hands each such parent's dependents to the release instead.
- S1: the half-deadline is asked in the sweep's one sighting call, beside each wait's whole deadline. Each
  `deadline` line now carries the seconds it was asked for, so the two answers for one declaration commit do not
  collide. A wait the sweep woke or raised is not asked.
- S2: an open build is every build folder holding a README. Its `parents:` and `opened:` are read from the README's
  front matter by `wait_graph.py` itself, since a kit imports no sibling kit. The mailbox is read once per build
  with `--mail read <build> --sent`: the first read fetches, and the rest read `--local`.
- S4: `raise_owner_item` takes a `note`, one more body line, which carries `cycle: <a> → <b> → <a>`. The newest member
  is the latest README `opened:` date, with ties going to the greater slug.
- S5: "already moved off the parent's interface" is a dependent whose state reads `planning`, the release's own
  `to`. That dependent is skipped. A `withdraw-too` dependent stays where it is, and its `owner-write` item, keyed
  by the parent, is the mailbox's duplicate at a later sweep. The record's witness is the clone's HEAD.
- S7: the builds are `fxHalf`, `fyHalf`, `fxCyc`, `fyCyc`, `fxPar` and `fzDep`, because the slug grammar refuses
  `fx`. The parent's and the dependent's moves are planted as `Gov-Transition` trailers the reader reads. The
  waits are of kind `pause` with the outcome `default`, so a wait past its whole deadline raises no owner item.
  `parent-incomplete` copies the kits into the clone (`kits=True`), because `position.py` resolves the playbook
  kit's tag resolver under the repository it reads, and exits 2 on a terminal build without it.

Observed, each case under its own world. CASE_BOUND_S 3600 bounds a case's wall clock. HALF_DEADLINE_S 120, <!-- PINNED 2026-12-15 -->
CYCLE_DEADLINE_S 300 and TRIGGER_S 60 are the planted deadlines; all are constants of the fixture. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-50
- AC1 `--case half`, 139 s: `fxHalf`'s wait on `refs/gov/leases/fyHalf/build` was swept at 48 s and at 74 s of its <!-- PINNED 2026-12-15 -->
  120 s deadline. The first sweep printed no `graph —` line. The second printed `graph — 2 build(s) · 1 edge(s) · <!-- PINNED 2026-12-15 -->
  0 cycle(s)` and `edge — fxHalf → fyHalf · wait refs/gov/waits/fxHalf/483e871513df`. It was run again, 102 s, <!-- PINNED 2026-12-15 -->
  after `wait_graph.py`'s last edit, which the other cases' runs predate. That edit reads a mailbox read the driver
  refuses as unread and names a repeated unread source once. The rerun swept at 48 s and 69 s and held the same. <!-- PINNED 2026-12-15 -->
- AC2 `--case two-builds`, 267 s: with `fxCyc`'s open question to `build:fyCyc` and `fyCyc`'s wait on <!-- PINNED 2026-12-15 -->
  `refs/gov/leases/fxCyc/build` past half, the first sweep printed `· 2 edge(s) · 1 cycle(s)`, the edges `fyCyc →
  fxCyc · wait refs/gov/waits/fyCyc/6e23ab6cd3db` and `fxCyc → fyCyc · mail question 876ac6149b7c`, and posted one
  `owner item cycle fxCyc fxCyc+fyCyc` whose body holds `cycle: fxCyc → fyCyc → fxCyc`.
- AC3 `--case two-builds`, the same run: each of the three sweeps met the cycle, the second and the third printing `owner item —
  already open`. Exactly one `owner item cycle` message existed after the third, which ended 217 s into the 300 s <!-- PINNED 2026-12-15 -->
  deadline.
- AC4 `--case parent-incomplete`, 900 s over three worlds: `fzDep`'s parent `fxPar` last moved `designing -> <!-- PINNED 2026-12-15 -->
  incomplete`. Under `replan` and under `adopt-parent-work`, the first sweep printed `release — fzDep · parent fxPar
  incomplete · route <value> · parent fxPar · move designing → planning · item.deploy.parents` and `loop: recorded ·
  designing -> planning`, and one such transition commit stood. Under `withdraw-too`, it posted one `owner item
  owner-write fzDep fxPar` and recorded nothing. Each second sweep built the graph again and added nothing: `skipped:
  state planning` after a move, and `owner item — already open` under `withdraw-too`.
- AC5 `--case backlog-parity`, under 1 s: entered at each of `fxPar`, `fyCyc` and `fzDep`, with a second cycle <!-- PINNED 2026-12-15 -->
  through a node the live predicate leaves out, `backlog.scan_cycles` and `wait_graph.scan_cycles` each returned
  `[('fxPar', 'fyCyc', 'fzDep')]`.
- AC6 `grep -n "deps.on-parent-withdrawn" runtime.md`, run in `help/`: the grep named line 1686, in the section <!-- PINNED 2026-12-15 -->
  `## The wait graph: two builds waiting on each other, and a parent that ends incomplete` at line 1650. The page <!-- PINNED 2026-12-15 -->
  names the four sources at lines 1669 to 1674 and the half-deadline trigger at line 1655. <!-- PINNED 2026-12-15 -->

The arm's RED was not observed in this pass, apart from one plant run by accident: `unrotated` on
`backlog-parity` failed all three checks, the inline walk returning the cycle once per member. The other plants are
`every-sweep` on `half`, `cycle-key-by-time` on `two-builds`, and `release-twice` on `parent-incomplete`, which reds
only the `withdraw-too` checks.

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/graph_fixture.py`, is wired into no leg, since its `parent-incomplete` case took
  900 s in this pass. Its RED is owed once per plant. <!-- PINNED 2026-12-15 -->
- The legs §7 names: `policy fixtures`, `unattended kit gate`, `memory hygiene`, `python resolver` (its
  `needs_graph_py` row now reads `wait_graph.py`'s copy too), `spec tokens`, `codebase-map gate coverage`,
  `codebase-map kit selftest`, `drift-audit selftest`, `runtime selftest` and `runtime points registry`.
  `waits_fixture.py`, `limits_fixture.py` and `lifecycle_fixture.py` were not run in this pass. Each sweep they
  drive now also asks the half-deadline, and each `deadline` line now carries its seconds. `loop_parents.py
  --selftest` was not run either; its `withdrawn-parent` and `incomplete-parent` plants were run through
  `--fixture` and answered as before.
- `lexicon naming predicates` ran in this pass: OK at `VERB_OFFENDER_PIN` 1478, so `.lexicon.conf` is unchanged. <!-- PINNED 2026-12-15 -->
