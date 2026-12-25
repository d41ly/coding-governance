# TOOL-dRedeemedHarness-8 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-8
**Caused-by:** TOOL-dRedeemedHarness-8

This pass ran no merge bar and no self-test suite. Each probe is a scratch script that takes the helper
functions, the prologue's pin and the binding loop out of a suite text and drives the shipped driver with them,
under `USERNAME=runneradmin`. "The base" is the same script over the suite at e7c46530.

**Evidences:** TOOL-dRedeemedHarness-8
- AC1 — `grep -n` over the suite — `export USERNAME=daily-agent` is line 748, `unset GOV_NODE` line 749, and
  the line that sources the driver 807.
- AC2 — `--preflight tFresh` in a scratch repository after the loop and the pin — `preflight OK`, and the lease on
  the origin names the session the prologue exports, `00000000-0000-4000-8000-000000000016` (deviation 21). With the
  loop left out it is check 109 `no-binding`, and with the pin left out check 109 `cross-session`.
- AC3 — `run_mail_arm` posting from `tFx` to `build:tFy` — `mail — posted`, and `--mail read tFy` in clone B lists
  that id `open`. The base's wrapper prints `no-binding`, and a post from `fx` prints
  `the build is no build-folder name: fx`.
- AC4 — `write_lease_fixture` and `seed_lease_at` under a global config holding `user.useConfigOnly = true` alone —
  the seed prints a sha and the take-over writes `epoch: 2`. Over the base the seed prints nothing and the epoch is 1.
- AC5 — `grep -nwE 'fx|fy|fz|fxy'` from the `KICK-dKeptSession-28` header to the end of the `KICK-dKeptSession-6`
  block — one hit, the `nf_f` line; both question-witness arms of `DPR1` name `tFy`. A probe that ran those two
  arms' lines did not return in its 140 seconds (PINNED at cd25cd6411) and was not run again.
- AC6 — `--dispatch` under `s-child` over a claim of the holder whose beat is due — exit 0, `dispatch declared`, one
  `claim not written` line ending `cross-session`, and the claim and its `beat-utc` unmoved. The needle of the new
  assertion is in that output. The same call under the holder's own session moves the claim. The arm's own run in
  the suite is owed.
- AC7 — the feed block's opening lines, then one write through `write_gov_ref` — it returns 0 and the feed holds one
  line. Over the base it returns 2 with `door — not wired`.

The other wrappers were driven once each: `run_deadline_arm`, `run_notice_arm`, `run_ring_arm`, `run_request_arm`,
the `s9` loop and the `r4` recorder each write their ref, and each is refused at the base. `run_strict_preflight`
and `run_draw_arm` took the same one-line binding and were read, not driven.

What a probe of this pass found and this unit does not mend: the scratch copy of the driver in `KDS24` AC5, with the
loop and playbook kits beside it and no memory-tree kit, reads no slug grammar and refuses the post,
`the build is no build-folder name: tFix`. It posts once the memory-tree and runtime kits sit beside it. Region 8
makes other scratch copies with the library alone beside them, for the `DPR23`, `KDS21` and `KDS25` arms among
others. Those were read, not driven, and the same cause is likely there.
