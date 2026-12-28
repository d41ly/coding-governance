# TOOL-aNamedLanding-2 — acceptance ledger

**Serves:** journal TOOL-aNamedLanding-2
**Caused-by:** TOOL-aNamedLanding-2

No merge bar, no self-test suite and no gate leg but the naming lexicon ran over this tree. The criteria were read in one
scratch adopter: its bare remote's HEAD is `main`, which declares `land`, and `land` holds the kit, its conf, a stub bar and
the real lander. Each new arm was cut out of its suite and run alone, over the base `47e25dabd9` and over this change.

**Evidences:** TOOL-aNamedLanding-2
- AC1 — `anchor-ref: refs/heads/land` — preflight, prepare, close, land and `--landed` each exit 0, both bars saw land's tip as `GATE_PUSH_BASE`, `--landed` names `refs/heads/land`, and `main` is where it was. Over the base the preflight refuses.
- AC2 — `SAME preflight-undeclared` — the refusal with the file removed, a successful preflight and the pass-order leg are byte-identical to the base's, with the same count of `ls-remote` calls; the gate's output is the base's but for three line numbers of the driver, deviation 4.
- AC3 — `anchor refs/heads/land at` — on a run already opened, whose pushed branch names itself; deviation 2 says why not on a first preflight. Over the base the quiet reader answers `refs/heads/main`.
- AC4 — `check 28 FAILED` — for two lines, an empty file and a branch the remote does not hold beside `x/refs/heads/gone`; check 27 for a second ask that fails and for one the bound kills, 30 for a tip never fetched, 29 for `GOV_DEFAULT_BRANCH=main`. No state records an anchor, and the quiet reader gives its reason. The count of `fail` sites in the driver is the parent commit's. Over the base each state is taken as `main`.
- AC5 — `range 756d654b..8c380a11` — land's tip to HEAD, the same with `GATE_PUSH_BASE` at land's tip, and `range whole` with it at main's. Over the base the range starts at main's tip and the two push bases answer the other way round.
- AC6 — `ls-remote=2 check9/15=0` — over AC1's landed clone, where checks 7 and 24 name land's tip as the advertised one; one check 9 line naming the file, exit 1 and two calls for a two-line file and for a branch the remote does not hold. Over the base check 29 reds the landed record and neither bad file is named.
- AC7 — `68827` — the render's size and its row, the two files byte-identical, and `governance/landing-branch` named in the render. Over the base the render does not name the file.

The unit was laid again over main at `b917efc76f`, by the main loop. Seen again there: AC1's whole run, 12 of 12 steps
(PINNED, 2026-12-28) to `refs/heads/land` with the declaration, and the same run refused at the preflight by check 16
without it; the pass-order and the gate arms, green over this change and red over unit 1's commit; and the driver suite's
arm, green. AC7's figure is that base's. The other lines are what was observed over the first base.

The suites are owed to the main loop: `tools/unattended/unattended.test.sh`, `tools/unattended/check-unattended.test.sh` and
`tools/unattended/check-pass-order.test.sh`. So are the legs of spec section 7.
