# DEPL-dShippedRelease-142 deviation 1078 — the kit's README, the help page and the verbs guide state the binding

**Serves:** deviation DEPL-dShippedRelease-142

- **Departs from:** `DEPL-dShippedRelease-142@rev-3` [4 Files touched, 5 user docs]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the program and its fixture, and section 5 leaves the line of the help page to DEPL-dShippedRelease-113.
- **After:** The README, the help page and both copies of the verbs guide say what the new refusals mean, and the generated symbol list is re-rendered.
- **Cause:** builder discovery
- **Reason:** Each of the three texts said that the clean return of an earlier landing passes, or that the verb does not check it, which is false now.
- **Evidence:** `help/deploy.md#Review a landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-142
- **Made-by:** lease-dShippedRelease
- **Origin:** written
