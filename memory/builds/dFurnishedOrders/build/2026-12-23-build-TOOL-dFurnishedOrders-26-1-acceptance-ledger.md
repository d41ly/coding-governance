# TOOL-dFurnishedOrders-26 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-26
**Caused-by:** TOOL-dFurnishedOrders-26

No merge bar, no self-test suite and no gate leg but the naming lexicon was run by this pass, and `check_roles.py` was not run, which the scratch-guard hook refuses to a role agent. The observations are one probe over a scratch repository under `%TEMP%` holding copies of the kits, its transcripts root and session id redirected so no live session was read, and `grep`, on node d, 2026-12-23, from base `846d94a568`. OWED at the close: the gates of the spec's section 7, `check_roles.py`, and the RED-first observation of the `window` case of arm 41 inside its suite.

**Evidences:** TOOL-dFurnishedOrders-26
- AC1 — `roles_lib.derive_attended` — over a transcript whose one owner event is a `typed` turn before T1, `since=T1` returned `False` with `no owner turn since` T1, and with no `since` it returned `True` with `owner-turn typed`.
- AC2 — `roles_lib.derive_attended` — a `typed` turn after T1, with a keepalive fire after it, returned `True` with `owner-turn typed at` that turn's time.
- AC3 — `roles_lib.derive_attended` — keepalive fires after T1 with `since` spelled `.000Z` returned `False`, and so did an owner turn half a second after it; a stub `runlog.py` printing `not-a-time owner typed` before a keepalive line gave a source ending `(1 unparsed)`.
- AC4 — `handoff.py owner-question` — `--kind fork --since` T1 printed `resolve ·` and the AC1 away source; `--since yesterday` exited 2 naming the flag and the value, as did an empty value, an unpadded one, a month out of range and one with milliseconds.
- AC5 — `grep -n "after the run started"` — printed a line of `help/roles.md` and one of `tools/roles/README.md`.
