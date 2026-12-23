# aScopedCheck — asks

## Asks
- TOOL-aScopedCheck-4 · filed 2026-12-23 · THE docs LEG READS A COMMAND THAT WRAPS OVER TWO LINES. read_page_commands of tools/govkit/docs_leg.py matches an inline code span inside one line, so a wrapped command is never graded. The closing review of this build found it, and other help pages hold such spans today · accept a fixture page whose unrowed command wraps inside one paragraph prints UNROWED at the span's first line, and each wrapped command under help/ has its usage row or its list row
- TOOL-aScopedCheck-5 · filed 2026-12-23 · A KILLED STAMP OF THE LAST FETCH REDS record-kinds IN EVERY WORKTREE. tools/unattended/unattended.sh writes gov-last-fetch through a temp name beside it in the common git dir, and a call that ends before its rename leaves that temp file, which the gov-feed row of tools/memory-tree/record-kinds.toml does not match. The full bar of this build met one such leftover · accept with a leftover temp file of that name in the common dir, record-kinds stays green, and a later stamp removes a leftover past its bound

## Dispositions
- SEV · TOOL-aScopedCheck-4 · LOW · a documented command can go stale unseen, and none is wrong today
- KEEP · TOOL-aScopedCheck-4 · carried open past this build's close: the reader is the govkit kit's, and the commands it would surface stand on help pages of other builds
- SEV · TOOL-aScopedCheck-5 · MED · one killed driver call reds record-kinds in every worktree of the clone until a person removes the file
- KEEP · TOOL-aScopedCheck-5 · carried open past this build's close: the writer is the unattended kit's and the row the memory-tree kit's, both outside this build's files
