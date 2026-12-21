# TOOL-dEarlyVerdict-10 red-fix 3 — routed-commits selftest fixed in 77fa4524

**Serves:** red-fix TOOL-dEarlyVerdict-10

- **Leg:** routed-commits selftest
- **Red line:** check_staged_arms: 14 arms, 12 failed, each reading '0 spec(s)', its commits made on the fixture's base branch; observed by running the arm directly
- **Files:** tools/memory-tree/deviation_join.py
- **Commit:** 77fa4524bda9f90147e4dd9e302155fbbbb56faf
- **Rerun:** check_staged_arms and check_cited_pairs run directly — 40 arms, 0 failed
- **Caused-by:** TOOL-dEarlyVerdict-10
