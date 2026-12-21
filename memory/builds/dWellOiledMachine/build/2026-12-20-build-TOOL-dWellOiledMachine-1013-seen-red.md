# TOOL-dWellOiledMachine-1013 — the gates this build saw red, then green

**Serves:** journal TOOL-dWellOiledMachine-1013
**Caused-by:** TOOL-dWellOiledMachine-1013

The main loop took each reading on node a, in a throwaway clone at the commit its line names. The break was
staged uncommitted there, the gate or the probe the line names read red, and it read green with the break
taken back out. No merge bar ran. A gate of this build with no line here has no observed red recorded yet.

**Evidences:** TOOL-dWellOiledMachine-1013
- seen-red — `runtime points registry` — red `1304074ed` — green `1304074ed` — an adapter naming no point
- seen-red — `runtime next tails` — red `648298d53` — green `648298d53` — one `terminal = true` taken out of `tools/runtime/kit.toml`, so `command.runtime.trace` ended with no tail
- seen-red — `runtime bindings fixtures` — red `1304074ed` — green `1304074ed` — `Gov-Act` dropped from `FLOOR_KEYS`
- seen-red — `commit-keys selftest` — red `1304074ed` — green `1304074ed` — the act-only rule returning None
- seen-red — `runtime graph fixtures` — red `1304074ed` — green `1304074ed` — the `half` case over a graph answered at every sweep
- seen-red — `runtime lifecycle fixtures` — red `1304074ed` — green `1304074ed` — the `request-record` case with the proof ignored
- seen-red — `runtime limits fixtures` — red `1304074ed` — green `1304074ed` — the `invalid-input` case with an invalid input journalled
- seen-red — `runtime owner fixtures` — red `1304074ed` — green `1304074ed` — the `loosening-silent` case with silence always applied
- seen-red — `runtime progress fixtures` — red `1304074ed` — green `1304074ed` — the `replay` case with the closed state ignored
- seen-red — `runtime waits fixtures` — red `1304074ed` — green `1304074ed` — the `declare` case with ids minted by time
- seen-red — `record door fixtures` — red `1304074ed` — green `1304074ed` — the token-shape refusal taken out, read by `token-mail`
- seen-red — `runtime hook-cap fixtures` — red `1304074ed` — green `1304074ed` — `hook_additional_context` read as `hook_success`
- seen-red — `runtime workspace fixtures` — red `1304074ed` — green `1304074ed` — a HEAD start reached while a remote exists, read by `remote`
- seen-red — `branch-reconcile selftest` — red `1304074ed` — green `1304074ed` — the leased check taken out; observed by a direct probe of the changed function, the suite itself not run
- seen-red — `runlog selftest` — red `1304074ed` — green `1304074ed` — the pruned-head start test taken out; observed by a direct probe of the changed function, the suite itself not run
- seen-red — `build-index selftest` — red `1304074ed` — green `1304074ed` — a suite path read verbatim; observed by a direct probe of the changed function, the suite itself not run
- seen-red — `process-monitor census selftest` — red `1304074ed` — green `1304074ed` — `resolve_home` returning the health log's folder
- seen-red — `format-guard self-test` — red `1304074ed` — green `1304074ed` — the message key changed
- seen-red — `loop request fixtures` — red `1304074ed` — green `1304074ed` — the stdin read taken out
- seen-red — `loop budget fixtures` — red `1304074ed` — green `1304074ed` — the refusal's text changed, read by `driver-exhausted-by`
- seen-red — `python reads (a name never bound, an import outside its guard)` — red `1304074ed` — green `1304074ed` — the sorted walk taken out of `py_reads.py`
