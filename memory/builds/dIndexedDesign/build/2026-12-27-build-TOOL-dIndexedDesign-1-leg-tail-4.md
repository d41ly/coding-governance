# TOOL-dIndexedDesign-1 leg-tail 4 — review-join ban (no ref-keyed join) failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** review-join ban (no ref-keyed join)
- **Hash:** a80b240e2762b4bde78b0c432880c69368da19e6
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg review-join ban (no ref-keyed join) | exit 1
review-join: FAILED — a harness drops dead agents with a falsy filter and never counts them,
review-join: so an all-dead wave returns the same '0 findings' as a genuinely clean run. Bind
review-join: the wave and take its arity BEFORE the filter — const dead = LENSES.length -
review-join: live.length — then let that count decide what the run is allowed to call itself.
review-join: SCOPE — this gate checks only that the count EXISTS and IS READ, per FILE rather
review-join: than per WAVE. It is a source scan: it CANNOT see whether the count guards the
review-join: clean note, nor that a SECOND wave is counted too.
    tools/workflows/experiment.js@a6c2c830:83: drops dead agents with a falsy filter and never counts them
    tools/workflows/experiment.template.js@9b938523:83: drops dead agents with a falsy filter and never counts them
```
