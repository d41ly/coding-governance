# DEPL-dShippedRelease-12 deviation 826 — a build passed over for its own lease is admitted where nobody is ahead

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** A build is admitted where its entry is the head, and an entry whose build lease reads neither `live` nor `held` is passed over.
- **After:** The head rule holds, and where there is no head a build passed over for its lease or its end is admitted too; one whose parent has not landed is not.
- **Cause:** builder discovery
- **Reason:** The skip exists so an idle build holds up nobody. Read as a refusal it would hold a build with no lease back for ever with no build ahead of it, a landing which goes through today.
- **Evidence:** `tools/loop/deploy_items.py#check_landing_admitted`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
