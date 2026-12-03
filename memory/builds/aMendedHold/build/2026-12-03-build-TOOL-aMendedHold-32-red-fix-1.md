# TOOL-aMendedHold-32 red-fix 1 — install-prefix (shipped surface) fixed in 5f6c30fc

**Serves:** red-fix TOOL-aMendedHold-32

- **Leg:** install-prefix (shipped surface)
- **Red line:** GATE FAIL install-prefix (shipped surface): tools/run-gates/product_tests.py@9629401e9:490 kit = top / "tools" / "run-gates", :494 the loose manifest path, :497 policy = top / "tools" / "policy"
- **Files:** tools/run-gates/product_tests.py
- **Commit:** 5f6c30fcb7c0485629d621c4e169c585000425e7
- **Rerun:** bash tools/check-install-prefix.sh exit 0 at 5f6c30fcb; python tools/run-gates/product_tests.py check --fixture: 12 of 12 cases read as planted
- **Caused-by:** TOOL-aMendedHold-32
