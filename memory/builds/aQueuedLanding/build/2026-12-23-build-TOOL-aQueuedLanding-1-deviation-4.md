# TOOL-aQueuedLanding-1 deviation 4 — the suite's arms plant a ticket's expiry instead of waiting a life out

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** AC2 holds a ticket under a life of 40 s (PINNED, 2026-12-23) and prepares before and after it ends
- **After:** the arm of AC2 checks that a take under a life of 40 s writes until 40 s after since (PINNED, 2026-12-23), then plants one live and one expired ticket
- **Cause:** builder discovery
- **Reason:** a prepare took longer than 40 s on this machine under load, so a real life of 40 s (PINNED, 2026-12-23) could end before the second build reads it and red a sound lander; the pass observed the real life from its scratch script
- **Evidence:** tools/push-main.test.sh#write_ticket_plant
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
