# TOOL-dMendedMail-10 — acceptance ledger

**Serves:** journal TOOL-dMendedMail-10
**Caused-by:** TOOL-dMendedMail-10

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py`).
`act-probe.sh` and `seam-check.sh` are the two probes of the spec's section 6, cut from it unchanged into a scratch
directory and run from the top of the working tree this commit was made from. The base readings are the same probe
run in that tree before its first edit. The probe stubs the network, so no ref was written.

**Evidences:** TOOL-dMendedMail-10
- AC1 — `bash act-probe.sh` — the `none` line printed `408379eedd8f` three times, as it did at the base.
- AC2 — `bash act-probe.sh` — `act`, `again` and `nine` each printed `daa909a465a3` and `other` printed
  `747a0fe5b40e`. At the base `act`, `again` and `other` printed `408379eedd8f`.
- AC3 — `bash act-probe.sh` — each of the eight malformed values printed `rc 2 out [] lines 1`. At the base each
  printed `rc 0 out [408379eedd8f] lines 0`.
- AC4 — `bash act-probe.sh` — `rc` and `py` were both 0 on the valid value's row and both 2 on the other eight. At
  the base the eight rows disagreed, `rc` 0 and `py` 2.
- AC5 — `bash act-probe.sh` — with no act the post and the landing both named `3700d42a7535`, and under the valid act
  both named `3dc78d6b44e8`. Under `act-0123456789AB` each printed `rc 2` and its own `did not derive` line, with no
  `wrote` and no `chain`; at the base both went through under `3700d42a7535`.
- AC6 — the two greps for the old promise printed `0` and `0`; `grep -c GOV_ACT` printed 4 for the verbs template and
  1 for `help/loop.md`; `cmp` of the template with `memory/guides/UNATTENDED-VERBS.md` exited 0.
- AC7 — `bash seam-check.sh`, before this commit — printed `seam held` alone.

The new arm of `unattended.test.sh` was run cut out of its suite, with the suite's own `same`: 5 assertions, all
passing over this driver. Over the base driver its AC2 and AC3 assertions failed, and over a copy that hashes `none`
as the ninth field outside an act its AC1 assertion failed. Its run inside the suite is OWED.
