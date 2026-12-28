# DEPL-dShippedRelease-5 deviation 1067 — the wait on the owner's answer looks at the project's mail, since that is where an answer is posted

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 declares release-hold on the prefix refs/gov/mail/<build>/ and says that an owner's answer moves it.
- **After:** The wait is declared on refs/gov/mail/project/. An answer or a decision by silence is posted by --mail answer project, under the project's name, and moves no ref of the build.
- **Cause:** builder discovery
- **Reason:** On the build's own prefix no answer would wake the build, so a close-unreleased would be read at the wait's deadline alone. The wider prefix costs a wake that finds nothing new, which S5 allows.
- **Evidence:** `tools/unattended/unattended.sh#write_mail_answer`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
