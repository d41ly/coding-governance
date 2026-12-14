# TOOL-dFreeFlow-3 — acceptance ledger

**Serves:** log TOOL-dFreeFlow-3
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-3

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
a pass-time probe of this unit's own code on 2026-12-14, from base `7e41cac06`, its probe scripts and outputs
kept in the run's scratch directory outside the repository. Three suite arms are owed a RED-first observation
at the close, named by the spec's `New arm:` lines: the unattended suite's sliced `FF3` filer rows (AC1 AC2
AC3 AC5), its `run_ih --close` deviation-ask rows (AC4), and the build suite's `FF3` rows (AC6 AC7 AC8).

**Evidences:** TOOL-dFreeFlow-3
- AC1 — `write_deviation_asks tFix` — sourced from `tools/unattended/unattended.sh` with `read_roster_family`, `derive_ask_seq`, `read_ask_back` and `write_ask_views` doubled, over a scratch repository holding an editorial, a loosening and a breaking record of `TOOL-tFix-1` each in its own commit, it filed two HIGH asks naming `TOOL-tFix-1`, the stems `-deviation-2` and `-deviation-3` and `git revert --no-edit` with each record's full adding sha, none naming `-deviation-1`, and printed `deviations: 3 record(s) of tFix, 2 loosening or breaking, 2 filed or reused`.
- AC2 — `cmp` — the second call over that tree printed `already OPEN HIGH ... · reused` for both records and the backlog file compared byte-identical to the first call's.
- AC3 — `git status --porcelain` — with `ASKS_CMD` blank the call printed both rows under `deviations: ASKS_CMD is blank` and the porcelain was empty; with `resolve_kit_dir` doubled to fail and the slug class loaded it printed one `deviations: not read — the memory-tree kit's build_records.py does not resolve beside this kit` line; both returned 0. A staged record in no commit printed `in no commit, so no revert names its pass; not filed`.
- AC4 — `awk` over `verb_close` — `write_deviation_asks "$slug" || :` sits at body line 252, after `[ "$unmet" = 0 ] || return 1` (214) and `fail 105` (226), before the first `park "$rel" override` (256) and `set_fact "$rel" phase LANDING` (274).
- AC5 — `write_ask_rows` — with `ASK_SAY` unset it printed `gates-green: filed ask TOOL-tFix-9 for leg x, HIGH`, and from a caller holding `local ASK_SAY=deviations` it printed `deviations: filed ask TOOL-tFix-9 for leg x, HIGH`.
- AC6 — `fold` — a `node` probe evaluating `tools/workflows/unattended-unit.js` under stub hooks, `specPath` `mem/builds/tBFix/spec/s1.md` and a committed 40-hex `sha` and `base`, returned `fold` holding `git diff --name-only --diff-filter=A <base> <sha> -- ':(glob)mem/builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md'`, `FOLD:`, `--input spec=mem/builds/tBFix/spec/s1.md`, `Pass: none` and `beside the next dispatch`, and logged `fold: ordered`.
- AC7 — `fold: none —` — `committed: false`, a sha holding a space and a backtick, a `specPath` of `s1` and one under `builds/tOther/` each returned no `fold` key and logged `fold: none —` with its reason; with `passBase` `fedcba9` the range opened at it and the text said `once the pass's worktree is merged back`.
- AC8 — `git show 71ac11ee:tools/workflows/unattended-unit.js` — that BASE file, the pre-change HEAD file and the changed file returned byte-identical `nextAction` strings for `passBase` given, a usable `base`, a `base` prefixing `sha`, and no `base`.
- AC9 — `grep -c` — the stage-5 `fold` step counted 1 in `tools/roles/SKILL.template.md` and 1 in `.claude/skills/build/SKILL.md`; the dispatch sentence and the `deviations:` close sentence each counted 1 in `tools/unattended/VERBS.template.md` and 1 in `memory/guides/UNATTENDED-VERBS.md`, which `diff` read byte-identical.
- AC10 — `python tools/roles/render_agents.py --check` — exited 0 after the render; `.claude/agents/gov-spec-writer.md` carries `edits a CLOSED spec beyond a deviation fold` and the `FOLD:` paragraph. The role body measured 9306 bytes against its 8660 budget under `budgets.enforce` warn, 8965 before this edit (DERIVED: render_agents.py).
- AC11 — `test -f help/deviation-close.md` — the page exists and names `write_deviation_asks`, `deviations:`, `git revert --no-edit` and `fold`; `help/README.md` links it; `tools/unattended/README.md` holds `## The close's deviation asks` naming `write_deviation_asks`, and `tools/workflows/README.md` the `fold` bullet.
