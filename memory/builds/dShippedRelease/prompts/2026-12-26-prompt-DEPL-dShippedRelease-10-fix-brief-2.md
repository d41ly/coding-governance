# Fix brief 2: the two criteria unit 10's acceptance ledger still marks unmet

**Serves:** research DEPL-dShippedRelease-10
**Caused-by:** DEPL-dShippedRelease-10

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The first fix pass, `7f31c0c075`, returned AC11's update half and AC9's malformed-constant half unmet.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-10`: make both halves hold, in one commit, and nothing else of the spec.

### Items

1. **AC11, the class and not the next instance.** An upgrade step is pending for every target, so a step whose kit the target never installed stops its `update`: `runtime/unattended-hooks-to-packs` did, `runtime/node-salt-to-secret-ref` does, `kickoff-manifest/card-into-binding` is next. Find the one place that decides a step is pending, in `tools/govkit/upgrade_steps.py` or its caller in `tools/govkit/govkit.py`, and settle there whether a step applies to a target, from what the target's receipt or the update's own selection says is installed. A step that does not apply is neither run nor owed, and `update` prints one line saying so. A step whose kit IS installed keeps every refusal it has. Mind three cases: a kit the same update installs for the first time, a kit the target dropped since, and a step that carries a repo-wide file and belongs to no single kit. Where a step still fails on a target that does have its kit, say so and repair it only if a probe shows the cause.
2. **AC9, a malformed constant passes beside its own marker.** `tools/govkit/govkit.py#derive_version_value` reads the first dotted number after the pattern, so `KIT_CHECK_LINE_LENGTH_VERSION=one` with `gov:kit check-line-length@1.0` on the same line reads as a value. S7 puts the marker on that line. Read the constant's own value and nothing past it, and hold every carrier form the descriptors declare: shell, python, JavaScript and the marker forms. Run the changed reader over every descriptor of the tree and compare each value with what the old reader gave.
3. Bring the acceptance ledger's AC9 and AC11 blocks up to what this pass observed.

### Acceptance

On a scratch target with neither the unattended nor the runtime kit, whose receipt claims `check-kit-versions`, `update --write` releases the claim and exits 0. On one that has both kits at the image before their steps, the steps still run and hold. A malformed constant beside its marker exits 1 naming the entry, and no descriptor's value moves. Add a case for each to `tools/govkit/selftest.py`, seen red over the old code where you can run its lines alone.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-10`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A landed step's declared id, up, down and witness argv do not move: the step gate pins them.
- A record states no bare figure without a pin, and cites code as `path#symbol`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
