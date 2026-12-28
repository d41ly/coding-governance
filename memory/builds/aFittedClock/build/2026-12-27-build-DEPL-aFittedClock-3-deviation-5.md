# DEPL-aFittedClock-3 deviation 5 — a first apply refuses over a .gitattributes the operator left uncommitted

**Serves:** deviation DEPL-aFittedClock-3

- **Departs from:** DEPL-aFittedClock-3@rev-3 [§2 S3]
- **Hand-off:** spec-to-code
- **Before:** apply's own writes are its staged list plus .gitattributes, so no state of that file refuses. §5 accepts this for a first apply over a file the operator had edited.
- **After:** apply's own writes are its staged list alone. Before the first write, .gitattributes leaves the first answer, and joins it again where the receipt claims no row of that path and git status, asked with --untracked-files=all, prints anything for it or fails. So a first apply refuses over an edited or an untracked .gitattributes and names it. Where a receipt claims the row, the precondition has already judged the operator's part, and a second uncommitted apply still passes.
- **Cause:** external
- **Reason:** the first apply exited 0 with the operator's uncommitted lines staged beside gov's block, and named nothing.
- **Evidence:** the two GA cases of check_renormalize_guard, called directly, fail over c5abc911c0 and pass over this change, and every other check of that function passes over both.
- **Risk:** stricter
- **Approver:** author, the gov-builder fix pass of DEPL-aFittedClock-3 under build.divergence proceed-recorded, building the brief 2026-12-27-prompt-DEPL-aFittedClock-3-fix-2
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-aFittedClock-3
- **Made-by:** owner
- **Origin:** written
