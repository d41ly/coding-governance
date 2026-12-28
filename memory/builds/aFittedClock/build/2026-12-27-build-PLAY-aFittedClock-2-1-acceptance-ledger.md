# PLAY-aFittedClock-2 — acceptance ledger

**Serves:** log PLAY-aFittedClock-2
**Made-by:** owner
**Caused-by:** PLAY-aFittedClock-2

`playbook render selftest` is held and did not run whole: it is owed. Every observation is of 2026-12-27 on node a, in scratch
repositories outside this tree.

- End to end, by the main loop: a scratch clone of SDR at 931b6f9 with its rule about the harness folder taken out, then
  `govkit update --write`. At 444ea8d9 its charter named gov's directory six times. At a8f6d2ac1f, and again at e4c2a55daa, it names `review-harness` six
  times and gov's directory never. A first `apply` over SDR's tree before its adoption gave the same two counts.
- The builder called `check_kit_path_arms` directly over 444ea8d9 and over its change.

**Evidences:** PLAY-aFittedClock-2
- AC1 — `resolve_kit_paths` — both receipt directories named, and the three other spellings unchanged.
- AC2 — `run_drive` — `--list` names the receipt's directory, and `--check` exits 0 over it and 1 over gov's spelling.
- AC3 — `render` — the template line says `review-harness` and the answer keeps gov's word.
- AC4 — `review-harness` — both renders name it, equal before and after the harness file exists.
- AC5 — `render` — equal bytes over this repository under both engines, and the same `drive --check` lines.
- AC6 — `help/charter.md` — "The drive section" names `review-harness` and says an adopter's rules are left as written.
- seen-red — `playbook render selftest` — red `444ea8d9` — green `5bf776a3f5` — no rewrite, the code of the base, and an anchor on the cited file for the seventh check
