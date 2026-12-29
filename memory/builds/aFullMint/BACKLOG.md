# aFullMint — asks

## Asks
- KICK-aFullMint-3 · filed 2026-12-29 · check 12 of the kickoff manifest check misses a CRLF line ending. On node a GNU awk 5.4.1 drops the CR before a newline unless `BINMODE` is set, so the check sees a CR in the middle of a line and none at its end, though its comment says it catches both · seen `skills/session-kickoff/manifest-check.sh` matching `sprintf("%c", 13)` run `printf 'a\r\n' | LC_ALL=C awk 'index($0, sprintf("%c", 13)) { hit = 1 } END { exit !hit }'` · accept a manifest with CRLF line endings fails check 12 on node a, seen red on the check before the fix
- KICK-aFullMint-4 · filed 2026-12-29 · check 5 of the kickoff manifest check passes a merge that keeps a stale side's watched files whole and drops an audited change, where no version marker moved. Git leaves such a merge out of its path walk, so the check finds no watched commit to grade, or one the stamp covers. It was so before this build. Since KICK-aFullMint-2 the check can compare the stamp commit's tree with HEAD, and it asks that only for a watched commit the stamp does not cover · seen `skills/session-kickoff/manifest-check.sh` matching `with no W, or a W that S covers` · accept a merge that drops an audited watched change fails check 5 with no marker moved, seen red on the check before the fix, and no landing of the last month turns red by it
- KICK-aFullMint-5 · filed 2026-12-29 · no arm of the kickoff manifest check's suite goes red if `--topo-order` is taken out of check 5's search for the commit that made the stamp. The flag matters where a commit carries an older date than its parent, and no fixture sets such a date · seen `skills/session-kickoff/manifest-check.sh` matching `--topo-order` · accept an arm whose stamp commit has a later date than a commit above it, red without the flag and green with it

## Dispositions
- SEV · KICK-aFullMint-3 · LOW · a manifest rewritten with CRLF endings passes the check written to refuse it
- KEEP · KICK-aFullMint-3 · found while specifying KICK-aFullMint-2; outside this build's goal
- SEV · KICK-aFullMint-4 · MED · an audited change can be lost in a merge with the manifest check green
- SEV · KICK-aFullMint-5 · LOW · one flag of the search is held by no arm; the code is right by reading
- KEEP · KICK-aFullMint-5 · found while folding the third fix pass, after the review loop had ended
