# TOOL-dIndexedDesign-38 widen 42 — fork-ceilings widened

**Serves:** widen TOOL-dIndexedDesign-38

- **Population:** fork-ceilings
- **Keys:** `check-unattended	5.3	709	git init -q . && git config user.email t@t.test && git config user.name t && git config core.autocrlf false && cp "$ROOT/.unattended.conf" "$ROOT/.memory-tree.conf" . && mkdir -p memory/builds && git add -A && git commit -q -m seed	bash "$ROOT/tools/unattended/check-unattended.sh"`
- **Reason:** two new git calls the check grades, one in check-playbook.sh and one in lib-unattended.sh, cost three forks each: one resolves the revision a playbook is read at, the other the repository root a policy path is read from. Each read is needed once, so the row takes its honest count
- **Caused-by:** TOOL-dIndexedDesign-38
