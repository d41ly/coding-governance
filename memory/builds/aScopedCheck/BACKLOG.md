# aScopedCheck — asks

## Asks
- TOOL-aScopedCheck-4 · filed 2026-12-23 · THE docs LEG READS A COMMAND THAT WRAPS OVER TWO LINES. read_page_commands of tools/govkit/docs_leg.py matches an inline code span inside one line, so a wrapped command is never graded. The closing review of this build found it, and other help pages hold such spans today · accept a fixture page whose unrowed command wraps inside one paragraph prints UNROWED at the span's first line, and each wrapped command under help/ has its usage row or its list row

## Dispositions
- SEV · TOOL-aScopedCheck-4 · LOW · a documented command can go stale unseen, and none is wrong today
- KEEP · TOOL-aScopedCheck-4 · carried open past this build's close: the reader is the govkit kit's, and the commands it would surface stand on help pages of other builds
