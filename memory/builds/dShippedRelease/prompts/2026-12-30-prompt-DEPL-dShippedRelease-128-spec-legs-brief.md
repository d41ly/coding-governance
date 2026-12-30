**Serves:** journal DEPL-dShippedRelease-128
**Caused-by:** DEPL-dShippedRelease-126

# Brief: one unbuilt spec stops asking for a list its parent replaced by a rule, and five specs state what the code reads

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The passes of units 121, 22, 126 and 89 and the folds after them left sentences in six specs that the code at this branch's HEAD has since answered. Two of the six are still to build, and one could not be built as written.

## The brief

### Goal

Revise each of the six specs under Items in place, as one rev bump with one revision-log line each, so that each says what the code at this branch's HEAD does. The first and the third are still to build, and each revision must leave its spec buildable; no other design changes here.

### Items

Revise these six specs, and no other: the handoff's one unit id is the batch's name, and the spec of DEPL-dShippedRelease-128 stays as it is.

1. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md`, not built yet: S8, S9, S10 and AC4 add rows to `GRADING_CASES`, a list no code holds. DEPL-dShippedRelease-121 chose a rule over every case instead, by its deviation record 1153: read that record and `--case env-grading` of `tools/govkit/steps/receipt_schema_5.py`. Restate the three items as what is left of findings 9, 44 and 59 once that rule stands. Where nothing is left of one, say it is served, by which unit, and what observes it, and keep its label. AC4 then reads what the case prints at HEAD and the failing plant it owes, and any arm on the `New arm:` lines that names the list follows. Findings 9, 44 and 59 stay answered, each by a sentence a reader can check.
2. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md`: S9, section 4, its Inventory and Files touched, AC11, the arm on the plant `filled-by-kit` and section 8 spell the field `filled-by`. The row holds `kit` and `anchor` since DEPL-dShippedRelease-126, by its deviation record 1269, which this revision folds: name that record's file stem on the log line. And section 4's paragraph on the abstract row says a new `target` value changes nothing in the module; `run_sync` writes the spool whatever `target` reads, so a second value needs code there.
3. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`, not built yet: S12 says the leg `tracker mirror selftest` joins by `leg_factory.py new`. It stands since `e3585c4f3e`, and `offer selftest` and `kit walk selftest` stand too: say which of the item is left.
4. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md`: S3 states the probe of `ci-not-declared` as `must_exist` alone. The row also carries the `must_not_exist` that DEPL-dShippedRelease-89 S2 added.
5. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-88.md`: S1 states the same probe the same way.
6. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-120.md`: S4 says neither sibling spec is edited and quotes the non-goal of DEPL-dShippedRelease-89 that has since been reworded. Say what stands.
7. Read the code each sentence speaks of before you change it, and where it says something else than this brief, follow the code and say so in your return.
8. Leave every status word, every label and number, every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every generated region, and every token a hands-off bullet names that a sibling's spec is checked for, byte-identical: the checker reds a token one side drops. A reference by section or rule number that you remove leaves a stale row in `memory/project/positional-refs.txt`: name it in your return. Set each header's date to 2026-12-30 and bump `rev-<n>` alone. Each log line names what moved and this brief by its file stem.

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the six specs, in one call, prints no hit.
- `--run-checks` over the six exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
