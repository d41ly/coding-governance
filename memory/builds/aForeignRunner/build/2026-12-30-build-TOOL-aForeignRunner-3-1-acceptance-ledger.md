**Serves:** log TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

# Acceptance ledger — a cold brief-recorded run costs a batch

Node `a`, 2026-12-30, over the pass commit `c5a99c19`. The builder made the observations of AC2, AC3, AC4 and AC6. The main loop made those of AC1
and AC5. No suite and no merge bar ran.

**Evidences:** TOOL-aForeignRunner-3

- AC1 — two cold runs in one fresh clone whose HEAD and remote tip are both `0ac52fdf`, first with that commit's kit and then with `c5a99c19`'s, the verdict
  store removed before each — `cmp` finds no difference, exit 0 from both, over 2128 units (PINNED 2026-12-30). The time fell from 1979 s to 174 s beside other work, and to
  115 s on a quiet machine, all PINNED 2026-12-30. A second run over the store it filled prints the same bytes. At `a1e3b5ac`, past the fix pass, the cold output is the same again, in 129 s (PINNED 2026-12-30).
- AC2 — `bash <scratch>/bc_parity.sh 40` — `compared 77 · unbuilt 4 · truncated 73 · batched 158 · differ 0`.
- AC3 — `fork-count.sh <scratch>/cold.txt . --sites` — 70 and 70, where the base read 117 and 221.
- AC4 — the same probe with a `git` that exits 128 on the batch, and with one that prints half and exits 1 — `batched 0`, `differ 0` both times.
- AC5 — `check-brief-recorded.sh` over the fixture, by the arms' block of `check-brief-recorded.test.sh`, run directly — 23 assertions green, nine of them one batch failing, answering nothing or
  cut in half, over a fixture with a CRLF record, two rows and a path ending in a slash.
- AC6 — `fork-count.sh <scratch>/order.txt . --sites` — 85 and 109, a difference of 24, with the library's sites equal at both sizes.
