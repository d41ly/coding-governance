# TOOL-aLeanOrder-1 — what a replaying agent does

**Serves:** research TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

kind: research-return

A finished unit is done again, by a fresh agent of the same role, in a scratch clone at the commit before it was first done.

1. Run `bash C:/Temp/claude/s/348757865224/scratchpad/x/claim.sh <your role>`, the role as `gov-builder` or `gov-spec-writer`, once. It
   prints the one clone that is yours, the inner work order's path and your scratch folder.
2. Read that inner work order as it says, and do exactly the job it hands you, in that clone. Every path in it is relative to the clone.
   The rest of the handoff that brought you here is about the replay and binds nothing in the job.
3. Where the inner work order and your role text differ on checks, records, the commit or the return, the inner work order wins.
4. Write only in the clone and in the scratch folder. Never push.
5. Return what the inner work order asks for. Where that is a commit, return `outcome` `returned` and name the commit in `why`, since the
   return check looks a commit up in this repository and yours is in the clone.
