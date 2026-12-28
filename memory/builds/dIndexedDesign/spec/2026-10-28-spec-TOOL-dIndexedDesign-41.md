# TOOL-dIndexedDesign-41 — the design-exit refusals add no net `fail` site, so `unattended.sh` stays within its refusal ceiling at every pass tip

**Status:** CLOSED · rev-5 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 18 · advances TOOL-dIndexedDesign-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-41-deviation-411.md](../build/2026-10-28-build-TOOL-dIndexedDesign-41-deviation-411.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-41-deviation-412.md](../build/2026-10-28-build-TOOL-dIndexedDesign-41-deviation-412.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-41-promoted-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-41-promoted-fix-return.md) | research | TOOL-dIndexedDesign-46 |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-41-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-41-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-41-deviation-634.md](../build/2026-12-27-build-TOOL-dIndexedDesign-41-deviation-634.md) | deviation | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-41-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-41-1-spec-writer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-41-promoted-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-41-promoted-fix-brief.md) | research | TOOL-dIndexedDesign-46 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-41-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-41-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-41-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-41-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-46 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of units 31 to 38
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md`)
confirmed finding **id 3 at HIGH**, report item **H3**, the item's only id. At `04fefcde5c`
`check-arms.py --emit-floors` prints a census of 352 fail branches and refusal sites for
`tools/unattended/unattended.sh` (PINNED there), and `REFUSAL_CEILINGS` in `.memory-tree.conf` caps it at the
same 352, so no slack is left. `TOOL-dIndexedDesign-16` S7 (order 3) adds `check_design_exit` with its own
`fail 49` refusal. `TOOL-dIndexedDesign-38` S5 keeps exactly one site inside that new function and
retires none, so the census passes the ceiling by one. Its S7 claim that the census stays at or under it is
false, and its AC5 cannot pass. `TOOL-dIndexedDesign-1` (order 4) and `TOOL-dIndexedDesign-3` (order 16) add
refusals too, while S5 to S7 land only at order 17.

This unit makes the design-exit refusals net-zero in the passes that add them. `check_design_exit`
returns a composed message and fails at no site of its own. `--dispatch` refuses through its existing
THIN site, made a composed site one helper holds. The one new site `--phase BUILDING` needs is paid for by
folding two byte-identical `fail 9` sites into one. It repairs `TOOL-dIndexedDesign-38` and takes order 18, one above
unit 38's 17.

## 2. Scope (IN)

- **S1** — In unit 16's pass commit, an act ahead of this unit's order:
  - `check_design_exit` holds no `fail <n> "` site. On a refusal it sets `_dx_msg` to the composed
    message, naming the slug, the first finding and `design.coverage`, and returns 1.
  - The THIN site sits in `tools/unattended/unattended.sh#check_unit_spec`, which `--dispatch` and
    `--check-specs` share, and the design exit is read in `verb_dispatch` after that call returns. So the
    site moves into one helper both call, `print_unready_refusal <unit> <spec>`, holding the one composed
    site `fail 49 "--dispatch declares a build pass for a unit $_d_why: $unit ($_d_spec)"`. `_d_why`, set by
    the caller, holds the THIN clause in `check_unit_spec` and `_dx_msg` in `verb_dispatch` (§8 F2).
    `--check-specs` reads no design exit, and prints its THIN refusal through the same helper.
  - At `--phase BUILDING`, `verb_phase` refuses through one new site, the refusal unit 16 S7 gives it,
    whose message opens with the literal `the move into BUILDING is refused by the Design exit: ` and
    ends with `$_dx_msg`.
  - The two `fail 9` sites, one in `verb_preflight` and one in `write_preflight_record`, whose message is
    "the run-state file's generated markers are malformed — exactly one open and one close, close after open:
    $rel", byte for byte the same, become one site in `check_run_markers <run-state file>`, which holds their `region` test and both call. The text the
    driver suite's arms assert does not move.

  Net: zero sites at unit 16's pass tip. Observed by AC1 and AC2.
