# TOOL-dBoundRoles-5 red-fix 59 — lexicon naming predicates fixed in 877055df

**Serves:** red-fix TOOL-dBoundRoles-5

- **Leg:** lexicon naming predicates
- **Red line:** verb offenders 1445 over pin 1443 after 68902cb18: wrong_shell_at and refuse_wrong_shell in tools/roles/return-check.sh, an inline copy of the refuse_wrong_shell block
- **Files:** .lexicon.conf
- **Commit:** 877055dfc1a42f4b6e98532bdb9a9aea49786612
- **Rerun:** python tools/lexicon/lexicon.py · exit 0, verb offenders 1445 at pin 1445
- **Caused-by:** TOOL-dBoundRoles-5
