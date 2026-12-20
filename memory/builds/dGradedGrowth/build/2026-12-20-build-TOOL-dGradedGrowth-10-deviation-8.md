# TOOL-dGradedGrowth-10 deviation 8 — the keyword `case` is recognised by a stricter test than the one for `trap`

**Serves:** deviation TOOL-dGradedGrowth-10

- **Departs from:** `TOOL-dGradedGrowth-10@rev-1` [§4 What it refuses]
- **Hand-off:** spec-to-code
- **Before:** the bare word `case` or `esac` is refused where no command can start, and COMMAND_LEAD, which admits `in`, a `)` and any argument that spells a keyword, says where one can
- **After:** CASE_LEAD admits the line start, an operator that no escape or redirection holds, and a run of keywords behind one; a `case` with no blank after it and an `esac` with no open `case` are refused too; COMMAND_LEAD stays the looser test for `trap` alone, where a doubt counts a site
- **Cause:** builder discovery
- **Reason:** Bash ran a call the specified test hid with the source read as closed, behind `for i in case b`, `echo then case b`, `echo $(true) case b`, `echo \; case b` and `a=(case b)`, and after `case` as a pattern. The goal asks that such a source count whole. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#CASE_LEAD`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-10
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
