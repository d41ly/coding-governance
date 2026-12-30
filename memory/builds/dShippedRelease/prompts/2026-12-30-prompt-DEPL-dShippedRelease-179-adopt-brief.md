# Brief: unit 179, the imported CI verdict says only what the host finished saying about that commit

**Serves:** journal DEPL-dShippedRelease-179
**Caused-by:** DEPL-dShippedRelease-19

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26, whose mandate is the build README at BASE.

## The brief

### Goal

The closing diff review's round 1 confirmed a BLOCKER, item B1 of `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md`. The build method's diff-exit rule promotes a BLOCKER to a unit of its own whose mechanism closes it. This unit is it. The imported-CI leg skips an unfinished or never-started run at HEAD and passes the merge bar on an older commit's green. Items H1, H2 and H3 of the same review change how the same functions read a run and its jobs, so this unit takes them with it.

### Items

1. Write spec `DEPL-dShippedRelease-179`, a new file of the build's `spec/` folder dated 2026-12-30, ordered directly after the last unit of the build, Tier-2, status SPECCED, base `3b68c1862b`. Follow the header shape of `DEPL-dShippedRelease-144`, a unit added to this build by a review.
2. B1: `tools/integrations/ci_import.py#read_job_conclusion` and `#read_walk` read the run's own `status` and `conclusion` before they walk on. A run that has not ended answers NONE and is named. A run that ended `startup_failure`, `failure`, `cancelled` or `timed_out` and lists no such job never lets an older commit's green through. The walk goes to the parent only for a completed run in which the job was truly skipped or is no part of the run.
3. H2: another job's success is never read as the imported job's. The ` (` form counts only where the job's block at that sha declares a matrix, and an ambiguous sibling name is a dead probe in the leg and a refused import in `plan`.
4. H3: a list of runs that the host cut off is never read as whole. Page until the host's total is read, or answer a dead probe.
5. H1: no output of `leg`, `probe` or `tools/run-gates/platform_matrix.py verify` holds a credential that stands in the git remote URL. `tools/run-gates/remote_verdict.py#read_anchor` never echoes the URL, the printers redact, and the remote ladder's own refusal keeps its reason.
6. Acceptance: the three B1 cases, in progress with only a sibling job, queued with no jobs, and `startup_failure`; the two H2 cases; a total above its rows; and a remote URL that carries a planted token. Each is a case of the fixture behind the leg `ci import fixtures`. A run that ended green at HEAD, and a job truly skipped at HEAD, keep today's answer.
7. `help/ci-import.md` says what the leg answers for each of these, in the page's own words.

### Acceptance

- The spec is written with status SPECCED, and each `[section.scope]` item is observed by a criterion that is false on today's tree.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec, and no edit to `tools/`, `help/` or a record.
- Findings H4 to L4 of the same review, which fix passes take.
- No new verdict word where one of the leg's present words serves.

### Limitations

- Write that one spec alone. Do not commit: the main loop commits it with its records.
- Section 8 holds no open question. A fork is resolved there with its reason.
- Section 7 declares each new arm on a `New arm:` line and names each leg the written paths trip.
- A spec states no bare figure: pin it with a commit sha or the word PINNED on its line.

### Reuse

`tools/run-gates/remote_verdict.py#read_remote_verdict` already checks a run's status, `redaction.render_redacted` of the runtime kit, and `receipt_fields.check_release_field` for a refusal that names no URL.
