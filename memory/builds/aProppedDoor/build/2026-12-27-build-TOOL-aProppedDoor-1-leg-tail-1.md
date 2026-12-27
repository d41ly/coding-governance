# TOOL-aProppedDoor-1 leg-tail 1 — encoding posture (JavaScript text IO names its encoding) failed in run unattended-17983568788956398715-3967587

**Serves:** leg-tail TOOL-aProppedDoor-1

- **Leg:** encoding posture (JavaScript text IO names its encoding)
- **Hash:** a9d990356231f9b4e43a406a412b12cc0c52b196
- **Run:** unattended-17983568788956398715-3967587
- **Sha:** 1d8c95f61e0613fb49607f6ab440c395cc3f73aa
- **Cause:** run:aProppedDoor

```
# run-gates | leg encoding posture (JavaScript text IO names its encoding) | exit 1
encoding-posture: 1 finding(s) over 43 tracked *.js. Text IO with no named encoding uses the platform default, which is cp1251/cp1252 on a Windows node: name the encoding.
  tools/runtime/gate-guard.js: 1 unencoded [js-io] call(s) and no registry row declares them — pass encoding="utf-8"
  - [js-io] tools/runtime/gate-guard.js@061cde96:1239:40 — spawnSync(...) names no encoding
```

The tail above is kept as printed, except that a cited line or check number is respelled in the form the citation check accepts, so the `Hash` names the original bytes.
