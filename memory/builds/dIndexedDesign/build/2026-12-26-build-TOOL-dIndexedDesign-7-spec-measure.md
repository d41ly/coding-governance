# The spec format, measured by section

**Serves:** research TOOL-dIndexedDesign-7
**Caused-by:** TOOL-dIndexedDesign-7

The output of `2026-12-26-build-TOOL-dIndexedDesign-7-spec-measure.py measure`, run by the unit's pass at its base,
`34079f0c861cf37df852ea149d2c32ade2b70ae1`. Every figure is derived there: the same command at that commit prints it
again, with the path of each unread record, which this page leaves out. The rules are the unit's spec, its section
[section.design]; the thresholds are its writer's own, the weakest tier of bound, printed beside the shares so a
reader can judge them again.

The reading below is a second one at that commit. It takes a commit with no `Pass:` trailer by the head of its subject
alone, `build(<slug>): <id> —`, the rule of TOOL-dIndexedDesign-38 S31; the first took any unit id in the subject. Fewer
units have a build commit under it, and no recommendation changed.

## What it says

- Scope, Acceptance criteria and Gates draw more findings and rework than their size, by the rule. The fields of this unit
  add no structure to any of the three, so each is an ask of the build. No section reads `trim`.
- Design, where two of the three fields sit, and Non-goals, where the third does, both read `keep`. The measurement does
  not argue for the fields: the owner's request does, and the trial decides.
- Most findings name several sections, and one counts under the first its address names. That favours Scope, whose number
  comes early. Counted under every section named, the readiness checklist alone would read `structure`.
- The trial reads `PENDING`, as the spec expected: no spec holds the fields before this unit lands.

## What it does not say

- A record with no appendix table is unread. Those are the older audits, so the findings are the later ones'.
- A revision after the first build commit is rework by its date alone. A fold of a late audit counts like a correction the
  code forced.
- A finding that names no section is mostly on a design record, which has sections of its own.

## The reading

```text
measured at 34079f0c861cf37df852ea149d2c32ade2b70ae1

- specs: 3561, 2999 Tier-2 and 557 Tier-1
- spec-audit records: 199 read, 247 unread
- unread by reason: no-appendix, 247

### M1 where findings land

| tag | findings | share f |
|---|---|---|
| section.goal | 87 | 0.015 |
| section.scope | 3452 | 0.582 |
| section.non-goals | 116 | 0.020 |
| section.design | 956 | 0.161 |
| section.readiness | 75 | 0.013 |
| section.acceptance | 1031 | 0.174 |
| section.gates | 143 | 0.024 |
| section.open-questions | 26 | 0.004 |
| section.revision-log | 2 | 0.000 |
| section.reuse-audit | 44 | 0.007 |

894 finding(s) name no section and are in no share; 3 read by the Tier-2 canon.
4283 finding(s) name more than one section and count under the first named.

### M2 where builders diverge

| tag | revisions | share v |
|---|---|---|
| section.goal | 35 | 0.027 |
| section.scope | 240 | 0.186 |
| section.non-goals | 127 | 0.099 |
| section.design | 320 | 0.249 |
| section.readiness | 90 | 0.070 |
| section.acceptance | 242 | 0.188 |
| section.gates | 147 | 0.114 |
| section.open-questions | 33 | 0.026 |
| section.revision-log | 7 | 0.005 |
| section.reuse-audit | 46 | 0.036 |

509 revision(s) after a first build commit; 0 untagged and in no share; one revision counts once under each tag it names.

### M3 rework after the spec

| what | count |
|---|---|
| CLOSED units | 2995 |
| with a build commit, measured | 2003 |
| measured units with a later revision | 395 |
| their share of the measured | 0.197 |
| their share of every CLOSED unit | 0.132 |
| set apart, no build commit names the unit | 992 |
| set apart, the spec file is younger than the build | 0 |
| WONTDO units | 72 |
| WONTDO units whose header names a successor | 45 |

### M4 cost

| tag | bytes | share b |
|---|---|---|
| section.goal | 2631275 | 0.036 |
| section.scope | 12001442 | 0.164 |
| section.non-goals | 5292883 | 0.072 |
| section.design | 20407317 | 0.278 |
| section.readiness | 3920998 | 0.053 |
| section.acceptance | 11370334 | 0.155 |
| section.gates | 2875879 | 0.039 |
| section.open-questions | 5109068 | 0.070 |
| section.revision-log | 5636615 | 0.077 |
| section.reuse-audit | 4076474 | 0.056 |

Revisions before the first build commit, over 2005 built specs: mean 3.10, median 2, most 15.
Spec-audit records per spec: 1958 of 3561 specs have one, mean 0.74 over all, 1.34 over those, most 22.

### The recommendations

`structure` when f + v > 2 b; `trim` when f = 0, v = 0 and b >= 0.05; `keep` otherwise.

- section.goal · keep · f 0.015 · v 0.027 · b 0.036
- section.scope · structure · f 0.582 · v 0.186 · b 0.164
- section.non-goals · keep · f 0.020 · v 0.099 · b 0.072
- section.design · keep · f 0.161 · v 0.249 · b 0.278
- section.readiness · keep · f 0.013 · v 0.070 · b 0.053
- section.acceptance · structure · f 0.174 · v 0.188 · b 0.155
- section.gates · structure · f 0.024 · v 0.114 · b 0.039
- section.open-questions · keep · f 0.004 · v 0.026 · b 0.070
- section.revision-log · keep · f 0.000 · v 0.005 · b 0.077
- section.reuse-audit · keep · f 0.007 · v 0.036 · b 0.056

Were each finding counted under every section it names: section.readiness would read structure at f 0.040.

### The trial

- this unit has no build commit at this commit, so no spec is dated after it
- field form: 0 spec(s)
- old form: 0 spec(s)
- mixed form: 0 spec(s)
- floor 8 of each form · bytes at most 1.25 times

verdict: PENDING
```
