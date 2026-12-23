# TOOL-aSharpLatch-1 deviation 4 — the shipped assignment pattern reads more left sides and spares more expression openers

**Serves:** deviation TOOL-aSharpLatch-1

- **Departs from:** `TOOL-aSharpLatch-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** section 4 prints one pattern whose casts hold no comma, whose index ends at the first bracket and whose property is a bare word, with the lookahead inside the repeated group; S2 spares a value that opens with a quote
- **After:** the lookahead stands after the whole chain and spares a value that opens, past any casts, with a quote, a dollar sign, a comma, an exclamation mark, a plus, a minus, a hashtable or a number and a comma; a cast also holds a comma, a plus and a backtick, an index nests three brackets deep, and a property may be quoted or a variable
- **Cause:** review finding
- **Reason:** M1 and M2 of the closing review, round 1: the printed pattern let the bar through seven left sides and refused plain values such as a list or a hashtable holding a gate path; the lookahead had already moved in 7be5ab922e with no record
- **Evidence:** tools/hooks/scratch-guard.js#ASSIGN_LEAD
- **Risk:** additive
- **Approver:** author, the driver's rulings on M1 and M2 in the work order 2026-12-23-prompt-TOOL-aSharpLatch-1-6-builder.md
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharpLatch-1
- **Made-by:** owner
- **Origin:** written