- **S2** — In unit 1's pass commit, an act ahead of this unit's order: unit 1's `_hov` policy-read
  refusal and its per-unit hand-off refusal set `_dx_msg` inside `check_design_exit` and add no site.
  This is unit 38 S6, landed earlier. Observed by AC1.
- **S3** — In unit 3's pass commit, an act ahead of this unit's order: unit 3's unreadable
  `review.design` refusal adds no site. Landed code holds that refusal at one site of its own, the
  `fail 55` of `tools/unattended/unattended.sh#read_design_review`, which `check_authorization` calls and
  the driver suite arms; whatever unit 3 moves in the read, its refusal stays that site. This is unit 38 S7,
  served. Observed by AC1.
- **S4** — Unit 38 S5 to S7 are true before unit 38's pass, and S5 now reads "no net new site". Unit 38's
  ledger carries the note `TOOL-dIndexedDesign-41 S4` under AC5's answer, naming `check-arms.py`.
  Observed by AC3.

## 3. Non-goals (OUT)

- `REFUSAL_CEILINGS`: unchanged. A raise takes the retirement review and a dated DECISIONS.md id
  (`tools/memory-tree/check-arms.py#cmd_check`), and unit 38 §8 F2 refused one (§8 F2).
- The refusal codes and their wording, beyond the one composed site: units 16, 1 and 3.
- The verbs guide's refusal list: unit 1 S6 and unit 16 S12, and report id 9's item in
  `TOOL-dIndexedDesign-46`.
- The report's left-shift checklist entry. No clause of this build names it.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-16` — S7's `check_design_exit` and its two callers, whose refusal S1 composes into existing sites in that unit's own pass commit (id 3)
- **consumes-from** `TOOL-dIndexedDesign-1` — its `_hov` read and per-unit hand-off refusals, which S2 composes into `_dx_msg` in that unit's own pass commit (id 3)
- **consumes-from** `TOOL-dIndexedDesign-3` — its unreadable `review.design` refusal, landed as the one `fail 55` of `tools/unattended/unattended.sh#read_design_review`, to which that unit's pass adds no site, as S3 states (id 3)
- **consumes-from** `TOOL-dIndexedDesign-38` — S5 to S7, AC5 and §8 F2, which S4 finds true before that unit's pass (id 3)
- **hands-off** `TOOL-dIndexedDesign-47` — AC2's armed half, which that unit replaces with a staged break deleting the THIN arm in a scratch clone (id 1)
- **hands-off** `TOOL-dIndexedDesign-48` — S1's composed THIN site, whose literal run that unit supersedes with one no other site or arm line carries (id 10)
- **hands-off** `TOOL-dIndexedDesign-49` — S1's `_d_why` and S2's `_dx_msg`, whose assignments that unit reads as the causes each needing its own arm (id 19)
- **hands-off** `TOOL-dIndexedDesign-51` — AC1's three named passes and AC2's "second" plant, which that unit supersedes with a census at every commit changing the driver (id 20)
- **hands-off** `TOOL-dIndexedDesign-53` — S3's site, the landed `fail 55` that unit names, AC2's census fixture and S4's ledger note, beside which its S1 note sits (ids 2, 13 and 18)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- In `tools/memory-tree/check-arms.py`, `FAIL_RE` finds a site line by line, so a site in a helper counts
  once however many callers it has. `signature` keeps the longest literal run of the message, dropping named
  interpolations and not positional ones, so the helper takes its values as named locals. `branches` refuses
  a site whose run is shorter than 12 characters, so a bare `fail 49 "$_msg"` is refused as unarmable.
- `tools/unattended/unattended.sh#check_unit_spec` holds the THIN refusal. Two arms of
  `tools/unattended/unattended.test.sh` assert its whole text, one under `--dispatch` and one under
  `--check-specs`, each holding the prefix `--dispatch declares a build pass for a unit`.
- The two `fail 31` sites the audit named are one site already: TOOL-dPlacedRequest-4 merged them, in
  `tools/unattended/unattended.sh#verb_landed`, to pay for a check of its own. Of the driver's `fail`
  messages, one signature alone is carried by two sites, the `fail 9` pair S1 folds; two arms of the suite
  assert its text.
