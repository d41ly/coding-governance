**Serves:** journal TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-2
**Caused-by:** TOOL-dWellOiledMachine-2

# Brief: dWellOiledMachine's build run adopts the shrink-list verb unit 2 is blocked on

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 2's builder handed its spec back (run wf_e9287114-b29): spec 2 S6 grades and writes `next.py`'s laggard list
through `policy.py lists --check|--write <population> --derived <file>` as a subprocess, and that arm is not built.
`tools/policy/policy.py#main` takes `lists --check` and `lists --write` with no further arguments, plus
`lists --derive|--marks <name>`, and prints its usage with exit 2 on anything else. The arm is ask
KICK-dKeptSession-90, filed by this run against dKeptSession and unscheduled there. A blocker between this build and
its own landing is a discovery adopted through `--rescope --act add`, so this run adds TOOL-dWellOiledMachine-974,
which builds that arm and closes the ask from here, and unit 2 consumes it. Author spec 974 and revise spec 2 so a
builder builds each from its own text, 974 first.

### Items

1. Spec 974 at `memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-974.md`, in the shape
   `memory/TEMPLATE-SPEC.md` gives: Tier-2, status `DEFERRED`, `rev-1`, base the current HEAD, stream tooling,
   order 14, `· advances TOOL-dWellOiledMachine-62` and `· closes KICK-dKeptSession-90` on the status line,
   `**Derived:** PLAY-dClosedLoop-2`.
2. Spec 974's scope is exactly the ask's acceptance: `policy.py lists --check|--write <population> --derived <file>`
   grades or writes any registered `[[ledger]]` population's shrink list through the existing
   `check_shrink_list` and `write_shrink_list`, and exits 1 on a grown list. Read those functions, their callers and
   the `[[ledger]]` registry in `tools/govkit/registry.toml` in the tree, and design the arm as a thin adapter over
   them: no copy of their logic, and an unregistered population refused by name.
3. Its acceptance criteria are observations a pass makes without a suite: a probe of the arm over a registered
   population green, one over a planted grown list exiting 1, and one over an unregistered name refused. The arm's
   self-test case is a `New arm:` line in section 7. Files touched names every path it writes, `help/` included
   where the verb is user-facing, plus `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README. Section 7's
   leg line comes from `python tools/check-spec-tokens.py --legs-for <spec>`.
4. Revise spec 2 once: its edge on the arm becomes consumes-from TOOL-dWellOiledMachine-974, built before it, in the
   header and section 3; S6, S7, AC5 and section 8 F5 cite the arm by unit 974's spec rather than as unbuilt; and
   its revision log names this brief by its file stem. Leave its design otherwise as it stands and its status word
   as it stands.
5. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over both specs, and leave both
   printing no finding.

### Acceptance

Spec 974 exists at its path, rev-1, DEFERRED, closing KICK-dKeptSession-90, a thin adapter over the existing
shrink-list functions; spec 2 reads one revision higher, consuming from 974; both commands under Gates print no
finding over each.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.

### Non-goals

No code. No spec other than 974 and 2. No edit to dKeptSession's folder: the main loop marks its ask row. No unit
added, retired or superseded beyond 974.

### Limitations

Write only those two spec files. Commit nothing: the main loop commits them with the rescope row.

### Reuse

`tools/policy/policy.py#check_shrink_list` and `#write_shrink_list`, and spec 962, the precedent for a unit this run
added.
