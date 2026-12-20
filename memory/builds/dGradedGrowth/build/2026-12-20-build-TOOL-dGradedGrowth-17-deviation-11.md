# TOOL-dGradedGrowth-17 deviation 11 — a `case` in the command of a `trap` is read at the top level too

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** in the top-level frame `case` and `esac` are not read at all
- **After:** a `case` or an `esac` between a bare word `trap` and the end of its command refuses the source in the top-level frame as well, and a second `trap` inside that command leaves the first one in force
- **Cause:** builder discovery
- **Reason:** Bash ran the handler of `trap 2> >(case a in a) echo;; esac) HANDLER EXIT` and of `trap 2> >(trap a; cat) HANDLER EXIT`, and the walk as specified hid both: the `)` of the pattern, or the inner `trap`, let a `;` inside the parentheses end the outer command. AC5 asks for no such source. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
