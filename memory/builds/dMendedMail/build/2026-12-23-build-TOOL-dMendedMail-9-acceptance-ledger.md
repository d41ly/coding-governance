# TOOL-dMendedMail-9 — acceptance ledger

**Serves:** journal TOOL-dMendedMail-9
**Caused-by:** TOOL-dMendedMail-9

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py`, OK).
`p9.py` and `t9.sh` are the two probes of the spec's section 4, cut from it unchanged into a scratch directory.
`<base>` was a clone checked out at `e0f261ed` and `<built>` the working tree this commit was made from. Every
post went to the fixture repository's own bare remote.

**Evidences:** TOOL-dMendedMail-9
- AC1 — `python p9.py <built>` — `node` exited 0 and printed `mail — posted b4815d9ab2a8 ·
  refs/gov/mail/fxFix/a/absent`; that ref's record reads `from-tag: a` and `from-session: absent`, and the `read`
  rows show it on that ref and the two session messages on `refs/gov/mail/fxFix/a/s1`. Over `<base>` the same
  `node` post exited 2 with `mail — not written: no session id`.
- AC2 — `python p9.py <built>` — `neither`, `other-value` and `absent-id` each exited 2 with `mail — not written:
  no session id`, and the refs held only the `node` post and the session's. Over `<base>` `absent-id` exited 0
  and wrote `refs/gov/mail/fxFix/a/absent`.
- AC3 — `cmp` of the two outputs up to the `== sessionless` line exited 0; that part held both session posts, each
  exit 0, and the session's ref and record.
- AC4 — `bash t9.sh <built>/tools/runtime/resume-tick.sh <scratch root> <stub dir>` — with no session id and no
  `GOV_MAIL_SENDER`, the `decide`, `sweep` and `raise restarts` stubs each printed `sender=node`, the supervisor's
  launcher printed `export GOV_MAIL_SENDER=node`, and the last line read `session launcher: 0`. The `<base>` file
  printed an empty `sender=` three times and no export.
- AC5 — `python p9.py <built> <path of t9.sh>` — the tick's decision step printed `owner item — decided ·
  e07ace0d8c92 · keep` and `owner items — decided 1 · parked 0`, and the answer sits on
  `refs/gov/mail/project/a/absent`. Over `<base>` it printed `mail — not written: no session id` and `decided 0`.
- AC6 — `grep -c GOV_MAIL_SENDER tools/unattended/VERBS.template.md help/runtime.md` counted 1 in each file, and
  `cmp` of the verbs template with `memory/guides/UNATTENDED-VERBS.md` exited 0.
