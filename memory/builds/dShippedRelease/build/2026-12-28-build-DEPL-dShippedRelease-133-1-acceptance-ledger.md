# DEPL-dShippedRelease-133 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-133
**Caused-by:** DEPL-dShippedRelease-133

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by the cases `landing-written`, whose other name is `review-harness-return`, and `engine-walk`, over a bare remote
and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-133
- AC1 — `python deploy_fixture.py --case review-harness-return` — the return of a review that ran in the other clone holds that
  clone's absolute path in `report` and the clone in `root`. `read-landing` prints `disposed · 2 finding(s) · ` and the path from the
  root, and the close, which reads the report on the default branch, holds on no term, `path` among them. The file in the other clone
  confirms one finding fewer, so a read of the wrong tree would show in the count.
- AC2 — `python deploy_items.py dispose-landing <sha> <report> --root <other>` — a report outside `<other>`, one of the other clone with
  no root named, one that stands only in the other clone and one that stands nowhere each exit 2 on a line that names it. The
  `review` field, the clone, the requests and the report's place in this tree are as they were.
- AC3 — `derive_report_path` — the three spellings of the criterion each give `memory/a.md` over `C:/x`. They are three rows of
  `FX_SPELLINGS`, which `engine-walk` reads in its own process, each row held to its answer.

**The spellings of a path.** Reduced: `C:/x`, `c:/x`, `C:\x` and `/c/x`, in the report and in the root alike, and a root that ends on a
slash. Reduced with the odd part left in, so that `test_report_path` refuses it: a slash at the end of the report, a doubled one, and
a `.` or a `..` that stays inside. Refused by name: a `..` that climbs out, a folder that only begins as the root does, another drive, a
short 8.3 name, a link that leads into the folder, and another letter case past the drive. Left as given: any relative path, and one like
`C:a.md`, which names no root. Every tail of up to three parts, out of nine odd ones, was put to `test_report_path` relative and then
reduced from an absolute path, and the two answers never differed.

**Two trees.** The bytes are read in the tree the verb is called in, and a report that stands only in the other is refused and not copied.
The copy is DEPL-dShippedRelease-144's, and so is a refusal where the two files differ.

**The failing side.** A scratch run of the new checks was given each of three wrong programs. One that writes the value as given missed on
AC1 and AC2, one that keeps what follows the last `memory/` missed on the two reports outside, and one that reads the bytes in the other
tree missed on the count and on the close.

No case was added to the leg, no walk through the driver was added and no ceiling moved. Nothing was put into `engine-two-runs-queue` or
`core-routes`. The checks in `landing-written` took 30 s in a world of their own (PINNED, node d, 2026-12-28), and the ones in
`engine-walk` start no process.
Each case ran beside other runs of this pass. `engine-walk` held in 190 s (PINNED, node d, 2026-12-28).
`landing-written` held in 622 s (PINNED, node d, 2026-12-28).
`core-routes`, which holds the other disposals, held in 493 s (PINNED, node d, 2026-12-28).

**A miss whose cause is not known.** An earlier run of `landing-written` missed on one check of AC2, whose verb answered
`dead probe · the record's commit … is not here` for a landing record that was put on the hub a moment before. The next check read that
same record. It did not come back in the later run, nor in the runs of the new checks alone. `read_landing` answers it, a function this
unit leaves as it was.

**Owed.** The legs of section 7, the legs `deploy items`, `docs`, `help page commands` and `unattended kit`, `check_roles.py`, and the RED
and the green of the `New arm:` line, all at the close.