- `REFUSAL_CEILINGS` in `.memory-tree.conf` holds `tools/unattended/unattended.sh` at 352 and `ARMS_FLOORS`
  at `352:348` (both PINNED at `04fefcde5c`), so the census may neither rise nor fall in a pass. S1's fold and its
  new site land in one commit.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `_dx_msg`, `_d_why` | shell variables in `unattended.sh` | none: variables are not graded |
| `print_unready_refusal`, `check_run_markers` | shell functions, `unattended.sh` | `sh.function`, answered OK by `lexicon.py --suggest` |

### Migration

None.

### Rollout

S1 lands in unit 16's pass (order 3), S2 in unit 1's (order 4) and S3 in unit 3's (order 16), each ahead
of this unit's order. Each unit's Edges block names its item, and its builder reads it there. S4 and
AC1 to AC3 are this unit's own pass at order 18, beside `TOOL-dIndexedDesign-40`, which writes no shell
file. That pass changes no line of the driver or its suite, and carries the repairs of
`TOOL-dIndexedDesign-38` its build brief hands it, each named by its path under Files touched. `harness arms (fail branches armed or pinned)` reads green at every tip from unit 16's on.

### Files touched (estimate)

- `tools/unattended/unattended.sh`: S1 to S3, in the passes of units 16, 1 and 3
- `tools/unattended/unattended.test.sh`: the composed sites' arms, unchanged in text, in those same passes
- `memory/builds/dIndexedDesign/build/`: S4's ledger note and the recorded censuses
- `tools/memory-tree/check-memory-hygiene.test.sh`: one variable takes its backtick from an escape, since the
  shell-hygiene scan read the literal one as a command substitution feeding a loop
- `memory/project/shell-role.txt`: the driver's row lowered to its measured count, since a shell file under its
  row fails the ledger leg

### Alternatives rejected

- **`fail 49 "$_msg"`, the corrected fix's literal form.** Lost to `check-arms.py`'s `branches`: a site with no
  literal run of 12 characters is refused, so the composed site keeps the THIN prefix instead.
- **Raise the ceiling.** Lost to the conf's own terms: a raise follows a retirement review that found no
  candidate, and the `fail 9` pair is one.
- **Retire a site no arm reaches.** Lost on evidence: the two `fail 9` sites are one message at two calls,
  which is a fold, not a deletion of a refusal.

## 5. Production-readiness checklist

- security — no refusal is removed. The folded pair still refuses on both paths.
- perf / scale — none.
- error / empty / loading states — every refusal still names its cause; the composed sites print the
  same text as before for THIN and for malformed run markers.
- observability — `check-arms.py --report` names each composed site's signature.
- risks — an arm keyed on the THIN or the run-marker wording must still match the kept literal run. AC2
  checks the census and the arms together.
- testing — AC1 to AC3 by `check-arms.py` at each pass tip, the driver's own arms and a ledger grep.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/check-arms.py --emit-floors` runs in a worktree at each of the
  pass commits of units 16, 1 and 3, it prints `tools/unattended/unattended.sh` at or under the count that
  file's token of `REFUSAL_CEILINGS` in `.memory-tree.conf` holds at that commit, every time, and that token
  is the run's BASE one.
  Red when: a pass adds a net site, or raises the ceiling.
  figure: the ceiling reads 352 at `04fefcde5c`, PINNED there; the check re-reads it.
- **AC2** — When `python tools/memory-tree/check-arms.py --report` runs at unit 16's pass tip, the
  composed THIN site and the folded `fail 9` site each read armed. When a scratch copy of
  `unattended.sh` gets a second literal `fail 49 "` site inside `check_design_exit`, `--emit-floors` over
  it prints one more than before.
  Red when: a composed site reads unarmed, or the census does not move on the planted site.
- **AC3** — When `grep -n "TOOL-dIndexedDesign-41 S4"` runs over unit 38's acceptance ledger, it prints
  the note under AC5's answer naming `check-arms.py`.
  Red when: the note is missing or stands as its own `- AC` line.
  permission: at this unit's pass, after unit 38's.

## 7. Gates

