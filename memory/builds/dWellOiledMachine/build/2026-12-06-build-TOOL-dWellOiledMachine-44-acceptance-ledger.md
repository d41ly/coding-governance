# TOOL-dWellOiledMachine-44 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-44
**Caused-by:** TOOL-dWellOiledMachine-44

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, no offender in a path this pass touched). The criteria were
observed on 2026-12-16 at base `3fbcd9c96` with this pass's change applied, each plant of
`python tools/runtime/mirror.py --fixture --plant <case>` in its own directory under `%TEMP%`; the lines below are
one whole `python tools/runtime/mirror.py --fixture` run over the committed code, which ended `mirror: fixture · 7 of
7 plant(s) held`, exit 0 (PINNED 2026-12-16).

Probed beside the plants: the stand-in over a scratch store answered `get` in seq order, held one event per
(ref, commit) under a repeated `put`, kept the newest record per path for `scan`, refused an unknown verb and
emptied on `reset`; the canonical `gov_feed_sh` block, sourced alone under `set -u` in a scratch repository,
started nothing with no relay file and started the recorded argv after an append with one (PINNED 2026-12-16).

Folded by M3, no design change:
- The fixture's build is `tFx`, its sender `tFy`, its sessions `fx-a` and `fx-b`: `fx` is no build-folder name
  under the slug grammar's default words, so `--mail notice fx` refuses before it reads anything.
- A reader prints its ` · mirror absent (<why>)` line on stderr, never on the line it answers with: the kickoff
  engine's `run_mail_notice` reads the notice's first line and its ` · fetched` tail, the card fixture compares
  that line byte for byte, and `record find`'s total line stays the one line past its rows.
- The verdict probe switches `memory.mirror` by a `git replace` of B's landed commit, so the commit sha, HEAD and
  every tree byte a verdict reads are equal under `none` and `stand-in`, and expires B's reflog first, since
  `next.py` prints a fetch's age in seconds.
- B indexes copies of the runtime and policy kits: the kickoff engine finds a sibling kit only in the tree it
  runs in.

**Evidences:** TOOL-dWellOiledMachine-44
- AC1 — `python policy.py get memory.mirror` in a scratch clone whose landed policy reads `stand-in` printed
  `stand-in`, exit 0; `check_value` over the catalogue row's shape with `read_point_names` answering no row printed
  `"stand-in" is not one of ["none"], and no [[adapter]] row at point.memory-mirrors registers it`; the registry
  read by `points.read_points` and `points.check_points` gave 26 points, 13 adapters and no finding (PINNED 2026-12-16).
  `python points.py check` itself is the `runtime points registry` leg, owed to the close.
- AC2 — `--plant lossy` printed `PASS lossy — lossy check exit 1 naming 5 missing; after rebuild exit 0, 10
  event(s), 10 pair(s) on 1 ref(s)` (PINNED 2026-12-16).
- AC3 — `--plant cross-node` printed `PASS cross-node — relayed without a tick: mail True, card True; notice: mail
  — 1 unread for tFx · d2fddc7f424d (via mirror: cross node) · local copy age unknown (--local); lookup: card —
  tFx · evidence · ref 01f183fe · read the mirror · via mirror · re-keyed into fx-b.md`, B's origin pointed at a
  missing path through its `manifest-check.sh --card --lookup --build tFx --session fx-b` run (PINNED 2026-12-16).
- AC4 — `--plant absent` printed `PASS absent — absent noted True, unmarked True, fetched True, both reads in
  11.5s`, and `--plant broken` `PASS broken — absent noted True, unmarked True, fetched True, both reads in 11.9s`,
  its adapter exiting 1 on a store path that is a file (PINNED 2026-12-16).
- AC5 — `--plant verdicts` printed `PASS verdicts — 4 of 4 verdict output(s) byte-equal (next.py {slug} exit 0 23
  line(s) · unattended.sh --plan {slug} exit 0 6 line(s) · unattended.sh --status {slug} exit 1 7 line(s) ·
  unattended.sh --claims exit 0 1 line(s)); planted copy exit 1; tree: ['mirror — 10 mirror read(s) in 3
  file(s)']`, and `python mirror.py --check-readers` over this tree printed `mirror — 10 mirror read(s) in 3
  file(s)`, exit 0 (PINNED 2026-12-16).
- AC6 — `--plant token` printed `PASS token — first relay: mirror — withheld · refs/gov/mail/tFy/a/fx-a ·
  token-shape`, the store lacking the token, the second relay printing nothing and `python mirror.py check`
  exiting 0 (PINNED 2026-12-16).
- AC7 — `grep -n "memory.mirror\|point.memory-mirrors" runtime.md` from `help/` printed lines 648, 2535, 2537, 2542
  and 2543, line 2535 `## The memory mirror: \`memory.mirror\` and \`point.memory-mirrors\`` naming both and line 2543 naming the point again (PINNED 2026-12-16).
- AC8 — `python mirror.py --fixture --plant record-relay` printed `PASS record-relay — record line 7; store held it
  True; mirror.seq 7`, B's `python gov_record.py show` ending `· via mirror <path>@<commit8>` and `python
  mirror.py check` exiting 0 (PINNED 2026-12-16).

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `tools/runtime/mirror.py --fixture`'s plants staged against a
  `read_mirrored` that prefers the mirror over local git, a `check_mirror_readers` that admits every file, a
  relay that never sends a record event, and a `put` that carries no payload.
- the legs §7 names, at the bar: `runtime points registry`, `policy fixtures`, `manifest-check self-test` (the
  seven `gov_feed_sh` carriers stay byte-identical, one md5 over each block, PINNED 2026-12-16),
  `runtime selftest`, `runtime bindings fixtures`, `routed-commits selftest` and the rest; the unattended kit's
  self-test suites are waived for this landing (README rule 8).
