# PLAY-aStandingOrder-1 leg-tail 1 — drift-audit records failed in run unattended-179826001400894911398-540920

**Serves:** leg-tail PLAY-aStandingOrder-1

- **Leg:** drift-audit records
- **Hash:** 2aab4d22f16b9c0f8b5b789fff7df4b24610b61d
- **Run:** unattended-179826001400894911398-540920
- **Sha:** 76b33d5c0cb3891e2414effac4ada79d09c0dd7c
- **Cause:** run:aStandingOrder

```
# run-gates | leg drift-audit records | exit 1
lexicon: 10 file(s) not graded here — kit files .governance/install.json installed at gov's own bytes, which gov grades, and .governance/, the deployer's state

drift-report: closed_specs_with_no_product_commit = 3 against drift-baselines (1 listed) — this set is shrink-only
  new   PLAY-aStandingOrder-1 — an offender the set does not list: remove its cause, never list it
  new   PLAY-aStandingOrder-5 — an offender the set does not list: remove its cause, never list it
# drift-report at 76b33d5c (base refs/remotes/origin/main @ ccbb7bf1) · kit 1.44
# dead-for-N: 400 readings recorded at C:\projects\coding-governance\.git\drift-history.tsv · limit 10
# signal                                             value     of  status
  lexicon_marginal_offense_rate                       1071  16855  report only, no pin
  ledger_rows_contradicting_git                          0      0  empty by declaration — nothing to measure here yet
  non_terminal_specs_cited_by_product_source             1     17  ok (baseline 1)
  shrink_only_lists_not_shrinking                       26     45  over pin 0 (report only)
  handkept_inventories_disagreeing_with_source           0     27  ok (pin 0)
  dangling_pointers_in_own_ledger                        0      1  report only, no pin
  closed_specs_with_no_product_commit                    3   2951  OVER BASELINE — gateable
  lexicon_verbs_declared_but_unused                      0     23  ok (pin 0)
  lexicon_ratified_older_than_language_surface           0      1  ok (pin 0)
  live_backlog_rows_per_shard                         1035    202  report only, no pin
  asks_disposed_overrides                                0    137  ok
  readme_mechanism_drift                                 6     33  over pin 4 (report only)
  backlog_asks_contested                                 0   1672  ok
  backlog_evidence_sha                                   0     88  ok
  backlog_asks_unlabelled                              428   1035  ok (pin 447, drain it)
  open_asks_cited_by_product_source                     62   1035  report only, no pin
  cutoff_keys_armed                                     42     42  ok (pin 42, drain it)
  backlog_stragglers                                     0     62  ok
  run_records_nonterminal_but_merged                    13    160  over pin 2 (report only)
  aborted_work_landed                                    0     13  ok
  discarded_work_landed                                  0      1  ok
  legs_retried_after_timeout                           107    123  over pin 0 (report only)
  fleet_over_budget                                      0      0  DEAD PROBE for 91 readings — take it out of SIGNALS, or file an ask and declare it in DEAD_FILED
  remote_ci_red_streak                                   0      0  not asked — skipped under --check and --offenders: the merge bar's leg makes no network call for a value it does not grade
  dossiers_older_than_their_paths                       32     35  over pin 26 (report only)
  live_builds_without_activity                          28     35  report only, no pin
  gate_health                                           -1    134  n/a

# detail: rerun with --json
drift-report: 27 history rows appended to C:\projects\coding-governance\.git\drift-history.tsv
```