`harness arms (fail branches armed or pinned)` · `unattended kit gate` · `memory hygiene` · `recall floor` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test`

## 8. Open questions

- **F1 — How do three items land in passes long before this unit, when the harness places a repair
  after the unit it repairs?** Options: (a) each item is an act in the pass that adds its refusal, named
  in that unit's Edges and this Rollout, with AC1 reading each pass tip. (b) Every item at this unit's
  pass. (c) Raise the ceiling. (b) leaves the census at 324 or more from order 3 to 17. (c) is an owner
  turn (veto 2). RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the one survivor. widens: none · relaxes: none
- **F2 — How do the two refusals stay net-zero now that the THIN site is shared and the `fail 31` pair is
  already one?** Options: (a) the THIN site moves into a helper `check_unit_spec` and `verb_dispatch` both
  call, and the `fail 9` pair is the fold that pays for the `BUILDING` site; (b) the design exit is read
  inside `check_unit_spec`, so the site stays where it is; (c) the `BUILDING` refusal composes into
  `check_phase_gates`' one `fail 82`; (d) raise the ceiling. (b) makes `--check-specs`, which a spec writer
  runs before any carrier is committed, refuse on the build's coverage. (c) refuses under another code and
  under words naming an owner gate, and leaves AC2's folded site with nothing to read. (d) fails the conf's
  terms while a candidate stands. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) > (c) > (b) >
  (d) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, promoted from the round-1 spec audit of units 31 to 38, id 3
  (HIGH, item H3), on the skeptic's corrected fix with its literal-run correction, repairing
  TOOL-dIndexedDesign-38 S5 to S7 and AC5.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-47, TOOL-dIndexedDesign-48, TOOL-dIndexedDesign-49,
  TOOL-dIndexedDesign-51 and TOOL-dIndexedDesign-53, promoted by the round-1 spec audit of units 39 to
  46; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test`, `tier2-review self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §1 · §2 S1, S3 · §3 Non-goals, Edges · §4 Evidence, Inventory, Alternatives rejected · §5 · AC1, AC2 · §7 · §8 F2 · §10 · the census and its ceiling both read 352, the THIN site moved into `check_unit_spec`, which `--check-specs` shares, so S1 holds it in one helper; the `fail 31` pair is one site already, so the byte-identical `fail 9` pair is the fold; the unreadable `review.design` refusal is landed as `read_design_review`'s one site; line citations became symbols; the edge from TOOL-dIndexedDesign-3 names that landed site, and nothing joins it, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-5 · 2026-12-27 · §4 Rollout, Files touched · folds `2026-12-27-build-TOOL-dIndexedDesign-41-deviation-634` against the pass commit d9dda24bdc: the pass writes the hygiene suite and the shell-line ledger, each a repair of TOOL-dIndexedDesign-38, and no line of the driver or its suite, S1 to S3 having landed in the passes the Rollout names, by `2026-12-26-prompt-TOOL-dIndexedDesign-53-fold`.

## 10. Reuse audit

The seams are the driver's existing refusal sites, the THIN site of
`tools/unattended/unattended.sh#check_unit_spec` and the `fail 9` pair of `verb_preflight` and
`write_preflight_record`, the helper shape
`tools/unattended/unattended.sh#check_order_verb` already gives two callers of one site, and
`check-arms.py`'s census as the measure. No new refusal mechanism is written. The probe
`python tools/codebase-map/reuse_lookup.py "compose several refusal messages into one existing fail site"`
(retired since by TOOL-dLinkedLibrary-3) ranked `fail`, `refusal`, `Refusal`, `DesignRefusal` and `read_id_list_refusals`. None composes messages
into a shared site, so no seam fits beyond the sites named. Where the record and source disagree: the
report's corrected fix spells `fail 49 "$_msg"`, and source refuses that shape
(`tools/memory-tree/check-arms.py#branches`).

Recall terms used: `python tools/memory-recall/query.py "how is a fail site census kept under REFUSAL_CEILINGS" --terms "REFUSAL_CEILINGS check-arms emit-floors census fail site unattended.sh composed message armed signature"`
