# TOOL-dSummedRow-1 leg-tail 2 — product-test contract (tests.product) failed in run unattended-17979038606208898414-436328

**Serves:** leg-tail TOOL-dSummedRow-1

- **Leg:** product-test contract (tests.product)
- **Hash:** 21e4f6c7748865ec8303a8e7202d850782ca4660
- **Run:** unattended-17979038606208898414-436328
- **Sha:** 8fa232f134b6cc0ccd5535e1bde66e7babe8ca4d
- **Cause:** run:dSummedRow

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
