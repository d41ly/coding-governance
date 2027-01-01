# DEPL-aFittedClock-3 — acceptance ledger

**Serves:** log DEPL-aFittedClock-3
**Made-by:** owner
**Caused-by:** DEPL-aFittedClock-3

`govkit selftest` is held and did not run: it is owed, and with it the `[-2]` and `[-25]` arms whose comments changed. Every
observation is of 2026-12-27 on node a, in scratch repositories outside this tree.

- End to end, by the main loop: a scratch clone of SDR at 931b6f9, one line of its pin block taken out, then
  `govkit update --write`. At 444ea8d9 it exits 1 naming `.governance/install.json`. At a8f6d2ac1f, and again at e4c2a55daa, it exits 0 in one run, prints
  `renormalize: re-staged` and stamps the receipt again.
- A first `apply` over SDR's tree before its adoption printed 13 lines about pinned files at 444ea8d9 and none at a8f6d2ac1f. It
  still exits 1 on both, because the `unattended` kit waits for a conf a person writes.
- The builder called `check_renormalize_guard` directly over 444ea8d9 and over its change, and once per staged break.

**Evidences:** DEPL-aFittedClock-3
- AC1 — `govkit.py apply` — both applies exit 0, over the first run's landed files, its seed and `.gitattributes`.
- AC2 — `govkit.py update --write` — exit 0 with `renormalize: re-staged`, and the receipt pair not staged.
- AC3 — `update --write` — exit 1 naming `notes.md` alone, and it is not staged.
- AC4 — `govkit.py apply` — the same under a first run: `notes.md` alone, and it is not staged.
- AC5 — `govkit.py apply` — exit 0 over a `.governance/install.json` blob holding CRLF, and it is not staged.
- AC6 — `git grep` — one definition of `read_head_diff` and four calls, and no comment of the old rule.
- AC7 — `govkit.py apply` — `logo.bin` and `flat.json` pass, and `crlf.md` is named alone.
- seen-red — `govkit selftest` — red `444ea8d9` — green `67d22c68c0` — both guards of the base, then each term of the new rule taken out in turn
- seen-red — `govkit selftest` — red `a8f6d2ac1f` — green `e4c2a55daa` — the first read that counts an earlier run's seed as somebody's work
- seen-red — `govkit selftest` — red `c5abc911c0` — green `eab994276d` — a first `apply` over an edited `.gitattributes`, and over a hidden untracked one
