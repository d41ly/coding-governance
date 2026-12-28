# aFullMint — asks

## Asks
- KICK-aFullMint-3 · filed 2026-12-29 · check 12 of the kickoff manifest check misses a CRLF line ending. On node a GNU awk 5.4.1 drops the CR before a newline unless `BINMODE` is set, so the check sees a CR in the middle of a line and none at its end, though its comment says it catches both · seen `skills/session-kickoff/manifest-check.sh` matching `sprintf("%c", 13)` run `printf 'a\r\n' | LC_ALL=C awk 'index($0, sprintf("%c", 13)) { hit = 1 } END { exit !hit }'` · accept a manifest with CRLF line endings fails check 12 on node a, seen red on the check before the fix

## Dispositions
- SEV · KICK-aFullMint-3 · LOW · a manifest rewritten with CRLF endings passes the check written to refuse it
- KEEP · KICK-aFullMint-3 · found while specifying KICK-aFullMint-2; outside this build's goal
