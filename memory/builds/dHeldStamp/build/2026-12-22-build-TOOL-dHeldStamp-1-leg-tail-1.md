# TOOL-dHeldStamp-1 leg-tail 1 — product-test contract (tests.product) failed in run unattended-179790140375529413199-361982

**Serves:** leg-tail TOOL-dHeldStamp-1

- **Leg:** product-test contract (tests.product)
- **Hash:** 21e4f6c7748865ec8303a8e7202d850782ca4660
- **Run:** unattended-179790140375529413199-361982
- **Sha:** e035f1cbd32e11472b6b32d2e04a993042280690
- **Cause:** run:dHeldStamp

```
# run-gates | leg product-test contract (tests.product) | exit 1
case none-with-level: green
  FAIL case none-with-level: wanted red, read green
case none-with-level, level removed: green
case declared: green
  FAIL case declared: wanted red, read green; the render holds adapter row(s) pytest unit tests
case declared, level unit declared: green
  FAIL case declared, level unit declared: the render holds adapter row(s) pytest unit tests
case declared, level smoke declared: red
    row 'alpha check' carries level 'smoke', outside unit, integration, e2e, performance
  FAIL case declared, level smoke declared: the render holds adapter row(s) pytest unit tests
case declared-with-runners: green
case declared-with-runners, pytest table removed: green
case wrapped manifest: 1 row(s)
case inline defaults: green
case no policy kit: green
case policy kit catalogue does not read: green
case policy kit catalogue lacks a row: green
product tests: fixture · 8 of 12 cases read as planted
```
