# TOOL-dLinkedLibrary-24 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-24
**Caused-by:** TOOL-dLinkedLibrary-24

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes
ran on 2026-12-05 from base `0b81511d63e023c744691bd5f7a885f562f4963f`: a scratch probe that composes
fixture repositories under the run's temp directory, each with a `legs.json` manifest of a stub leg that
refuses a `BROKEN` line in `target.txt` and a lax leg that passes anything, and drives
`tools/memory-tree/gotchas.py` through its own CLI; and the criterion's own command at the worktree
root. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates
section and the RED-first observation of its `New arm:` line, the `gotchas selftest` leg's new arms,
which this ledger names nowhere else.

The retired names had these callers, each found by `git grep` at base: `tools/memory-tree/gotchas.py`
alone under `tools/` spelled `DECLARES_RE`, `declares()`, `check_ungated`, `extract_gated_scope`,
`GATED_LINE_RE`, `GATED_SCOPE_RE`, `GATED_SECTION_RE` and `--declares`, in their definitions, the
record's `declares` key, check 18's class arm, the docstring of `check_gate_token`, the selftest arms
(the `check_ungated` arms and the two `--declares` arms, removed, and the check 18 arm, inverted), the
mode's branch, the usage line and the module docstring; `tools/memory-tree/README.md`'s `gotchas.py` row
spelled `--declares`; and the replay instrument
`memory/builds/dFairHearing/build/2026-11-04-build-TOOL-dFairHearing-30-ungated.py` calls
`check_ungated`. It is a frozen build record, left as committed, and stops running against this tree as
the spec's §4 "Migration" says. `memory/map/generated/symbols.json` dropped the three retired symbols
when `gen_map.py --write` ran, and `memory/gotchas/helper-whose-only-caller-is-its-selftest.md` names
two of them in prose as history. The `--check-with-ids` arm's red record became an unanchored class,
a check 19 red, since check 18 no longer reds a class for its prose.

**Evidences:** TOOL-dLinkedLibrary-24
- AC1 — `shape: lexical` — over the probe's red fixture `--check` exited 1 printing `class fields: memory/gotchas/c-shape.md shape: 'lexical' is not one of syntactic, judgement`, and `c-badobs.md observed: 'maybe 1 2 x'` by its form; `c-legal.md`, carrying `gate:`, `planted:`, `shape: syntactic` and `observed: refused 00000000 00000000 2026-01-01`, drew no finding. With `GOTCHA_FIELDS="cause gate"` in the fixture conf it exited 1 printing `GOTCHA_FIELDS names gate`, through `tools/memory-tree/gotchas.py#read_required_fields`, unchanged. OWED: the `gotchas selftest` leg and its new arm's RED-first observation.
- AC2 — `gate: no such leg` — in the same fixture `--check` printed `check 18: memory/gotchas/c-absent.md gate `no such leg` — names a leg absent from the manifest` at exit 1, and `--observe c-absent` was refused naming it before any run. OWED: the same leg.
- AC3 — `gotchas: 1 class(es) partly-gated` — over the probe's clean fixture, after `c-gated` was observed, `--check` exited 0 printing `gotchas: 1 class(es) partly-gated — gotchas.py --report lists them` for `c-noplant`, which names the stub leg and no `planted:`, and `--report` printed `    c-noplant — no tracked plant`. With `LEG_MANIFEST` blank the classes carrying `gate:` were counted and none redded. OWED: the same leg.
- AC4 — `observed: refused` — `--observe c-gated` printed `observed — c-gated · stub leg · refused`, the record gained an `observed: refused <blob8> <hash8> 2026-12-05` line, `--check` exited 0, and `--report` counted it `gated`. After one byte of the plant was edited and staged, `--report` printed `gated 0 · partly-gated 2` with `c-gated — not observed at the plant's current blob and the leg's current argv — run gotchas.py --observe`. A fixture whose leg is red on the clean tree recorded `unobservable` with `the leg exits 1 on the clean tree`, and no `gotchas-observe-` scratch directory stayed under the temp root. OWED: the same leg.
- AC5 — `passed` — `--observe c-lax` printed `observed — c-lax · lax leg · passed`, and `--check` exited 1 printing `check 18: memory/gotchas/c-lax.md gate `lax leg` — the planted case passes the leg`. OWED: the same leg.
- AC6 — `# 1 gated class(es) left off:` — `--for-paths src/some-gate.sh` over the clean fixture listed `- [ ] c-ungated (path)` alone and printed `# 1 class(es) selected by an anchor + 0 universal` then `# 1 gated class(es) left off: c-gated` among the header lines before the first item. At the worktree root `--for-paths tools/memory-tree/gotchas.py` printed `# 0 gated class(es) left off`. OWED: the same leg, and `tier2-review self-test`, whose suite parses the checklist.
- AC11 — `memory/HYGIENE.md` — the grep printed check 18's entry and the class-keys paragraph in both files at the same line numbers, and the template rendered with `{{KIT_DIR}}` substituted differs from the render only on the placeholder lines it differed on at base; check 18 no longer asks a class to name a gate in prose. OWED: the `kit/dogfood doc parity` leg.
- AC12 — `gate status      : gated 1 · partly-gated 1 · ungated 1` — `--report` over the clean fixture after the observation printed that line directly after its `causes` line, then `    c-noplant — no tracked plant`; the stale case is AC4's. At the worktree root it printed `gate status      : gated 0 · partly-gated 0 · ungated 186` (DERIVED at the pass's tree). OWED: the same leg.
- AC13 — `python tools/memory-tree/gotchas.py --declares` — it exited 2 printing the usage line at the worktree root and in the fixture; `--check` over the clean fixture's `c-ungated`, which neither names a gate nor says it has none, drew nothing, and `--check` at the worktree root exited 0; `git grep -n -e DECLARES_RE -e check_ungated -e extract_gated_scope -- tools/` printed nothing. OWED: the same leg.

The `docs` gap for `--observe` and the retired `--declares` is the spec's §8 F11 follow-on, which the
main loop files at the close; this pass wrote no `help/` page and no `tools/govkit/usage.toml` row, and the
kit README's `gotchas.py` row now names `--observe`.
