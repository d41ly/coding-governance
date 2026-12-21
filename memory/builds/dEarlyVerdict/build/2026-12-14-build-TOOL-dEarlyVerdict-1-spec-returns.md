# The two spec writers' returns, verbatim

**Serves:** log TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8
**Caused-by:** TOOL-dEarlyVerdict-1

Each writer worked from its rendered handoff under `prompts/`: units 1, 2, 3 and 8 from
`2026-12-14-prompt-TOOL-dEarlyVerdict-1-5-spec-writer.md`, units 4 to 7 from
`2026-12-14-prompt-TOOL-dEarlyVerdict-1-6-spec-writer.md`. The prompt writer for units 4 to 7 first
refused, because the driver's question asked the spec writer to run `writing_practice.py check
pinned-facts` and `positional.py check`, two gates outside its ceiling; the driver moved both checks to
the main loop and the prompt writer framed the rest.

## Writer of units 1, 2, 3 and 8

- outcome: done · authored TOOL-dEarlyVerdict-1, -2, -3, -8 · alreadyPresent none · refused none
- TOOL-dEarlyVerdict-1 · adds `routed_commits.py --red-fix-message`, calling the shared predicate `check_red_fix_legs`, which the RANGE half now calls too. Trailers are read with `git interpret-trailers --parse`; the manifest is read from the hook's index through a new `index=` keyword on `run_git` and `read_blob_batch`. The commit-msg block runs only when a `grep` finds a `Red-fix:` line and no MERGE_HEAD exists, and mirrors the RANGE preconditions (names no unit, stages a routed path), so it refuses nothing the push admits.
- TOOL-dEarlyVerdict-2 · adds `deviation_join.py --staged`, run by a pre-commit block only when a staged path matches the spec pattern. It refuses a CLOSED or WONTDO spec edit only when the edit is material, moves no rev, sits in a cutoff build that is not a chain build, and no deviation record in the index departs from `<unit>@rev-N`. CLOSED status stands in for first pass; the spec states where the two differ.
- TOOL-dEarlyVerdict-3 · adds `derive_cited_form` with an exact `CITATION_FORM` of five forms plus whitespace squeeze, used by `check_material`. Over 1286 spec revisions since 2026-12-01 at 527e0c25, 560 read material and 22 become immaterial, all from four pin-only commits (0cc9bb8ff, 0e7b1a1ae, 295ecad06, 3154c5765). F1 is a FACT-QUESTION resolved by its probe. dFreeFlow's deviation-15 re-pin is not citation-only (it adds words and drops figures from §9), so the arm replays only its three citation edits.
- TOOL-dEarlyVerdict-8 · adds the value-only trailer key `Gov-Mint` (the full sha of the tip the mint was minted onto) as an edges.toml row; FLOOR_KEYS stays, since the unattended kit's copy is a sibling's. `check_lander_mint` admits an id-less mint in both halves when the subject matches the mint pattern, `Pass:` is `none` and the sha agrees with the subject's sha8. c9e179d518d2 is waived in ROUTED_COMMIT_WAIVED with its reason; the lander's half is a MED ask in this build's BACKLOG.md; 469e1649 is out of scope.
- Checks: hygiene check 12 and spec tokens exit 0 on every spec; lexicon `--suggest` OK for every minted name; pinned-facts and positional regexes run by hand over the untracked specs, 0 findings.

## Writer of units 4, 5, 6 and 7

- outcome: done · authored TOOL-dEarlyVerdict-4, -5, -6, -7 · alreadyPresent none · refused none
- TOOL-dEarlyVerdict-4 · a new verb `ratchet.py cutoff-dates --staged`, with a parser shared with `measure_cutoffs` (`parse_cutoff_day`) and an eight-digit calendar-day check; the hook runs it only when a staged path ends in `date-cutoffs.txt`.
- TOOL-dEarlyVerdict-5 · M3 F1 resolved to (c): the pin is the date-cutoffs ledger's armed rows. (a), derived from the conf walk, lost: the probe shows the walk and the signal count the same 41 assignments, so the required red can never happen. (b), the widen verb also widening drift-pins, lost: admission needs a record naming its own population, so it would write two records. An existing drift-pins row still decides over the derived pin; this tree drops its own row.
- TOOL-dEarlyVerdict-6 · M3 F1 resolved to (a): `lexicon.py --staged -- <paths>` (`check_staged_names`) grades staged build/ instruments at commit. (b), a cell of their own, lost: it would move 167 of 1448 verb offenders out of the pin, needs a path selector the conf grammar lacks, and refuses nothing at commit. It does not read `lexicon.at-commit`, which is deferred TOOL-dMindYourWords-9's; it reuses that spec's name `check_staged_names`.
- TOOL-dEarlyVerdict-7 · an optional `[[ledger]]` key `count`, "offences" (default) or "measured", read by ratchet.py alone; under "measured" widen writes the seed's measured count. shell-role and date-cutoffs declare it. Closes TOOL-aHonedLegs-10.
- Noted: units 5 and 6 each take a slow suite (drift-audit and lexicon selftests), whose new arms are seen RED by direct probes; units 4 and 6 add pre-commit lines, so the close owes one `ratchet.py widen shell-role`; units 4 and 6 document the refusal on a new `help/commit-checks.md`.
- Checks: hygiene check 12, spec tokens and lexicon clean on each spec.
