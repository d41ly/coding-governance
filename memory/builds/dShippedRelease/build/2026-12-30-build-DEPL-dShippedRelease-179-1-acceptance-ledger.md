# DEPL-dShippedRelease-179 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-179
**Caused-by:** DEPL-dShippedRelease-179

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each criterion
was seen by one case of the program it names, run alone over a scratch project, and each of those cases printed no miss. No new
arm was seen red here: that reading is the main loop's.

**Evidences:** DEPL-dShippedRelease-179
- AC1 — `python tools/integrations/ci_import.py --fixture --case leg` — over a green run at the parent, a run at HEAD that is
  `in_progress` beside a row of another job, one that is `queued` with no jobs, and one that is `in_progress` with a success of the
  job itself each read `NONE` at HEAD, naming the run and its status.
- AC2 — `python tools/integrations/ci_import.py --fixture --case leg` — `startup_failure` with no jobs reads `RED` with that word. So
  does a job skipped in a failed run where its block has `needs:`, on one line, as a list and as a quoted key. A run that ended a
  success with no row of the job reads `DEAD PROBE`. An unknown conclusion and an empty one stop the walk too.
- AC3 — `python tools/integrations/ci_import.py --fixture --case leg` — the skipped job beside a success of `Unit tests (docs only)`
  reads the parent's `RED`. A sibling named `${{ matrix.suite }}` gives `DEAD PROBE` with the sibling's id, and a job whose block
  declares a matrix reads `GREEN` from its rows.
- AC4 — `python tools/integrations/ci_import.py --fixture --case plan` — the plan prints that the job `suites` `may show the same name`,
  and `import` of that one exits 1 and writes nothing. With a matrix the sibling `test (docs only)` is named the same way, and
  with none the job reads `import`.
- AC5 — `python tools/integrations/ci_import.py --fixture --case leg` — a total above the rows is `DEAD PROBE` for the leg and the
  probe, where the second page does not answer and where it is empty. With a failed push run on that page the leg reads `RED` at HEAD.
- AC6 — `git grep -n "&page=" -- tools/run-gates/remote_verdict.py tools/integrations/ci_import.py` — the one line outside the
  fixtures is in `read_listing`. `python tools/run-gates/verdict_backends.py --fixture --plant held` prints `all held`.
- AC7 — `python tools/integrations/ci_import.py --fixture --case secret` — `leg`, `probe` and `platform_matrix.py verify` hold neither
  the token nor the address, with the token as a password, alone as the user, and in `branch.main.remote` as a URL and in the scp
  form. The first two name `git remote set-url`, and the last two ask for a remote's name.
- AC8 — `python tools/run-gates/platform_matrix.py bar --fixture --case ci` — two remotes and none chosen print `cannot choose a remote`
  with `GOV_REMOTE` for each platform, and nothing of a github.com repository. The case `secret` sees the same of `leg` and `probe`.
- AC9 — `python tools/integrations/ci_import.py --fixture --case secret` — with `read_anchor` stood in for by one that repeats the
  address, each of the three prints `<redacted:url-userinfo>` in its place.
- AC10 — `python tools/integrations/ci_import.py --fixture --case leg` — a run that ended `success` at HEAD reads `GREEN` there, and so
  does one that ended `failure` where the job itself succeeded. A job skipped in a run that ended `success` or `skipped` reads the
  parent's verdict. The cases `walk` and `secret` hold over plants that state `status`, `conclusion` and `total_count`.
- AC11 — `grep -n -e "needs:" -e "may show the same name" -e "git remote set-url" -e "never started" help/ci-import.md` — each of the four
  has a line, and the sentence on landing twice still says `NONE` until the run has ended.

The other cases of the program, `refusals`, `test-table`, `registration`, `import` and `held`, held as well, and so did the plant
`remote-green` of the verdict backends, which reads a repository through `read_remote_repo`.

The rename in `tools/runtime/dispatch.js#checkFileHeld` was read by `lexicon.py --offenders`, which no longer lists it, and by a
probe of `readManagedRows`: a row whose hook file lies in the project stands, and one that climbs out of it is passed over.
