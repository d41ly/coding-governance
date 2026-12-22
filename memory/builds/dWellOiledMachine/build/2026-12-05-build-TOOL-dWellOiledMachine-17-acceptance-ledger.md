# TOOL-dWellOiledMachine-17 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-17
**Caused-by:** TOOL-dWellOiledMachine-17

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon excepted (`lexicon OK`,
and `--suggest` OK for each new function name). The criteria were observed on 2026-12-05 at base `3fc89ad0f`
by probe scripts in the run's scratch: `grants.py --check` and `grants.py register` over scratch registries
with a stub scope probe, and a real `git push` through a copy of the edited `.githooks/pre-push` into a bare
fixture remote under `%TEMP%`, whose work tree carried copies of the runtime kit's scan files and the policy
kit, a registry with one adapter row whose grant names the reference `fixture`, and a landed policy setting
`runtime.secret-home = "env-injected"`; the value and the `ghp_`-shaped token were generated per run. The
section 7 `New arm:` lines were written, not run: `test_grants` in `tools/runtime/selftest.py` and the
secret-scan arm at the end of `.githooks/pre-push.test.sh`; their RED-first observation and the legs section
7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-17
- AC1 — over a registry of a row with no `grant`, one with `service = ""` and one whose `secret` was a
  generated `ghp_` value, `--check` printed `· no grant`, `· grant.service is empty` and `· grant.secret is a
  value shaped github-token, written where a reference belongs`, each naming `(point.fixture/<name>)`, and
  `grants: 3 adapter(s), 3 refused`, exit 1, the token absent from the output; the three rows corrected
  printed `3 adapter(s), 0 refused`, exit 0.
- AC2 — a row declaring `scopes = ["repo:read"]`: the stub probe printing `repo:read` and `repo:write`
  printed `grant — refused · point.fixture scoped · wider than declared: repo:write`, exit 1; printing
  `repo:read` alone, `grant — point.fixture scoped · scopes repo:read`, exit 0; exiting 3,
  `dead probe: it exited 3`, exit 1.
- AC3 — the value in a tracked file, in a `memory/` record, in a commit message, base64-encoded in a file,
  and in a `refs/gov/runs/fx` commit message: each push exited non-zero with the refusal file's token
  `secret-value` and a witness reading `value yes · commits 1/1 · … · matches 1 · id <12 hex>`.
- AC4 — `GOV_SECRET_FIXTURE` unset: refused, `value no` and `dead probe`; the enumerator
  `read_update_commits` stubbed to return no commits on a two-commit push: refused, `commits 0/2` and
  `dead probe`; the row set `anonymous`: `value anonymous · … · matches not applicable`, landed, no `matches 0`.
- AC5 — a pushed file carrying a generated `ghp_` token and no value printed
  `secret-shape — pre-push · github-token 1` and landed; with `secret-scan = "value-gate"` landed in the
  fixture's `.governance/policy.toml`, a push of the same file printed no `secret-shape —` line and landed.
- AC6 — a code-only push and a clean `refs/gov/runs/fx2` push both landed, reading
  `commits 1/1 · blobs 1 · matches 0` and `commits 1/1 · blobs 0 · matches 0`.
- AC7 — `grep -cF` of the value and each of its encodings over every push's output, the child's witness
  lines in it, and `runlog/pushes.log` summed to 0, with `scan.1=secret-scan — pre-push` lines present in
  the run log.
- AC8 — `grep -n "runtime.secret-scan" help/runtime.md` found line 102, the heading of the section S11 adds.
