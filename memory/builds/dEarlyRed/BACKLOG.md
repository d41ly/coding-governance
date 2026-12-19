# dEarlyRed — asks

## Asks
- TOOL-dEarlyRed-11 · filed 2026-12-14 · THE VERDICT STORES UNDER THE GIT COMMON DIR ARE OPEN TO AN AGENT WRITE. TOOL-dEarlyRed-9 binds each attribution cache entry to the run record that earned it, but `gate-cache/`, `gate-attr-cache/` and `gate-run/` under the git common dir are ordinary directories, so a session that forges an entry and a run record that agree still passes its own red as INHERITED, and a forged reuse-cache row skips a leg. `tools/hooks/scratch-guard.js` denies agent writes into `suite-grants/` and not into these three; it is a sibling session's file, so the fix is not this build's (the closing review's H2, finding 3) · seen `tools/hooks/scratch-guard.js` matching `suite-grants` · accept an agent's write-tool and shell writes into each of `gate-cache/`, `gate-attr-cache/` and `gate-run/` under the git common dir are denied as writes into `suite-grants/` are, each denial seen red first in the hook's suite

## Dispositions
- SEV · TOOL-dEarlyRed-11 · MED · a session can still forge a verdict the bar trusts, contained by the forgery needing three agreeing files in git's layout
- KEEP · TOOL-dEarlyRed-11 · filed by TOOL-dEarlyRed-9 as the class-level half of the closing review's H2; open for the session that owns tools/hooks/scratch-guard.js
- REOPEN · TOOL-dFreeFlow-20 · of TOOL-dEarlyRed-2 · the fix for arms 8 and 31 is built but the roles suite has not been seen passing; the owner ruled "Land with them owed", so the ask stays open until that run
