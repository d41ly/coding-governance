# KICK-dReboundCard-5 red-fix 3 — shell hygiene (a fork spent on builtin work) fixed in f8f04f44

**Serves:** red-fix KICK-dReboundCard-5

- **Leg:** shell hygiene (a fork spent on builtin work)
- **Red line:** skills/session-kickoff/manifest-check.sh: 1 `cat-file` site(s) and no registry row declares them
- **Files:** skills/session-kickoff/manifest-check.sh, skills/session-kickoff/manifest-check.test.sh
- **Commit:** f8f04f44ca54cd0122f5e1f5d6344e415f05fbd1
- **Rerun:** python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ':!*.test.sh' ':!memory/' read OK, 2419 registered site(s) in 310 row(s)
- **Caused-by:** KICK-dReboundCard-5
