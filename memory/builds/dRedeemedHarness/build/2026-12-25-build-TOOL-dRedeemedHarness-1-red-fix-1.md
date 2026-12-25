# TOOL-dRedeemedHarness-1 red-fix 1 — shell hygiene (a location probe asked from a moved directory) fixed in c7ea5382

**Serves:** red-fix TOOL-dRedeemedHarness-1

- **Leg:** shell hygiene (a location probe asked from a moved directory)
- **Red line:** tools/unattended/fixture-kits.sh: the location probe `-C "$1" --show-toplevel` is asked bare and no registry row declares it
- **Files:** tools/unattended/fixture-kits.sh
- **Commit:** c7ea5382291606ebad123521dbcd942d78d19861
- **Rerun:** green · run 20261225T061728Z-1250283 · head c7ea5382291606ebad123521dbcd942d78d19861
- **Caused-by:** TOOL-dRedeemedHarness-1
