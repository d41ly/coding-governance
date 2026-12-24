# TOOL-dMendedShelf-1 deviation 24 — the walk reads a Bash substitution inside a double-quoted run to its own closer

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-3` [4. Design, The walk]
- **Hand-off:** spec-to-code
- **Before:** the walk's table reads every Bash " run to the next " no backslash escapes, and names no rule for a $( ) or backtick pair inside it
- **After:** a Bash $( ) or backtick pair inside a " run is read by the same walk to its own closer, so a heredoc, a comment, a here-string and an escape inside it are read as bash reads them; the whole run is still blanked and a heredoc opened there is no entry of bodies; eight SW94 scan rows and one body row hold the family, the heredoc, comment and here-string rows red at 6a242d2483
- **Cause:** builder discovery
- **Reason:** the closing diff review's B1 found that x="$(cat <<EOF, a body holding a quote, EOF)" then a redirect hid the redirect from the shell-write arm at the pass commit 6a242d2483, where the BASE reader had blanked heredoc bodies first; bash reads the substitution as a full command, so the goal's one reading in the shell's own order needs the nested reading
- **Evidence:** `tools/hooks/scratch-guard.js#readCommandWalk`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
