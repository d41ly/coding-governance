**Serves:** journal TOOL-dLinkedLibrary-25
**Caused-by:** TOOL-dLinkedLibrary-25

# Brief: the build run's fork sweep — the 23 open F-items of 17 specs (PINNED at `1f80ac23`) resolved under the mandate

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Fold each pick below into its spec, so that `bash tools/unattended/unattended.sh --plan dLinkedLibrary --paths`
still grades your spec READY and it says, in every section, what its pick builds. The run is the build run of dLinkedLibrary, under the
standing mandate its README at BASE `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1` is. The build method's M3 delegates
the owner's resolver authority for this build's own forks to the run; every fork here was written on 2026-12-03
from the record `memory/builds/dLinkedLibrary/build/2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck.md`
with "Open: the owner's choice", and the run decided each by M3's rule: the most feature-rich survivor of the
three vetoes, tie-broken by fewer open questions and then by reuse of a seam. In every case below that is the
spec's own recommendation, and no pick trips veto 2 or 3: none adds an external dependency, an install
location, a public surface or a governance-carrier change, and none widens a security, data or write surface.

### Items

Revise the one spec your handoff names, and no other: each spec is folded in its own pass, just before its unit's
build pass, because the driver grades every pass in the build's declared order. Each spec is
`memory/builds/dLinkedLibrary/spec/*-spec-TOOL-dLinkedLibrary-<n>.md`. The picks of the other specs are listed so
you read your spec's siblings as the run decided them; where a sibling's pick changes your spec, the list says so
under your spec's number.

1. Each fork is already marked in place by the main loop, its mark and fork record at the end of its F-item
   span, in the spec format's §8 "The fork record" shape: leave every mark and record byte-identical.
2. Fold each pick through the spec: every section the fork names as changing under that option (Scope steps,
   Files touched, Acceptance criteria, the Gates leg line, §10) now says what the pick builds, and nothing still
   describes a losing option as the plan. A sibling pick the cross-spec list below assigns to your spec is folded the same way,
   in your spec. Re-read the code each change cites at HEAD before you write it, and cite it as `path#symbol`.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every
   clause token a carried clause quotes, byte-identical. Leave every fork already RESOLVED as it is.
4. Bump `rev-<n>` once per spec you touch, its status and other header cells unchanged, and add one line at the
   end of its revision log in the log's existing form:
   `- rev-<n> · 2026-12-04 · <headings touched> · F<n> resolved under the mandate (<pick>) and folded, by the brief 2026-12-04-prompt-TOOL-dLinkedLibrary-25-fork-sweep-brief.`
5. Run your role's three gates over every spec you touched, then
   `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary <your unit id>`, and fix every
   finding. Do not commit: the main loop commits each spec as its own pass.

The picks, grouped by the specs they touch. Rankings put the pick first, as the record requires.

Cross-spec effects, each folded in the pass of the spec it changes:
- spec 1 and spec 19: 4 F8 (a) — the anchor carries the full tag `gov:feature feature.<name>`, as the landed
  `tools/playbook/record_extract.py#FEATURE_RE` reads it; spec 1's `anchors` strings and spec 19's criteria
  follow it.
- spec 42: 3 F4 (a) — spec 3 names `tools/codebase-map/house_index.py` in its S3, S6, AC4 and AC7, so spec 42's
  S1 to S4 change nothing; its fold adds one revision-log line saying so, status unchanged, and the main loop
  retires the unit by `--rescope`.
- spec 15: 14 F3 (a) and 15 F4 (a) are one choice — both modules in the playbook kit.
- spec 16: 14 F3 (a) homes `gov_code.py` in the playbook kit, so 16 F4 (b)'s `requires_if` row names that kit.

**Batch 25** — specs 25, 12, 13
- 25 F5: (a). options: (a) > (b) > (c)
- 12 F4: (a). options: (a) > (b) > (d) > (c)
- 13 F4: (a). options: (a) > (b)

**Batch 22** — specs 22, 8, 9
- 22 F5: (b). options: (b) > (a) > (c)
- 22 F6: (a). options: (a) > (b) > (c) — Files touched gains `tools/memory-tree/tree_lib.py`, and the leg line
  the legs its guard trips
- 8 F6: (a). options: (a) > (b) — the same answer TOOL-dLinkedLibrary-1 §8 F5 takes
- 9 F4: (b). options: (b) > (c) > (a)

**Batch 4** — specs 4, 1, 19, 17
- 4 F5: (a). options: (a) > (b) > (c)
- 4 F6: (a). options: (a) > (b)
- 4 F7: (a). options: (a) > (b) > (c) — `tools/memory-tree/extract_code.py` a copy under the `extract_code`
  `PARITY_ROWS` row, a scope item of this unit
- 4 F8: (a). options: (a) > (b) — the anchor carries the full tag `gov:feature feature.<name>`; S2, S8 and §4
  "The line" of spec 4, the `anchors` strings of spec 1 and the criteria of spec 19 follow it
- 1 F5: (a). options: (a) > (b)
- 19 F4: (a). options: (a) > (c) > (b)
- 17 F5: (a). options: (a) > (b) > (c)

**Batch 14** — specs 14, 15, 16, 46, 21
- 14 F3: (a). options: (a) > (d) > (b) > (c) — `tools/playbook/gov_code.py`
- 15 F4: (a). options: (a) > (c) > (b) — decided with 14 F3 as one choice
- 16 F4: (b). options: (b) > (c) > (a)
- 16 F5: (b). options: (b) > (a) > (c)
- 46 F3: (a). options: (a) > (c) > (b)
- 21 F3: (a). options: (a) > (b) > (c)

**Batch 3** — specs 3, 42, 53
- 3 F4: (a). options: (a) > (b) — spec 3's S3, S6, AC4 and AC7 name `tools/codebase-map/house_index.py`. Spec 42
  then has nothing left to change: add to spec 42's revision log one line saying its S1 to S4 are now carried by
  TOOL-dLinkedLibrary-3 under this pick, its status unchanged; the main loop retires the unit by `--rescope`.
- 3 F5: (a). options: (a) > (b) > (c)
- 53 F3: (a). options: (a) > (b) > (c)

### Acceptance

`bash tools/unattended/unattended.sh --plan dLinkedLibrary --paths` grades your spec READY, it carries exactly one new rev and one new revision-log line, and your three gates print no finding
for it.

### Gates

The naming lexicon over your specs; `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`
per spec; `python tools/check-spec-tokens.py --spec <path>` per spec.

### Non-goals

No code. No spec but the one your handoff names. No fork already resolved re-opened, no pick re-decided, no commit.
