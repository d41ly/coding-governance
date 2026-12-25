# TOOL-dMendedShelf-1 deviation 27 — the closing fix's replay admits one command BASE refused on a target inside a quoted python string

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-3` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** the replay prints 0 commands refused at BASE and admitted by the edit, and red when the edit admits a command BASE refuses
- **After:** the closing fix's replay of 2026-12-23 moves one command from refused to admitted: echo "AC7 grep count: $(grep -c "in that run's record dir" help/measure-legs.md)" && python -c "...'recovered/<scratch name>/', 'left in place'...", refused at BASE and at 6a242d2483 on the redirect target '/, left', which the misread close of the outer run read out of the python string; the tip reads that text as quoted and admits it
- **Cause:** builder discovery
- **Reason:** no shell writes '/, left': the > is inside a single-quoted python literal inside the double-quoted -c body, and BASE's finding came from the inner quote of the grep substitution closing the outer echo run; keeping the refusal would mean keeping the misreading B1 removes
- **Evidence:** `tools/hooks/scratch-guard.js#readCommandWalk`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
