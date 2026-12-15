# TOOL-dLinkedLibrary-1 widen 40 — shell-role widened

**Serves:** widen TOOL-dLinkedLibrary-1

- **Population:** shell-role
- **Keys:** `tools/memory-tree/check-memory-hygiene.sh`, `tools/unattended/check-unattended.sh`, `tools/unattended/unattended.sh`
- **Reason:** the merge of origin/main at cbfe5ed8: each file grew on both sides, main's rows admit main's lines and the branch's admit the branch's, so the merged file runs past either row. check-memory-hygiene.sh 2286 (the branch's 2280 plus the merge's check 12 ancestry exemption), check-unattended.sh 3767 and unattended.sh 12428 are the merged files' measured code lines
- **Caused-by:** TOOL-dLinkedLibrary-1
