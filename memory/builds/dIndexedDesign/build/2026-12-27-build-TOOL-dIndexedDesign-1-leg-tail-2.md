# TOOL-dIndexedDesign-1 leg-tail 2 — memory hygiene failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** memory hygiene
- **Hash:** 34d33b5c0b4a9e51dbe34e9362691261d5441916
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
· unpinned 4 · cache hits 4
memory-hygiene: check 29: coverage — check 29 graded 0 INPROGRESS chain spec(s) in 0 of 22 chain build(s) at or after SPEC_CARRIES_CUTOFF 2026-10-21 — nothing graded: no chain spec is INPROGRESS; a spec reads INPROGRESS only from the records commit that dispatches its unit to the records commit after its pass
memory-hygiene: check 30: as-built clean · 3877 deviation records
memory-hygiene: check 31: red-fix join · path-less · 501228a0 · memory hygiene · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · ad02f1a6 · shell hygiene (a location probe asked from a moved directory) · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · ad02f1a6 · shell hygiene (a fork spent on builtin work) · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · ad02f1a6 · shell hygiene (a stage committed with no staged-diff test) · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · ad02f1a6 · python reads (a name never bound, an import outside its guard) · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · ad02f1a6 · step-rows-frozen · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · path-less · 087e6336 · push-main self-test · touches no path, so it owes no record
memory-hygiene: check 31: red-fix join · 618 fix commit(s) · 870 record(s) · 0 owed · 3 path-less
memory-hygiene: check 32: reuse scouts — 0 seams record(s) graded, 0 finding(s), 73 research record(s) passed over, 0 not graded
memory-hygiene: check 25 did not grade `tools/hooks/agent-cap.js` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-11.md S4
memory-hygiene: check 25 did not grade `tools/hooks/agent-cap.js` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-11.md S4
memory-hygiene: check 25 did not grade `tools/govkit/settings_census.py` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-21.md S4
memory-hygiene: check 25 did not grade `.governance/instructions.toml#repo.rule-05-the-memory-tree-is-flat-a-spec-review-or` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `#repo.rule-08-read-memory-guides-merge-bar-md-before-r` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `tools/hooks/agent-cap.js` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `tools/kickoff-manifest/manifest-check.sh` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `tools/kickoff-manifest/manifest-check.test.sh` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `memory/project/fork-ceilings.txt#manifest-check` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `memory/project/SESSION-KICKOFF.md` — READER NOT IN TREE covers it, on memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-7.md S8
memory-hygiene: check 25 did not grade `history boundary` — READER NOT IN TREE covers it, on memory/builds/dMindYourWords/spec/2026-10-29-spec-TOOL-dMindYourWords-30.md S2
memory-hygiene: check 25 did not grade `check_shallow_history` — READER NOT IN TREE covers it, on memory/builds/dMindYourWords/spec/2026-10-29-spec-TOOL-dMindYourWords-52.md S17
memory-hygiene: check 25 did not grade `read_subject_kind` — READER NOT IN TREE covers it, on memory/builds/dRankedPlan/spec/2026-10-26-spec-TOOL-dRankedPlan-29.md S18
memory-hygiene: check 25 did not grade `read_shell_callers` — READER NOT IN TREE covers it, on memory/builds/dRankedPlan/spec/2026-10-27-spec-TOOL-dRankedPlan-51.md S2
memory-hygiene: check 25 did not grade `tools/loop/ratify.py` — READER NOT IN TREE covers it, on memory/builds/dRankedPlan/spec/2026-10-27-spec-TOOL-dRankedPlan-51.md S2
memory-hygiene: check 25 did not grade `TOOL-dRankedPlan-39` — READER NOT IN TREE covers it, on memory/builds/dRankedPlan/spec/2026-10-27-spec-TOOL-dRankedPlan-51.md S2
memory-hygiene: check 25 did not grade `--lease epoch` — READER NOT IN TREE covers it, on memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md S48
memory-hygiene: check 25 did not grade `resolve_reading_tree` — READER NOT IN TREE covers it, on memory/builds/dTendedCadence/spec/2026-11-01-spec-TOOL-dTendedCadence-59.md S14
memory-hygiene: check 25 did not grade `maintain.py` — READER NOT IN TREE covers it, on memory/builds/dTendedCadence/spec/2026-11-01-spec-TOOL-dTendedCadence-74.md S15
memory-hygiene: check 25 did not grade `read_maintain_items` — READER NOT IN TREE covers it, on memory/builds/dTendedCadence/spec/2026-11-01-spec-TOOL-dTendedCadence-74.md S15
HYGIENE advisory check 15: 7 dead repo-path citation(s) in 7 of 34 live build README(s) — corpus_ids.py --report lists them
HYGIENE advisory leg rows: id-harvest 23494 from the index, 0 parsed
HYGIENE [check 14]: id TOOL-dFix-2 is cited but never defined, and is not in memory/project/id-orphan-waiver.txt
gotchas: platform values unchecked — policy.py get --allowed is not built
gotchas: 53 class(es) partly-gated — gotchas.py --report lists them
BUDGET WARN — universal-gotchas · memory/gotchas · 7 count over 6 · budgets.enforce is warn
gate-warn	size	memory/gotchas	universal-gotchas · 7 count over 6
HYGIENE advisory check 19: 65 of 922 anchor(s) in 39 class record(s) select no tracked path — gotchas.py --report lists them
row-grammar: clean (348 row(s) across the row documents, 3 keyed duplicate(s), 0 live backlog row(s) across 4 shard(s))
row-grammar: NOT MEASURED — memory/backlog/DEPL.md: 0 live row(s), 0 of them unranked, counted and NOT gated; live-rows and severity-unlabelled are registered unseeded
row-grammar: NOT MEASURED — memory/backlog/KICK.md: 0 live row(s), 0 of them unranked, counted and NOT gated; live-rows and severity-unlabelled are registered unseeded
row-grammar: NOT MEASURED — memory/backlog/PLAY.md: 0 live row(s), 0 of them unranked, counted and NOT gated; live-rows and severity-unlabelled are registered unseeded
row-grammar: NOT MEASURED — memory/backlog/TOOL.md: 0 live row(s), 0 of them unranked, counted and NOT gated; live-rows and severity-unlabelled are registered unseeded
check 27: counts-compared-across-two-units (memory/gotchas/counts-compared-across-two-units.md) near-matches a-combined-diff-read-as-what-a-merge-changed at 0.125, shared `merge`, `reads`, `whole` — name it, or carry supersedes <id>, coexists-with or disputes
row-grammar: check 27 graded 1 added record(s) in a030d58b..HEAD against 577 at base — 1 near match(es), 0 satisfied, 0 own-session, mode red floor 0.125
row-grammar: check 28 graded 578 record(s) in a030d58b..HEAD — 348 row(s), 230 gotcha(s), 0 with an empty key, 0 key(s) held twice, 0 landed key(s) held twice and not reported
memory-hygiene: curation-debt.txt — memory/builds/aBoundedVerdict/README.md earns check(s) 6 7 of the 6 7 it is waived from
memory-hygiene: curation-debt.txt — memory/builds/aUnmannedHelm/README.md earns check(s) 7 of the 6 7 it is waived from
memory-hygiene: check 21: the audit-pin arm graded 163 spec-audit record(s) from SPEC_AUDIT_PIN_CUTOFF=2026-10-22, 0 written by a harness before renderAuditBinding
memory-hygiene: check 21: the unbound population grades 49 of N 49 unbound record(s), 0 exempt by RECORD_SERVES_CUTOFF or legacy-files.txt, against memory/project/unbound-records.txt
```
