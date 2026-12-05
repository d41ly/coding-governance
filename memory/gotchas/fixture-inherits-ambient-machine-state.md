---
name: fixture-inherits-ambient-machine-state
description: a hermetic-looking fixture silently reads machine-global config, so it passes everywhere it was written and fails where it was not
kind: class
cause: logic
language: bash
platform: any
from: none — names its review by build and round, not by a review record and finding
---

# A fixture that reads ambient machine state it never declared

## Symptom

A self-test is green on every machine that happens to carry some global configuration, and red on
the one that does not. The failure names something inside the KIT, so it reads as a product
regression rather than as an unconfigured fixture — which is what makes it expensive.

## Where it bit

`tools/unattended/unattended.test.sh`. It builds one scratch worktree and sets `user.email` /
`user.name` on it, so it LOOKS hermetic. But it also creates a BARE origin, and check 30 builds its
ahead-commit with `git --git-dir="$ORIGIN" commit-tree` inside that bare repo. A bare repo inherits
nothing from the worktree beside it, so the call resolved identity from global config.

Node `a` has no git identity at all — no `~/.gitconfig`, no `user.*` in any config file,
`git var GIT_AUTHOR_IDENT` errors. So `commit-tree` died, `$ahead` came back EMPTY, `update-ref`
reported `fatal: : not a valid SHA1`, the arm's expected refusal never appeared, and the leg failed
naming the kit's own check-30 message. The bar had 84 of 85 green and the one red pointed at the
wrong component.

It also cost a second diagnosis: the same leg had failed in an earlier run alongside six others that
WERE environmental, so the batch got one explanation and this one rode along inside it.

It bit again in the shape audit, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-shape-reviews-compared.md`). A node's settings
stated as facts: the memory plan kept transcripts "365 days", which is one node's `cleanupPeriodDays` against a harness
default of 30, and a promotion gate would have read one node's auto-memory as a bar leg. Retention is now measured per
node, and promotion is a node-scoped reading.

## The fix

The scratch repo that gets an identity is not the only repo the fixture writes objects into. Every
repo a fixture COMMITS in gets its own identity at creation, bare ones included — not the one that
happens to be a worktree.

Ambient state a fixture can inherit without saying so: git identity, `core.autocrlf`, `init.defaultBranch`,
`$HOME`, locale, `TMPDIR`, the checkout's path and the volume it shares with the temp root. A fixture that needs one declares it.

No machine gate. The generalisable protection is that an empty capture is never fed onward — the
`$ahead` above was empty and got passed straight to `update-ref`, which is what turned a clear
identity error into an unrelated SHA1 complaint two steps later.

## It bit again as Python's UTF-8 mode

Build `dPolishedVitrine`, round 3 of its closing review. The consumer migration in
`WIRE-INTO-PROJECT.md` writes a small program that reads govkit's saved output as UTF-8. govkit
prints an em dash on every line and never reconfigures its stdout, so on Windows outside Python's
UTF-8 mode a redirected stdout is the ANSI code page, and the program raised `UnicodeDecodeError` on
byte 0x97. The fixture passed on node `d`, which exports `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`,
and would have crashed on any fresh Windows node.

Gated for that fixture: `tools/govkit/selftest.py` runs every migration block with `PYTHONUTF8=0`
and `PYTHONIOENCODING` unset, and an arm announces a skip on a node whose code page is UTF-8 anyway,
where the dependency cannot show. Locale belongs on the list above for exactly this reason.

## It bit again as the launcher's argv, and as an 8.3 TEMP

Three live arms in `tools/process-monitor/selftest.py` and one in
`tools/process-monitor/adopt-process-monitor.test.sh` asserted that the shipped
`.process-monitor.conf` roots admitted SOMETHING live. That is a claim about how the bar was
launched: a pre-push hook's argv is the absolute hook path, a bar started from a Claude session
inherits its cwd and spells no path at all, and a wide bar was green only when a sibling leg
happened to spawn an absolute path at the right moment. Fixed by planting a witness child whose
argv carries the first root, and finding THAT in scope. `tools/run-gates/run-gates.runlog.test.sh`
AC9 compared two spellings of one directory as strings; node `a`'s `TEMP` is `DAILY-~1`, which
`mktemp` keeps and git's absolute answer does not. `-ef`. Both were red on that node alone.
The launch path and the shape of `TEMP` join the list above.

## It bit again as the checkout's path and volume

The daily `held` job in `.github/workflows/remote-ci.yml` took its tree from `actions/checkout`
under the runner's workspace on `D:`, while every recorded green was earned at the primary-tree
path on `C:`. Two suites red on every held run for that alone. `skills/session-kickoff/manifest-check.test.sh`
clones the tree with `git clone --local` into a temp root on `C:`, and from `D:` that clone printed
`Improper link`, leaving no fixture for the hundred arms after it. The arm in
`tools/process-monitor/adopt-process-monitor.test.sh` that accepts the shipped
`.process-monitor.conf` refused it, because the conf's roots name the primary-tree path and the
runner had no such directory. Fixed host-side, as the `bar` job already was: the held job clones to
the same `PRIMARY_TREE`. The checkout's path, and the volume it shares with the temp root, join the
list above.

## It bit again in the check suite's ghost-tip arm

`tools/unattended/check-unattended.test.sh` built its bare origin with no identity, and its check-9
ghost-tip arm runs `git --git-dir="$ORIGIN" commit-tree` inside it. On the hosted runner, which has
no global identity, shard 2/8 of the held job printed `unable to auto-detect email address`, `$ghost`
came back empty, and `update-ref` printed `not a valid SHA1`. Fixed with the driver suite's two
`config user.` lines on the bare repo. The "Where it bit" paragraph above is no longer true of node
`a`: it now carries a global identity, so only an emptied global config
(`GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1`) reproduces the failure there.

## It bit again in the lander's fenced-landing block

`tools/push-main.test.sh` makes its fenced-landing fixture, arms 42 to 54, with a launcher that
execed the live unattended driver, so the fixture's own lease acquire read the live
`tools/playbook/fleet.toml` and the ambient `GOV_NODE`. It looked hermetic: its user and session were
planted. A node exporting `GOV_NODE`, a roster without the fixture's user, or an adopter whose
registry carries other tags refused that acquire, and the block printed a skip naming an absent
dependency; with no assertion floor the suite still ended `all cases ok`, every fenced-landing arm a
silent pass. Fixed by TOOL-dPlacedRequest-98: the fixture copies the driver's kit and the playbook kit
into a scratch kit tree whose `fleet.toml` holds its own two rows, the launcher runs that copy with
`GOV_NODE` unset, a fixture that cannot be made is a failure naming the acquire's own line, and the
suite pins its count against `FLOOR_ASSERTIONS` wherever no dependency skip fired.

The registry a fixture's driver resolves, and the node variable that selects a row of it, join the
list above. The rule for every suite's skip: a skip is admissible only when the dependency is
genuinely absent, never when a fixture step failed. A skip branch whose condition includes the
fixture's own success reads every fixture failure as an absent dependency.
