# memory-tree — structured, machine-linted project memory

A project-agnostic kit that turns the governance charter's memory-and-decisions *principles*
into a concrete, gated folder structure: one `memory/` tree organised by development discipline, with
per-feature `builds/` folders, index budgets + rotation, a status vocabulary, a GENERATED work-state
index, and a hygiene gate that keeps it that way. The owner reads indexes, not files; sessions stop burning tokens
re-deriving what memory already records.

Opt-in. Everything project-specific lives in one repo-root `.memory-tree.conf`; the scripts and rules
below are identical across repos. (Reference implementation: adopter ic's `docs/`→`memory/` reorg,
ARCH-bOrderlyAtlas-1.)

## What's here

| File | Role |
|---|---|
| `.memory-tree.conf.example` | the per-repo config — `MEMORY_ROOT`, `DISCIPLINES`, discipline→`FAMILIES`, optional `TOMBSTONE_ROOTS`. Copy to your repo root as `.memory-tree.conf`. |
| `check-memory-hygiene.sh` | the gate — 32 checks (1-12, 21, 22, 23 and 25 in the shell, 13-16 delegated to `corpus_ids.py`, 17-19 to `gotchas.py`, 20, 24, 27 and 28 to `row_grammar.py`, 26 to `transition_audit.py`, 29 and 30 to `gen_build_index.py`, its `--check-coverage` and `--check-asbuilt`, 31 to `build_records.py`, its `join red-fix`, 32 to `gen_build_index.py`, its `--reuse-scouts --check`; 21 owns its fail branches in the shell and delegates only the PARSE to `gen_build_index.py`, because `check-arms.py` discovers its population from tracked shell and cannot see a Python raise), grandfather-aware, with a `--staged` pre-commit fast leg. THE single source; CI/hook/gate-runner all call it. |
| `row_grammar.py` | check 20 — one id, one row per row document. The tolerated duplicates are KEYED, one row per `(shard, id)` of `project/row-duplicates.txt`, both ways: a duplicate with no row reds and so does a row no duplicate matches; an absent home is the empty population, the strictest one (TOOL-dWitnessedBar-17 S1). Arms live in its own `--selftest`, which is a gate leg, because the shell arm-scanner cannot reach a Python module. Also the backlog-row grammar other engines import (`parse_row`, `census`), each shard's live and unranked counts (the `live-rows` and `severity-unlabelled` populations, registered unseeded, announced as NOT MEASURED), `--list-duplicates`, the `row-duplicates` seed, and `--ages`, row age DERIVED from git. Check 27 is its `--check-relations [<base>]`: a decision row or gotcha added since the mainline merge-base whose top hit in the index `id_grammar.py` builds clears `NEAR_MATCH_GATE`'s floor must name it or carry a relation token (blank = NOT ARMED, announced); `--measure-relations [<floor> [<base>]]` replays the history to measure a floor before arming it. Check 28 is its `--check-content [<base>]`, always on: a decision row's or gotcha body's normalized text held by two identities reds when one holder was added since the mainline merge-base; a duplicate whose every holder had landed is counted, never reported. |
| `gen_build_index.py` | the generated build index (`--write` / `--check` / `--selftest`); check 9 calls it. Renders each build README's generated region, `LIVE.md`, and `ledger/<month>.md` shards from build front matter plus every spec's status header — a build's status is a pure function of its units', so nothing is authored and nothing rots. The front matter's `status:` key answers only until a spec carries a status header: the `status: OPEN` both scaffolds write then retires, `--check` naming the README as drift and `--write` removing that one line, and any other value beside a spec header is refused. `--write` writes only the artifacts whose bytes moved, compared as the UTF-8 bytes it would write, so a CRLF copy is rewritten and the tree it leaves is the one a full rewrite leaves; it prints `build-index: wrote <n> artifact(s), <k> unchanged`. With `LIVE_DORMANT_DAYS` set, `LIVE.md` gains a `Last record` column, the newest date the build's own records carry, and an `Activity` column reading `active` or `dormant` against the newest record date in the tree, active rows first; blank renders the file unchanged. With `LIVE_LANDED_UNCLOSED` set to `1`, `LIVE.md` also gains a trailing `Landed-unclosed` column, each live build's non-terminal units whose id tracked product source cites, read by calling the drift-audit kit's own `non_terminal_specs_cited_by_product_source` signal in-process, so it is a candidate to close and never a verdict; the kit is a declared slot, so where it does not resolve the column reads `not-installed: drift-audit` and the render proceeds (PLAY-dOrderedCharter-17), an empty evidence population refuses rather than rendering zeros, and blank never imports it. Under `BACKLOG_MODE=builds` it also renders the family views and owns the `--asks` print modes and the `--new-build` scaffold; its `--selftest` compares [Backlog modes](#backlog-modes--authored-shards-and-per-build-asks) against `backlog.py`'s declarations. With the policy key `memory.staged-render` reading `on` at the landed revision, through `tree_lib.read_policy_value` (TOOL-aTrimmedWait-10), `--write-staged` is the pre-commit hook's remedy for a `HYGIENE check <N> FAILED` refusal, N = 9: it writes only the artifacts whose bytes moved and stages them, with each removed orphan shard, into the index the hook was handed, and exits 0 only when it staged one, after which the hook grades the leg again; the key reading anything else, a refused read or no policy kit beside this one, an index other than the repository's own or its `.lock` (a partial commit, where the hook runs `--write` and stages the result itself), an unstaged render input, a data-loss guard or nothing moved each decline by name, write nothing and exit 1, and the hook refuses as before (TOOL-aTrimmedWait-3). |
| `backlog.py` | the per-build ask model: the `BACKLOG.md` grammar, the spec-header verbs `closes` and `advances`, the order-free status fold, the verdicts as data (`VERDICT_CODES`), READY, and the family-view renderer with the one relocation recipe. A library that reads no tree; its arms run inside `gen_build_index.py --selftest`. Its one verb for another kit, `render --json`, reads a JSON list of `{shape, args}` on stdin, `shape` one of `ask`, `sev` and `status`, and prints each row through that row's renderer; anything else exits 2 naming it and prints no row (TOOL-dFurnishedOrders-7). |
| `migrate_backlog.py` | the switch from shards to per-build asks: the planner (`--plan`), the switch-over writer (`--write`), the relocation engine (`--relocate` / `--ingest` / `--repair`), the straggler census (`--stragglers`) and the recipe (`--recipe`), plus `--selftest`. It calls `backlog.py`'s grammar and fold and `transition_audit.py`'s delta, and spells neither. |
| `transition_audit.py` | hygiene check 26, the transition-merge audit: a merge joining a lineage that edits authored shards to one that renders them from build folders must account for every row change with one `RELOCATED` row. Dormant under `shards`; under `builds` it keys rows through this kit's `id_grammar.py` anchor grammar and refuses by name without it. |
| `transition-audit.test.sh` | check 26's arms, each over a throwaway repository running the real checker. A repo-subject leg rather than a held self-test, because one arm compares the tracked hooks with the wiring declaration. |
| `tree_lib.py` | the helpers two or more engines here share — the conf parser, the fence reader, the status vocabulary, `kit_rel`, `build_git_env` (the kit's one git pin policy), and since TOOL-dTrueNorth-20 the one adding-commit reader `read_adding_commits` (the oldest add under one glob pathspec) and the one `<rev>:<path>` bytes reader `read_blobs_at`, each failed git call an `OSError` naming it, and since TOOL-dTrueNorth-29 the record-binding reader `read_bindings` and the status-header grammar `HDR_RE`, which the generator and the deviation join both read, with the helpers `read_bindings` calls — so no engine imports a sibling engine. |
| `routed_commits.py` | the `routed commits name a specced unit` leg (TOOL-aRoutedQuill-3): every non-merge commit committed on or after `ROUTED_COMMIT_CUTOFF` that touches `ROUTED_PATHS` names a unit id, in its subject or a `Pass:` trailer, whose spec existed at its first parent. It blocks on the commits that have not landed (TOOL-aLapsedWaiver-3): `$GATE_PUSH_BASE..HEAD` where that names a commit, as at the pre-push hook, else what `HEAD` holds past the landed tip, which `resolve_landed_tip` answers, else all of `HEAD` with the reason, a red fix then admitted whatever the lane key says. The landed commits past the mark of `<MEMORY_ROOT>/project/routed-debt.txt` are graded beside them, and one that breaks a rule is printed under `LANDED` and never moves the exit. `--debt-write` files each such commit once, as one row of that file: the sha, the landing that brought it in, the finding; it keeps the rows of the landed copy byte for byte, judges only what landed after the mark, moves the mark to the landed point and repairs a line that does not parse. `--debt-check` refuses a line that is no landed violation, a mark that is missing, doubled or not landed, and never a missing row. Both do nothing and exit 0, saying why, where the landed tip is not the remote's own ref though a remote exists; both exit 2 on a history cut short. Where HEAD and the tip have several merge bases, what any of them holds has landed, and `--debt-write` leaves the file as it is; a refusal of `--debt-check` then names the merge of the default branch that comes before the write. The file is a `[[generated]]` output, so the lander's `regen.py --write` files what the landing before it brought in. It no longer catches a landed commit that only a later rule, path or moved spec would refuse, nor a row deleted by hand once that landed past the lander. Constant git spawns. Exit 2 refuses an unarmed conf, an empty id map, a truncated log and a SHALLOW clone, so CI checks out with `fetch-depth: 0`. `--newest-unit <range>` is the lander's mint-subject reader. `read_newest_units(repo, range, paths)` is its many-path form, which the runner's size-warning scan calls from one python process for every warned subject (TOOL-dLeanLanding-2): it loads the conf, the families and the spec map once (`load_unit_specs`), walks each path by its own `git log`, `read_path_unit`, under at most `deviation_join.PICKAXE_JOBS_MAX` workers capped by the CPUs, and answers each path in order with a unit, `''`, or the exception that path's walk raised, so one bad path spoils no other; a refusing shared load raises from the call. It admits THE LANDER'S MINT (TOOL-dEarlyVerdict-8), the lander's `Gov-Mint:` trailer: a graded commit naming no unit and no lane candidate passes, landed or not, where its subject is `mint: kit versions onto <remote>/<branch> at <sha8>` whole, its `Pass:` reads `none` alone and its one `Gov-Mint:` value is a full sha opening with that `<sha8>`, and each summary line counts it as `<n> lander mint(s)`; the key is read only where the playbook kit's `edges.toml` registers it, so under the floor keys an id-less mint reds `no unit id`, and it does not check that the lander wrote the commit, that the sha names the tip it minted onto, or what the commit changes. `--selftest` is its own held leg, and runs `deviation_join.py`'s plant arms. It HOSTS the deviation join (TOOL-dTrueNorth-4) over the pushed range, where a base names a commit, and always the whole history, under `routed-commits: deviation` lines and the chain's `report` value, so a chain member never moves its exit, while each member of a build opened on or after `DEVIATION_BUILDS_CUTOFF` that no record joins is one finding that reds the leg (TOOL-dFreeFlow-2): off in one line, with no git call, unless all four DESIGN_* keys are declared, the key rule `design_lib.read_design_keys` states (TOOL-dTrueNorth-16), a partial set refused, exit 2; armed, it starts one awk process for every revision text it strips, and one `git log -S` for each ledger line and each rescope row, run concurrently under at most eight workers (TOOL-aHonedLegs-3), beside the constant ones, and a declared design it cannot measure is refused, exit 2. It also grades THE INLINE LANE'S LIMITS (TOOL-aNimbleMend-10): every non-merge commit carrying a `Red-fix:` trailer, whether or not it names a unit, against four limits, and a finding on a commit that has not landed reds the leg. L1 size, at most 69 lines, added plus deleted, over the paths under `ROUTED_PATHS`, however many, a binary path over the bound; L2, no path the policy kit's `guarded-paths.txt` lists in the tree of the commit's first parent, at the path the list has in the working tree, the working tree's list where that parent holds none, the commit has no parent or the list lies outside the repository, and no path under `.governance/` where no policy kit resolves (TOOL-aTemperedLane-2); L3, no path under any build's `spec/` folder, less a plain modification, its mode unchanged, that leaves every byte outside the spec's one `gen:spec-records` region unchanged, both marker lines included (TOOL-aTemperedLane-1); L4, no path added under `ROUTED_PATHS`, a rename included. L1 and L2 leave out a fresh generated file (TOOL-aLapsedWaiver-1): one the commit's first parent declares as a `[[generated]]` output, whose `kit.toml` the commit leaves alone and whose declared check passes in a checkout of the commit, as the run-gates kit's `regen.py --fresh <rev>` answers. It is asked only for a commit over L1 or L2 without it, and any other path counts: a hand edit, a stale render, a row with no check, and every one where that kit is absent or its verb fails, which one line says. A finding names each declared file it counted and why, and one line under the findings names both ways out, a smaller commit or a unit whose micro-spec `gov_record.py new spec <ID> --tier 1` writes. One `red-fix limits` line per population names the count graded and the bound, a population holding no fix commit costs no git call, and any other one log, plus one read of the parents' lists where a fix commit has a parent and the list lies inside the repository, plus one read of spec blobs where a fix commit plainly modifies a spec, so three at most, and one `regen.py` process for each commit over L1 or L2. A commit whose only ids are ones no spec defines, an ask's id for one, is graded by its trailer as a commit with no id is, and with no valid trailer it is refused as `no spec defines it at HEAD`. `--red-fix-limits <rev>` grades one commit with the same predicate, the probe to run straight after a fix commit: exit 0 inside the limits, 1 over one, 2 when the rev names no commit or the commit carries no trailer. THE SAME RULES ARE ASKED BEFORE THE LANDING (TOOL-aLapsedWaiver-2): `check_commit_rules` holds every rule, and this leg and both hooks ask it. `--red-fix-message <file>` is the `commit-msg` hook's verb, for every commit: it makes the commit this one would be, the index's tree on HEAD (`GIT_INDEX_FILE`, which `run_git` and `read_blob_batch` take as `index`), held by no ref, reads its message with git's comment lines and without them, and grades it against the specs the index holds, read from the named builds' own folders. A conf that names no product path, and a commit that changes none and carries no `Red-fix:` trailer, print nothing. No hook is told an amend, so a red fix naming no specced unit is also graded where HEAD's own change writes a product path, by `read_head_change` (TOOL-dEarlyVerdict-10), and an amend of the message alone, one that adds code to its spec's commit and one that grows a red fix past a limit pass here and are refused at the push. A message that keeps the subject of a merge at HEAD is read as an amend of that merge and passes with one line. With a `MERGE_HEAD` the verb grades the commits the merge brings in that have not landed, which `resolve_landed_tip` answers: the remote's default branch, or the local one where the clone holds no ref for it, with the reason and the command that ends it. `--grade-commits <rev>` grades the commits listed on standard input, their specs read in the tree of `<rev>`: the `pre-push` hook hands it what each pushed ref publishes for the first time. Under the local default branch it leaves out what that branch holds, so a first push to a new remote is not refused for old commits. Both exit 0 with no finding, 1 on a finding, which refuses, and 2 where the check cannot run, which the hooks print and let through; `--grade-commits` exits 3 where the conf is armed and a listed commit cannot be read, and the push is refused; both read the lane key for a red fix naming no specced unit, once. The limits do not check whether the change is a fix, a new surface made inside an existing file, a deleted path, or how many product files a fix touches inside the line bound. Of a generated file whose check passes they do not check the size of its change, a generator changed with the file to match, a row an earlier commit added, or what the declared check does not compare. L2 does not check a path the list gained after the commit or in it, whenever the commit lands, nor a path an earlier commit took off the list, so a path unlisted in one commit, fixed in the next and relisted later passes; nor an edit of the list alone, nor the list's file mode; and where the list has moved, a parent holding none at its present path is graded by the working tree's list, which the graded run controls. A guarded list absent from the working tree, deleted by the fix commit or by any later one, leaves only the `.governance/` prefix, whatever the first parent's list holds (TOOL-aTemperedLane-3). L3 no longer checks what a fix commit writes between two unchanged `gen:spec-records` marker lines, which `gen_build_index.py --check` grades at the graded tip and never per commit, nor where the pair sits, so a pair an earlier commit widened widens what a fix commit may write. |
| `deviation_join.py` | the deviation join (TOOL-dTrueNorth-4), the product successor of the bootstrap instrument `deviations.py`'s population and join: every departure from the frozen design, or from a spec once its code has started, computed from history and joined to a `deviation` record (`<date>-build-<unit id>-deviation-<n>.md` in the departing build's `build/` folder, its grammar `HYGIENE.md`, "Record bindings"). Six arms over the chain builds' specs, the chain builds being `DESIGN_VIEW`'s Build column: a revision past the unit's first pass, a revision past its `@rev-N` audit pin, an `amended rev-N` ledger line, a divergence hand-back, a rescope row, and a `[chain]` clause-hash or `Baseline:` move since `DESIGN_BASELINE`; a revision changing only its status line and generated regions is no member, by the unattended kit's `GEN_REGION_AWK`, and neither is one changing only a citation form (TOOL-dEarlyVerdict-3): `check_material`, the one materiality test of both revision arms and of `--staged`, compares the two stripped texts through `derive_cited_form`, which drops a `(PINNED …)` or `(DERIVED …)` parenthesis, a parenthesis holding one backticked `path:n`, `path@oid:n` or `path#symbol`, the `@oid` and `:n` of a backticked `path:n` or `path@oid:n`, keeping its path (TOOL-dEarlyVerdict-10), a sha of 7 to 40 lowercase hex holding a letter and a digit that is no figure of digits, one `e` and digits, and the bare marks, each with the whitespace before it, and squeezes whitespace, so a re-pin moving no value is no revision while a changed figure stays material, as does any other changed word and the path of a backticked citation; it does not see a word changed inside a dropped parenthesis, a sha written as a design value, a whitespace-only change, a port alone changed in a backticked `host:port`, or a `host:port` alone in a parenthesis, the plants `cite-only` and `cite-figure` show it, and `check_cited_pairs` grades the table `CITED_PAIRS`, one row per alternation, lookahead and exception; nor is an audit's own fold, by `design_lib.check_audit_fold`: a commit moving the spec's header, every revision it moved holding a revision-log entry that cites by file stem a bound `spec-audit` record of the unit's build whose text names the unit, pinned or not, joins neither revision arm and owes no record. A move with no such citation is still reported, and so is a material edit moving no header. A unit's first pass is read by THE UNATTENDED DRIVER'S PASS RULE, the instrument's `read_first_pass` and the driver's `read_attribution_tokens` and `pass_commit`: a `Pass:` trailer replaces the subject, so a commit whose subject names X and whose trailer names Y is Y's pass and no pass of X, deliberately not the union `routed_commits.py` attributes by (TOOL-dTrueNorth-16). Its revisions come from `design_lib.read_spec_revisions`, the one reader of their texts; the carries join reads `design_lib.read_carried_tallies`, the count of each spec's revisions and of those carrying each clause, stored in the history verdict store's `carried-clauses` leg and extended by the revisions made since, over the same pathspec (TOOL-dLightToll-1). `routed_commits.py` hosts it at the commit and at the close. Its own CLI takes `--policy`, `report` by default or `refuse`, and `--approval`, `author-recorded` by default or `by-risk`, which also refuses an approver below the record's risk class, then `--range`, `--fixture [--plant <case>]`, `--host routed-commits` and `--selftest`. Exit 0 green or `report`, 1 a finding under `refuse`, 2 nothing measured, each cause on its own: a partial `DESIGN_*` key set, a pin naming no commit, or a readable pin with no chain-build spec. Its states are the key rule's: the `DESIGN_*` keys are gov's, declared blank in the kit's example conf, which is off, so in an adopter they are blank and the join is off, one line. THE CUTOFF BUILDS (TOOL-dFreeFlow-2): with `DEVIATION_BUILDS_CUTOFF` set, every build whose tracked README front matter `opened:` is on or after it and that is no chain build joins the population under the first-pass revision arm alone, read by `read_cutoff_builds` through `gen_build_index.parse_front_matter`; each such member carries `scope: cutoff`, the summary line counts `cutoff builds <n>`, and the host folds the WHOLE half's unjoined cutoff members into its exit, so a spec revised after its unit's first pass with no record departing from that revision reds at the close. The audit-pin, ledger, hand-back, rescope and clause arms stay chain-only. A set value that is not a real ISO date, a README whose header opened and does not parse, and the key set with every `DESIGN_*` key blank are nothing measured, exit 2; the key is blank in the example conf, which is off. The plants `cutoff-unrecorded`, `cutoff-recorded` and `cutoff-before` show it. THE UNFOLDED RECORD (TOOL-dFreeFlow-14): `read_unfolded_records` reads each `spec-to-code` record departing from `<unit>@rev-<N>` whose unit is specced in a cutoff build, from the `cutoff_specs` the population returns, and the host prints one `FAILED` line naming it, `is not folded into its spec`, and folds the count into its exit wherever the spec's header rev is `N` or lower, so a pass's records the fold order never reached red at the close; it does not check that a fold rewrote the sections a record names. The plant `cutoff-unfolded` shows it, its host exiting 1 while `cutoff-recorded`'s stays 0; `cutoff-stale`, a README whose header opens and does not parse, is nothing measured, exit 2, and `cutoff-nofm`, a README with no front matter, is no member. THE FROZEN SPEC AT THE COMMIT (TOOL-dEarlyVerdict-2): `--staged`, which the `pre-commit` hook runs when a staged name lies under a build's `spec/` folder or HEAD's own change names one, asks the cutoff arm's question of the index the hook was handed and refuses the commit, exit 1, where a spec CLOSED or WONTDO at its base is changed materially with its header revision unmoved, in a cutoff build that is no chain build, and no record of the push's own population, `read_records` with the `read_record_address` reader, joins `<unit>@rev-<N>` by `derive_joins`, N the base's revision; the base is HEAD for a spec the index modifies and HEAD's first parent for one HEAD's own change modified, read by `routed_commits.read_head_change`, since no hook is told an amend, so a message-only `git commit --amend` of an unrecorded frozen edit is refused (TOOL-dEarlyVerdict-10). The remedy is the rev bump with its revision-log line, or the record. Exit 2 is nothing measured, which the hook prints and lets through. It reads one `diff --cached`, HEAD's change, one blob batch, and for a frozen spec moved materially the strip, the key rule, one README and the tracked record population, read from the default index and the records' working copies, and binds no slug grammar, whose policy reads are past the commit's cost rule. A frozen spec with no pass commit is refused there where the push is silent; a chain build, a build opened before the cutoff and a moved header with no record are not refused at the commit. It does not see a departure in code that moves no spec, whether a record's `Risk` class is honest, or whether a README's `opened:` is true. |
| `asbuilt_view.py` | the as-built view (TOOL-dTrueNorth-6), the product successor of the bootstrap instrument `asbuilt.py`: `DESIGN_VIEW` rendered from `DESIGN_RECORD`'s `[chain]` at `DESIGN_BASELINE`, read through `design_lib.py`, with each `deviation_join.py` record's `amends` or `supersedes` row from its `**Follow-through:**` applied and each changed clause citing the record; it renders byte for byte what the instrument renders, head included, until the report-switch step. Its host is `gen_build_index.py`: `--write` writes the view BEFORE every other artifact, so the coverage regions read the view just written and one `--write` is a fixed point, and `--check` lists its drift, a hand edit named at its first differing line, under `build-index DRIFT`, exiting 1, and nothing `--write` cannot cure; `--check-asbuilt`, hygiene check 30's delegate, prints a deviation with no row, the head rule's findings, a pipe in an `**After:**`, a pinned hash the clause does not carry, a moved `Baseline:` line and a view `git check-attr merge` does not answer `merge: ours` for (TOOL-dTrueNorth-26 S16) under an `as-built VERDICT` block, exiting 1 (TOOL-dTrueNorth-16). The head's two names, its `**Serves:**` id and its instrument's file, are read from `DESIGN_VIEW`'s dated record name, `<date>-build-<unit id>-as-built.md`, by `derive_head_names`, never from the design record, and a view not so named is refused at render (TOOL-dTrueNorth-27 S7). Its own CLI takes `--write` or `--check` with `--out`, `--fixture [--plant <case>]` and `--selftest`; the fixture writes its own design through `design_lib.write_design_fixture`, so it reads nothing of the tree's. Exit 0 green, 1 a finding, 2 when the key rule refuses, the pin's design record cannot be read or `DESIGN_VIEW` is not named as a dated record. Its states are the key rule's, `design_lib.read_design_keys`: the `DESIGN_*` keys are gov's, declared blank in the kit's example conf, which is off, so in an adopter they are blank and the view is off, the generator and its host each printing one `as-built view: off` line and reading nothing; a partial set is a refusal naming each blank key. The rule that keeps it true (TOOL-dTrueNorth-8, widened by TOOL-dTrueNorth-17): the view's inputs are `DESIGN_RECORD` at `DESIGN_BASELINE`, every TRACKED record the glob `*/build/*-deviation-*.md` matches (TOOL-dTrueNorth-26 S7), and the render's code, which renders and compares it — `asbuilt_view.py`, `design_lib.py`, `deviation_join.py` and the host calls in `gen_build_index.py` — so a commit that changes any view input, a record matching the glob added, edited, moved or taken out, a `DESIGN_*` key changed, or the render's code changed (TOOL-dTrueNorth-20 S38), re-renders `DESIGN_VIEW` in that same commit through `gen_build_index.py --write`, its one writer, and no byte of the view is edited by hand; check 9 holds it at the commit, a staged record and a staged path under this kit's directory each being a build-index input, so `--check --staged` renders rather than skips and lists a stale view under `build-index DRIFT`. The transition's owner (TOOL-dTrueNorth-17): when the records and the render's code land in two passes at one order, as TOOL-dTrueNorth-4's records and TOOL-dTrueNorth-6's render did at order 3, the second order-3 pass to land runs `gen_build_index.py --write`, stages `DESIGN_VIEW` in its own commit, and was dispatched with `DESIGN_VIEW` among its `--dispatch --writes` paths; since TOOL-dTrueNorth-16 the view is a declared generated output of `asbuilt_view.py` and the generator, so a pass re-rendering it stages it without declaring it, and declaring it beside either generator is the pairing `--dispatch` refuses. The head rule beside it (TOOL-dTrueNorth-18), `resolve_clause_rows`: a clause's set is the records whose `**Follow-through:**` row names it; when every `**After:**` in the set agrees, the later file by path cites it, as the instrument's ordering does, so the view keeps its bytes, and when they differ the head supplies the row's text and citation whatever its path, the one member no other member names in `**Supersedes:**`, the optional record field `deviation_join.py`'s `read_record` reads as one record's stem and names malformed otherwise; a set left with two or more unsuperseded members, or none, is an `unordered amends of <clause>` finding naming every member, and a `**Supersedes:**` naming a record outside its clause's set is a finding naming both, each under the `as-built VERDICT` block and each rendering the clause's row from the baseline, so neither path order nor a commit date decides. |
| `build_records.py` | the typed build-folder record factory: the record kinds' grammar and readers, the stand-in `new <kind>` doors, `read`, `join red-fix`, and `fold <record>...`, which folds `spec-revised` editorial or additive deviation records into their spec as a header rev bump and one revision-log entry with no agent, exit 1 with `the spec writer folds it` for any other record (TOOL-dQuickFold-1). It acts on the unit the record's file name names, and routes a record departing from any other unit, another build's unit, a build slug or a clause to the spec writer, after its already-folded check; it keeps each line's own ending; and each exit-2 reason is one row of `FOLD_REFUSALS`, which the `fold` plant stages and cross-checks against the verb (TOOL-dQuickFold-5). `--fixture --plant <case>` runs its plants; `fold` prints `PASS fold refusals`, and `PASS fold replay` or, where the replay's blobs are absent, `SKIP fold replay` and no replay PASS line. |
| `shape_run.py` | the `review-shape` line's one grammar, `SHAPE_RE`, and the shape-run kind's conformance (TOOL-dTotalRecall-11): `--parse-line <line>` prints its fields as `key=value` lines, exit 2 naming the first field that does not match; `--parse-file <path>` parses every non-empty line, `<n> parsed · <m> refused`; `--check`, the `shape-run records (each record equals its review line)` leg, compares every tracked shape-run record with the line of the review record its `Caused-by` names, exit 1 naming the record, the field and both values, and prints `unarmed` with no record; `--fixture --plant <case>` runs that check over one planted case in a scratch repository, one per red branch and a green one. `gov_record.py new shape-run --review <path>` is the kind's door. |
| `record_find.py` | `record find`, `record show` and the per-item read budget over the one tag index (TOOL-dTotalRecall-9), the verbs `find`, `show` and `budget` of `gov_record.py`; the fusion `query.py` imports; `--fixture --plant <case>` runs its plants. |
| `record_causes.py` | every record names its cause (TOOL-dTotalRecall-19): `--check`, gov's `record causes (causes and orphans over the legacy population)` leg, reds a record outside the `causes` slice of the `record-kinds-legacy` population with no resolving `Caused-by`, whose `Made-by` names an act with no binding, or that no root reaches, names each native cause not judged in this clone and counts them, and prints `unarmed` where no population is registered; `--measure` prints that slice's rows, `<path> TAB <section> TAB causes TAB 1`; `--print-stand-ins` and `--print-record-keys` print the `made-by-stand-in` and `record-key` native classes' members; `--fixture --plant <case>` builds its plants under the system temp directory. |
| `research_returns.py` | the research-return kind (TOOL-dLinkedLibrary-13): a return declares `kind: research-return` in its own paragraph below its Serves header run, read by `tree_lib.read_declared_kind`. `read_research_returns` is the selector `library_views.py`'s research view calls; `--check`, which `gen_build_index.py --check` also runs and prints as `build-index VERDICT — research-return`, reds a kind line on a record not bound `research`, `research-return` on an instruments record, a kind no `record-kinds.toml` row names and, under `RESEARCH_RETURN_CUTOFF`, an unmarked research-named record dated on or after it or an unmarked return before it, `not backfilled`; `--backfill` writes the line on every unmarked return; `--population <rev> [--missing]` prints the ported `research_count.py` predicate's count at a revision and the returns still unmarked; `--fixture [--plant <case>]` builds its cases under the system temp directory, each run by `gen_build_index.py --selftest`. |
| `library_views.py` | the library views (TOOL-dLinkedLibrary-6): `VIEWS` holds one entry per view, its file under `<MEMORY_ROOT>/views/`, its renderer and whether an empty render is red; the policy list key `memory.library-views`, read at HEAD, names the views a tree renders, empty turning them off with one line and an unknown name refused by both verbs. `gen_build_index.py` renders them beside the as-built view: `--write` writes each view whose bytes moved and `--check` lists a stale one under DRIFT, and prints an empty red view or a tracked file under `views/` no armed view renders under `build-index VERDICT — library view`, which `--write` leaves in place. The research view, `views/research.md`, is every research return by build, date and question. The holds-now view, `views/holds-now.md` (TOOL-dLinkedLibrary-5), is the live decision log after supersession: `id_grammar.py`'s `extract_records` rows, `derive_supersession_map` over the edges `extract_supersessions` reads in the log, its rotated archives and every spec the index lists, one table per `## ` heading of holding rows with a link to each row's build README where git tracks one, else the bare slug, its `decides` targets from `row_grammar.derive_decision_rows` and the ids narrowing it, then `## Superseded`; empty is red. The reuse view, `views/reuse.md`, is the entries `reuse_entries.read_reuse_entries` returns, accepted features and conventions by tag and the proposals awaiting the owner, a rejected entry left out; empty prints `No reuse entry yet.` and no finding. Every `VIEWS` row's file must sit under `<MEMORY_ROOT>/views/`, refused by name before any render, so no library view writes a build README. `--fixture [--plant <case>]` builds its cases under the system temp directory, each run by `gen_build_index.py --selftest`. |
| `reuse_entries.py` | the reuse entries (TOOL-dLinkedLibrary-1): a part `<MEMORY_ROOT>/map/features/<feature>.reuse.toml` or `<feature>.<n>.reuse.toml` beside its dossier `<feature>.md`, a feature holding several parts keyed to it by the stem before the first dot, `<n>` a positive integer with no leading zero (TOOL-dLinkedLibrary-38), or `map/conventions/<name>.reuse.toml`, holds one level-3 `[[unit]]` row whose `text` opens `MUST` and its `[unit.reuse]` table of six facts (`tag`, `needs`, `anchors`, `date`, `build`, `decision`). `read_reuse_entries` returns every entry with its state: `accepted` for a part, `proposed` or `rejected` for a proposal record. `check` grades the parts, and `gen_build_index.py --check` prints its findings under `build-index VERDICT — reuse entry`. `propose` writes the proposal record under the build through the playbook kit's `instructions_edit.py propose`, nothing under the map; `accept <proposal>` runs its apply command, which writes only with the owner's proof, after refusing, exit 2 and the record unmarked, a proposal whose `gov:feature` anchor no scanned line carries, printing `anchor not in the tree` and the anchor, unless `--anchor-absent-ok` is given (TOOL-dLinkedLibrary-64 S2, `<prefix>/memory-tree/annotations.py#derive_unanchored`); `reject <proposal> --why` marks it rejected. While the instruction layer lists no reuse part, `propose` and `accept` refuse naming that ask, exit 2, and write nothing. `owed <slug>` prints the units owing a reuse line under `reuse.propose`. `--fixture [--plant <case>]` runs its cases, each run by `gen_build_index.py --selftest`. |
| `adopt_program.py` | the adopt program `core.py adopt <verb>` runs (TOOL-dLinkedLibrary-8), each verb under `--build <slug> --unit <id>`: `census` takes `scan_practices`' read-only census of the tree at HEAD, one `census` record per practice ranked by `derive_practice_rank`, a CI job matching `CI_REFUSE_PATTERNS` `refused`; `practices` lists the unruled practices under `retrofit.practice-pending` and `--rule` writes the owner's `ruling`, refused under the build lease; `decisions` prints `--candidates`, rates two labels files with `decision_rubric.py`'s `derive_kappa`, drawing `re-dispatch` and reading `budget.py count` below `PASS_KAPPA` (exit 3), else writes the routing record through `decision_rubric.py`'s `derive_settled_rows` under `split_major=False`, a split never major, and `--ratify` lists and writes under `retrofit.decisions`, `read_decision_lifecycle` deriving `rejected`; `reconstruct` writes the reconstruct brief under `retrofit.reconstruct` and `--land` lands one dossier with its origin. `--fixture --plant <case>` runs one plant over a scratch adopter, `--selftest` every plant. |
| `decision_rubric.py` | the decision log's routing (TOOL-dLinkedLibrary-1): `CLASSES` and `RUBRIC` are the six classes, their homes and a rater's questions; `rows` prints each live row of `DECISIONS.md` as `<id>\t<text>` by the one row regex; `agree <labels-a> <labels-b>` prints Cohen's kappa (`derive_kappa`) and `pass` at 0.8 or `revise` with each split row; `redraw` draws one `re-dispatch` row on the rework budget and, once it is spent, exits 3 naming `--exhausted`; `route <labels-a> <labels-b> [--rulings <file>]`, refused unless `agree` passes, settles each row under `decisions.major`, rotates each settled non-major row whose home both raters named into `archive/DECISIONS.<date>.md` byte-identical with the rotation note and one pointer row, and writes the routing record. `--fixture [--plant <case>]` runs its cases, each run by `gen_build_index.py --selftest`. |
| `plan_streams.py` | the stream planner (TOOL-dIndexedDesign-15): `when`, `context`, `write` and `check` over a build's units, its declared orders, write sets and overlaps, and the one writer of the `stream-plan` record; `gen_build_index.py --selftest` runs its fixture. Its section is "The stream planner" below. |
| `check-verdict-epoch.sh` | the kit version DATES the engine's verdicts: across a range, the newest bump of `KIT_MEMORY_TREE_VERSION` must come at or after the newest commit moving a behaviour-bearing line of the engine or a delegate it names. It refuses, exit 2 on and off the push boundary, a delegate list its delegates' imports outgrow (TOOL-dTrueNorth-25): one python run walks every `import` and `from … import` in the scanned `.py` files with `ast`, nested ones included, follows each that names a sibling `<name>.py` of this kit, and names each sibling outside `DELEGATES` with its importer, or a scanned module that does not parse; otherwise it prints the import closure's module count before the verdict. A module loaded by computed path, through `importlib` or by a shell invocation, is no edge, and with no python one note line says the closure was not checked. |
| `check-verdict-epoch.test.sh` | its arms, over synthetic engines in throwaway repositories. |
| `check-method-carriers.sh` | every file that points at the build method is declared, and points rather than copies. Structural: a fluent paraphrase under new headings passes. |
| `check-method-carriers.test.sh` | its arms, each in a scratch repository, green control first. |
| `hygiene-parity.test.sh` | a differential harness: a before and an after copy of the engine over the same scratch corpora must print byte-identical output. It needs a before-revision, so it is kept for the next rewrite and is not a gate leg. |
| `marker-contract.test.sh` | the reader contracts no shared code can carry across a kit boundary — marker-region well-formedness and the section-8 resolution mark — proven by the readers agreeing over one case table. |
| `merge-rows.sh` | the launcher git runs as the merge driver: it resolves a python inline and execs `merge-rows.py`, so a copy-installed kit starts the driver at any prefix. |
| `build-readme-slot-limits.txt` | the hard per-slot byte ceilings for a build README's authored half. A seed: an adopter receives the rows without gov's values. |
| `build-readme-slot-highwater.txt` | the advisory high-water per slot, rewritten by `gen_build_index.py --bump` and never by hand. |
| `BUILD-METHOD.template.md` | the build method, rendered to `memory/guides/BUILD-METHOD.md`; its displaced explanation is [below](#the-build-methods-displaced-sections). |
| `ANNOTATION-STYLE.template.md` | the annotation style guide, rendered to `memory/guides/ANNOTATION-STYLE.md`. |
| `kit.toml` | this kit's descriptor for the deployer: file roles, the withheld self-tests, and the `requires_if` rows naming the playbook-render, unattended and review-harness kits. |
| `README.md` | this file. |
| `corpus_ids.py` | the id + path classifier behind checks 13-16 (13-15 waived, 16 structural) (`--report` / `--check` / `--measure` / `--print-defined-ids` / `--list-unbound` / `--selftest`): id collisions, orphan ids, dead repo-path citations with a keyed registry, and read-path accounting. Declares NO grammar and NO set it does not own — the id grammar comes from this kit's `id_grammar.py` and the append-only/index sets are asked of `check-memory-hygiene.sh` through its print modes. Every waiver is keyed per corpus; checks 13-15 are armed by the presence of `project/id-orphan-waiver.txt` (13, 14) and `project/corpus-path-unresolved.txt` (13, 15), which `--scaffold` writes neither of; check 16 is STRUCTURAL and behind none. `--list-unbound` is the `unbound-records` seed, asked of the hygiene gate's print mode of the same name. `--print-defined-ids` prints the id grammar as a POSIX ERE on its first line, then every id the corpus DEFINES, for a caller that must join cited ids against the set without spelling the grammar — the kickoff checker's `--card --append` is that caller. |
| `gotchas.py` | the bug-class catalogue behind checks 17-19 (`--check` / `--check-with-ids`, which the hygiene shell's unscoped run launches once to run `corpus_ids.py --check` and then `--check` in one interpreter over one memoized walk, each verb framed with its own exit code / `--write` / `--report` / `--for-diff <range>` / `--for-paths <path>...` / `--for-names <name>...` / `--observe <class>|--all` / `--selftest`). Anchors are DERIVED from each record's body, not authored; `--for-diff`'s stdout IS the reviewer's checklist for that diff, ranked by anchor specificity (`path`, then `directory`, then `basename`, universals first and outside the ranking) and cut at a tier boundary: whole tiers print in full while they fit `CHECKLIST_FULL_BUDGET`, 12, and every class from the first tier that does not prints as one line. No class leaves it. `--for-names` selects nothing: it prints every universal, then each class it is handed by name as `(named)`, gated or not, and refuses a name with no `kind: class` record at exit 1; the roles kit's work order fills its `### bug-classes` block from it with the classes a spec names (TOOL-dFurnishedOrders-4). A `kind: invariant` record (a `decision:` key and five sections, graded by checks 18-19, its guard resolved against `LEG_MANIFEST`) is never ranked: it closes the checklist as the `# by design — <n> invariant(s) this selection touches` block, which the review harness hands its lenses as `byDesign`. The block is read at the subject's base, `--for-diff`'s range base or `--for-paths --base <rev>`, so an invariant the subject adds, edits or takes out prints as a `NEW/CHANGED invariant` item instead and never exempts its own change. A class's gate status is DERIVED, never declared (TOOL-dLinkedLibrary-24): `gated` only where its `gate:` names a leg of `LEG_MANIFEST` and its `planted:` diff under `gotchas/planted/` is seen refused by that leg, `partly-gated` or `ungated` otherwise. `--observe <class>|--all` clones HEAD into a scratch directory, runs the leg clean and then with the plant applied, and writes the class's `observed: <refused|passed|unobservable> <plant blob8> <argv hash8> <date>` line, stale once the plant's index blob or the leg's argv moves. A gated class leaves every checklist, named on a `# <n> gated class(es) left off` header line; `--check` reds a `gate:` naming an absent leg or a plant the leg passes and counts the rest on one line, and `--report` prints the `gate status` line with each `partly-gated` class's reason, then the leg-named classes, each whose prose names a leg in a sentence saying `gated by`, `in` or `at`, and each of them read `ungated` (TOOL-dLinkedLibrary-52 S30). `--check` also reds a leg's `class.<name>` `tests` tag whose class is absent or gated by another leg (S31), and `--leg-names` prints `LEG_MANIFEST`'s leg names, exit 3 with the key blank. |
| `check-arms.py` | the harness meta-gate: every `fail` BRANCH is armed by a positive assertion naming its own failure text, or pinned in a shrink-only list. Keyed on the call site, pinned in both directions, and excluded from its own scan. Arms are read from the gate's `<stem>.test.sh` and an optional `<stem>.local.test.sh`; pins from `<MEMORY_ROOT>/project/unarmed-branches.txt` and a sidecar `unarmed-branches.txt` beside the gate, and `--report` names the file that armed or pinned each branch. Floored per gate by `ARMS_FLOORS`, which is REFUSED blank while any gate is discovered; `--emit-floors` prints the measured line. Its helpers come from `tree_lib.py`, the one module the kit's engines share, so no engine imports a sibling engine. With `ARMS_REFUSALS="graded"` a SECOND signature grades every refusal site that is not a fail call, an `exit 1` or `status=1` in a tracked `*.sh` outside the memory root, armed by its sibling suite or pinned with a five-field row whose reason the gate prints; blank, it prints one OFF line counting what it skips. Ships blank. |
| `kit-dogfood-parity.test.sh` | the two docs this kit SHIPS must equal the two an adopting repo RUNS ON, modulo the tool-root install prefix (`--check` / `--render`). |
| `adopt-memory-tree.sh` | `--scaffold` an empty tree that passes once its conf declares the keys the gate reads from the config (new projects). `--render` re-renders the four rendered documents in a tree that already carries the adoption marker, and writes nothing else — the mode `[[regenerate]]` names, and the only one that refreshes them after adoption. It REFUSES on a tree with no marker, and on a kit directory missing any of the four templates, rather than replacing your committed rule set with a placeholder. `--arm-routing` appends `ROUTED_PATHS` and `ROUTED_COMMIT_CUTOFF` to an existing conf assigning neither, and writes nothing otherwise (TOOL-aRoutedQuill-5). |
| `HYGIENE.template.md` | the rule set, copied to `memory/HYGIENE.md` at scaffold time. |
| `SPEC-TEMPLATE.template.md` | the canonical spec/design-pass format, copied to `memory/TEMPLATE-SPEC.md` at scaffold time; check 12 enforces it once `SPEC_FORMAT_CUTOFF` is set. |
| `merge-rows.py` | the row-keyed three-way merge driver for the authored indexes (`DECISIONS.md`, `backlog/*.md`, and each build's `BACKLOG.md` under `builds`). TWO PLANES: one stateless predicate (`^\s*[-*]\s`) splits every line into ROW or STRUCTURE, structure is merged positionally by `git merge-file`, and only the row set is key-merged here. The two recombine through a SKELETON — each input projected to a line list where every row becomes a token (its id when the grammar keys it, else a digest of its text with the terminator and trailing whitespace dropped and LEADING whitespace kept, because indentation is nesting and nesting is content) and every other line passes through byte for byte — so placement comes from git's own diff rather than from a splice this driver computes. A conflict region that is entirely tokens on both sides resolves by concatenation, because both sides sit between the same context lines, so section membership is not in dispute and only sibling order is; ANY disputed structure line is always a conflict. Five postconditions run over the WRITTEN BYTES on every verdict: no row line or leading id written more often than any one input carried it, no row under a heading no input filed it under, per-key CONSERVATION (not uniqueness — a file may legitimately carry the same row line twice), and structure identity against the merged skeleton. The anchor grammar is IMPORTED from this kit's own `id_grammar.py` (`grammar_for` / `anchor_at`), never vendored, and there is no degraded mode when it cannot be read: any failure becomes a conflict rather than a silent take-ours. Wiring is two facts in two places and the driver command carries the install prefix — see [Wire the row-keyed merge driver](#wire-the-row-keyed-merge-driver); do not hand-type it. NOT scaffolded by `adopt-memory-tree.sh` — wiring a merge driver is a per-node git config, not a file the scaffolder can write. The kit ships its own launcher, `merge-rows.sh`, carrying the python resolver inline, so a copy-installed kit at any prefix can start the driver. |
| `merge-rows.test.sh` | the driver's replay fixtures, built on ONE bar: **never worse than `git merge-file` on the identical three blobs**. Every case runs a live control and the comparison is arithmetic — losing a line git keeps, or writing a row more often than git does, fails the suite by name. Conflicting where git resolves correctly is acceptable and is COUNTED by name against a shrink-only constant, currently 2 — a row one side moved and the other deleted, in both directions, the one shape where the row plane and the skeleton disagree about intent. On top of that bar: id-set equality against a grammar-independent oracle, the audit line reconciled against the written file at BOTH exit codes, all seven newline sites, the three fail-closed grammar failures, an end-to-end two-branch `git merge` through the real attribute + config, and five sabotage arms that prove each postcondition is the sole net for a defect class. Every case runs a control — two of twenty-eight groups did before — but the arithmetic comparison can only bind where the control EXITS 0, which is 16 of 40 cases and is FLOORED so a fixture edit cannot quietly drop one. Stating that precisely is the point: a suite that reads stronger than it is, is how this driver twice signed off on rc-0 corruption. |
| `check-memory-hygiene.test.sh` | fixture self-test for check 12 (red + green classes in a scratch repo). |

**`gotchas.py --for-diff` takes a COMMITTED range, so it runs after the commit, not before it.**
Staged-but-uncommitted work is not in `HEAD`, so the pre-commit spelling `<pass-base>..HEAD`
resolves to an empty range and prints "touches no file" — which reads as a clean checklist and is
not one. Its stdout IS the checklist and it exits 0 whenever it prints one — finish it, do not read
its status. A range git cannot resolve, or one opening `-` that git would read as an option, is
refused with a `HYGIENE gotchas:` line at exit 1. It serves a commit already made, such as the whole
range a closing review reads. Before a commit the path form serves: `--for-paths --base HEAD <file>...`
over the files the commit writes, which M6 orders before a pass commit, so a class already violated is
fixed in that commit. The range form's by-design block is read at the commit the range diffs from, the left side of
`A..B` or the merge base of `A...B`, which a header line names: an invariant the range adds, edits or
takes out prints as a `NEW/CHANGED invariant` item rather than as an exemption. Moved here from the build method's M6 by
TOOL-dDerivedDocket-20, because it is prose about this tool rather than a rule of the method; the method's
M8 names the command, over the whole build's range, and no pass runs it over its own commit.

## Configure

Copy `.memory-tree.conf.example` to your repo root as `.memory-tree.conf` and edit:
- `MEMORY_ROOT` — the tree's root folder (default `memory`).
- `DISCIPLINES` — your development streams (add one only when content exists — no empty folders).
- `FAMILIES` — `discipline:FAMILY` pairs; FAMILY is the id-family prefix and the required build-folder FAMILY.
- `TOMBSTONE_ROOTS` — set to the old tree you migrated FROM (e.g. `docs`) so it can't resurrect; blank otherwise.
- `SPEC_FORMAT_CUTOFF` — the date you adopt the kit; specs dated ≥ it must follow `TEMPLATE-SPEC.md` (check 12). Blank disables the check; older specs are grandfathered by filename date either way.
- `SPEC10_EVIDENCE_CUTOFF` — a Tier-2 spec dated ≥ it must RECORD its reuse audit in §10: the recall terms used, AND the probe result (a reuse scout record citation, `<date>-build-<id>-reuse-scout-<x>.md`, an explicit "no existing seam fits", or a named `reuse-first` waiver; the retired lookup's citation counts only on a spec dated before the commit that deleted it, a cutoff derived from history, and a shallow clone announces that it skipped the cutoff). Blank disables it. Without it check 12 grades §10 on presence and non-emptiness alone, so `N/A — none` is a passing reuse audit and BUILD-METHOD M7's regrounding step 5 has no terms to re-run — measured on this kit's own corpus, a majority of specs recorded none. **Set it strictly ahead of every dated spec on every LIVE BRANCH, not just your own**: a cutoff on today's date reds this leg on the default branch for every in-flight branch carrying a spec dated today. What it does NOT check is whether either fact is true; `SPEC10_PROBE_CUTOFF` below joins the probe half to its record, and whether the recall ran needs something watching it.
- `SPEC10_PROBE_CUTOFF` — inside the arm above, a Tier-2 spec dated ≥ it holds one `**Outcome:**` line in §10 naming `seam`, `no existing seam fits` or `reuse-first` and the record behind it, and check 12 runs `design_lib.py --reuse <cutoff> <spec>...` over it: the record is a `seams` scout record of the spec's build serving its unit, a `seam` has a match, `no existing seam fits` has no MUST and names each SHOULD as a rejected candidate, and each `### Alternatives rejected` bullet names the test it lost to and tracked evidence. Blank disables it; a set value that is no calendar date refuses the run. Set it strictly ahead of every dated spec, as above. What it does NOT check is that the scout searched well, that the evidence shows what the bullet says, or which unit a match of a shared record belongs to.
- `SPEC_FORK_RECORD_CUTOFF` — each F-item of a spec dated ≥ it that a mark resolves has a `fork` record file, and check 12 runs `design_lib.py --decompose` over every build, "The feature level" below. It is not `FORK_RECORD_CUTOFF`, which grades the record in the span. Blank disables both joins; set it strictly ahead of every dated spec, and only where the policy kit is installed, since the join reads `design.forks` through it.
- `READINESS_ROWS` — the §5 production-readiness row LABELS, in skeleton order, `|`-separated. This
  is the ONLY literal row set: the spec template renders it through `{{READINESS_ROWS}}` and no
  script carries a default copy. **IT IS YOURS TO CHANGE** — edit that one string and re-render, and
  nothing requires reading the checker. The example ships ten; this kit's own repo declares eight,
  having dropped `a11y` and `i18n` because it ships no user interface. Keep it on ONE line.
- `READINESS_ROWS_CUTOFF` — the date from which a Tier-2 spec dated ≥ it must carry every declared
  row in its §5 body (check 12). Blank disables it. An armed cutoff with an empty `READINESS_ROWS`
  is a REFUSAL rather than a silent pass, because that combination grades no row at all.
- `ROUTED_PATHS` and `ROUTED_COMMIT_CUTOFF` — the product paths the write gate and the ownership leg
  guard, and the date that leg grades from. You do not copy them from the example: `--scaffold`
  appends both to the conf it seeds, and `--arm-routing` appends both to an existing conf, the
  candidate derived from your tracked top-level directories less dot-directories and the memory
  root. Neither mode rewrites a key already assigned, a blank one included. Confirm or edit the
  candidate before you commit; a directory holding only gov's installed kits stays in it unless you
  drop it there. `govkit update` runs `--arm-routing` as a `[[regenerate]]` step, and declines it,
  as every regenerate step, when GOVKIT_RERENDER=0 is exported.

Disciplines are yours to name. A SWEBOK v4 mapping is a reasonable default lens (Software Architecture,
Construction, Testing, Security, Operations, …), but product streams (as adopter ic uses) work equally well —
put the KA tag in each discipline's `README.md`, not in the folder name.

## Adopt — new project (scaffold)

```bash
cp <kit>/.memory-tree.conf.example .memory-tree.conf   # then edit
bash <prefix>/memory-tree/adopt-memory-tree.sh --scaffold             # creates memory/ + project/ + backlog shards + the generated index
bash <prefix>/memory-tree/check-memory-hygiene.sh ; echo $?           # expect 0
git add memory/ .memory-tree.conf && git commit
```

## Adopt — existing tree (migrate)

Migrating an existing docs/notes tree is a ONE-TIME landing, done in your repo (the re-file map is
project-specific data, so it is not a generic script). Adopter ic's reorg is the worked reference; the
pattern:
1. Write a table-driven mover that `git mv`s the whole tree to `MEMORY_ROOT`, then re-files per-feature
   material into `builds/YYYY-MM-DD-<FAMILY>-<slug>/`, with a census-drift guard that hard-fails any
   unmapped path.
2. Rewrite every in-tree + out-of-tree reference (masking false-positives like URLs and unrelated paths).
3. Emit `legacy-files.txt` (migrated recordings keep historical names) + `curation-debt.txt` (the fat
   legacy indexes) so the caps/naming checks pass on day one and tighten later (Phase-3 curation).
4. Set `TOMBSTONE_ROOTS` to the old root; run this gate; land atomically.
   During the transition you can keep the old gate green by running the kit only after the flip — or make
   the gate dual-mode (old checks until the flip, `memory/` checks after).

## Wire the gate (all three)

- **CI:** a job running `bash <prefix>/memory-tree/check-memory-hygiene.sh` (no args = full check, includes TREE drift).
- **Local gate runner:** add it as a concurrent leg (cheap, parallel with your test/typecheck legs).
- **pre-commit hook:** BEFORE any linked-worktree early-exit, guarded so a hook-proof in a scripts-less repo
  stays green:
  ```sh
  top=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
  if [ -f "$top/<prefix>/memory-tree/check-memory-hygiene.sh" ] &&
     git diff --cached --name-only --diff-filter=ACMR -- 'memory/**' | grep -q .; then
    bash "$top/<prefix>/memory-tree/check-memory-hygiene.sh" --staged || exit 1
  elif [ -f "$top/<prefix>/memory-tree/build_records.py" ]; then
    # no memory path staged: the red-fix join alone, so a commit on top of an unrecorded fix is refused
    python "$top/<prefix>/memory-tree/build_records.py" join red-fix --staged || exit 1
  fi
  ```

## Wire the row-keyed merge driver

TWO facts, wired in two different places. The attribute is COMMITTED, so it lands once for every node:

```gitattributes
memory/DECISIONS.md merge=rows
memory/backlog/*.md merge=rows
memory/builds/*/BACKLOG.md merge=rows
```

The third line covers the per-build ask files, which every build that files or disposes an ask
appends to once `BACKLOG_MODE` is `builds`; under `shards` no such file exists and the line matches
nothing. **The `memory/backlog/*.md merge=rows` line stays after the switch**, although those paths
are then generated views nobody edits: the driver's view-against-shard refusal is what stops a
pre-switch branch's shard edits from line-merging into a view, and git asks the driver only for a
path whose attribute names it, so without that line git's own text merge completes the merge with
nothing refusing it.

**A baseline ledger merges through the same driver** (TOOL-dWitnessedBar-13). A ledger is the file
the baseline ledger factory, this kit's `legacy_ledger.py`, keeps for one population a check
tolerates: a header rendered from the population's `[[ledger]]` registration, then one TAB-separated
row per key, `<key fields> TAB <count> TAB <sha> TAB <disposition>`. Its home is declared rather
than path-shaped, so the driver's ledger class recognises it by that header on all three sides and
never by `%P`; headers that disagree are a whole-file conflict. Over a ledger every line that is
neither blank nor `#` is a row, keyed by the header's key fields, every postcondition reads that row
plane, and the audit line's census field reads `ledger-keyed`. A key one side drained and the other
left alone is removed. A key both sides changed, or both added, differently merges by the reconcile
rule `RECONCILE_RULES` in `merge-rows.py` maps the header's direction to (TOOL-dSummedRow-1). `sum`,
for `shrink-only` and `declared-set`, writes `%A + %B - %O` into the fields of the side that moved
the way the net change did, writes no row at zero, and conflicts on a net change of zero, a negative
sum or a key absent from `%O`. `lower`, for `ceiling`, keeps the lower cap with its sha and
disposition and conflicts where either side raised it or the counts tie. `conflict`, for
`append-only`, conflicts. A direction the table lacks fails the merge closed as a whole-file
conflict, and the audit line counts the keys a rule settled as `<n> reconciled by <rule>`, `none` off
the ledger plane. A sum is exact only where the two sides' changes are disjoint; the ledger's own leg
reds a wrong one at the bar. A ledger's
attribute is one line beside the ones above, `<home> merge=rows`, which the unit that converts a
population into a ledger adds; no second driver and no second `git config` line exist.

The driver COMMAND is git config, so it is per node — and both of its path arguments carry the
install prefix, so there is no single literal that starts in both layouts. Do not hand-type it; this
one spelling is correct in both, because the runbook installs `check-wiring.sh` at `<root>/<prefix>/`
either way:

```bash
bash <prefix>/check-wiring.sh --fix  # resolves both prefixes, then sets ONE string
```

`check-wiring.sh` probes for `merge-rows.sh` and `merge-rows.py` at each prefix and sets the one
command below, with `<prefix>/` read as the prefix it found, and as nothing for a kit copy-installed
at the repo root. It is quoted here so you can VERIFY what it set — not so you can retype it:

- `bash <prefix>/memory-tree/merge-rows.sh %O %A %B %P`

A command that MIXES the two prefixes names a driver that exists in neither layout, and that failure
is not loud. Git prints `CONFLICT (content)`, but a driver that never starts never writes `%A`, so
the path is left holding OURS-ONLY content with ZERO conflict markers and status `UU`: an author who
sees "conflict", opens a marker-free file and `git add`s it has silently dropped every incoming row.
Measured — that is what the previously published mixed-prefix literal did. Two guards keep this
section honest rather than merely correct today: `check-wiring.sh` RUNS the configured command on a
scratch three-way before it reports `ok`, and `check-wiring.test.sh` DERIVES both spellings above by
running `--fix` in a fixture of each layout, so a stray third spelling in this file reds the bar.

**The wholly GENERATED views take one side instead.** A merge touching them on both sides is never
reconciled by hand: it keeps the current side, and check 9 or check 17 reds the stale result until
`gen_build_index.py --write` or `gotchas.py --write` re-renders it. The debt file of the routed-commits leg
is one of them: `routed_commits.py --debt-write` writes it from the landed copy, whichever side a merge kept:

```gitattributes
memory/LIVE.md merge=ours
memory/ledger/*.md merge=ours
memory/gotchas/INDEX.md merge=ours
memory/project/routed-debt.txt merge=ours
```

git ships `ours` as a merge STRATEGY, not a driver, so the attribute needs one per-node config line,
`git config merge.ours.driver true`. Unset, git silently falls back to the text merge and conflicts.
`check-wiring.sh` reports the unset driver `UNWIRED`, sets it under `--fix` and `--session`, and never
overwrites a value already set.

## The ratchet pack — a population grows only through a widen record

`ratchet.py` (TOOL-dWitnessedBar-14) grades every population a `[[ledger]]` table registers, one leg
per row of retrofit's `[ratchet]` table, each reading through `legacy_ledger.py` and none counting on
its own:

| Leg | Verb | Refuses |
|---|---|---|
| `ratchet (never gains)` | `never-gains` | a key gained, a count raised or a ceiling exceeded against the compare base, an append-only base row edited or removed, and a `widened:` row `retrofit.widen` does not admit |
| `ratchet (both ways)` | `both-ways` | for each registration whose `leg` names it, a measured key with no row or a row its seed no longer finds; one naming another leg prints `graded by <leg>` |
| `ratchet (unarmed)` | `unarmed` | a `seed = []` registration, or a home recording a failed seed, whose home still holds rows |
| `ratchet (populated)` | `populated` | an armed home holding no row, unless a seen-red line names the registration's leg, read through `seen_red.py`'s `read_seen_red_records`: it prints `admitted · seen red at <red sha8> in <record>`, and a line the reader refuses exits 2 (TOOL-dWitnessedBar-7 S10) |
| `ratchet (seed laundering)` | `seed-laundering` | a base row re-dated or its disposition rewritten, or removed while its seed still measures it |
| `ratchet (rename)` | `rename` | a `git mv` of a file holding `site` rows left keyed on the old path |
| `ratchet (keys, not a scalar)` | `keys-not-scalar` | a `*_PIN` key a root `.<name>.conf` in the working tree, ignored ones excluded, assigns that `conf-scalar-pins` does not hold |
| `ratchet (key shape)` | `key-shape` | a key field holding a number where its kind holds a label |
| `ratchet selftest` | `--fixture` | every plant of `--fixture --plant <case>`, `untouched quiet` and `merge` among them |

With no compare base a base leg prints `unresolved` and reds. A population the base holds nowhere,
neither its home nor its header at another path, prints `new at <sha12>` with its row count. A leg
with nothing to grade prints one `unarmed · <leg> · <why>` line and exits 0, which the runner shows
as passed: read `unarmed` in the leg's output or in `ratchet.py --list`, which also prints the touch
join `unarmed · build.scope (dScopedBuild)`. `keys-not-scalar` is the exception: an absent, unarmed
or unregistered `conf-scalar-pins` exits 1 printing `unarmed conf-scalar-pins` and the seed command
(TOOL-dWitnessedBar-46 S3), because it is the leg an adopter receives.

**What an adopter receives** (TOOL-dWitnessedBar-46). A leg ships when every input it reads at an
adopter ships with the kit or is seeded there:

| Leg | Reads at an adopter | Ships |
|---|---|---|
| `ratchet (keys, not a scalar)` | the adopter's root confs in the working tree, ignored ones excluded, and its seeded `conf-scalar-pins` | yes |
| `ratchet selftest` | its own scratch repositories | yes, held as a kit self-test |
| `ratchet (never gains)` | every registered population and the base remote; `retrofit.widen` | no, `[[exempt_leg]]` |
| `ratchet (both ways)` | every registration's seed run at HEAD | no |
| `ratchet (unarmed)` | every registered home | no |
| `ratchet (populated)` | every population and the seen-red records | no |
| `ratchet (seed laundering)` | every population at the base | no |
| `ratchet (rename)` | the base range | no |
| `ratchet (key shape)` | every population | no |

The seven gov-only legs are `[[exempt_leg]]` rows of govkit's registry, tagged `leg.gov.<slug>`. The
adopter seeds `conf-scalar-pins` from its own confs with `legacy_ledger.py seed --population
conf-scalar-pins`, at the end of `adopt-memory-tree.sh --scaffold` and through `--seed-pins`, which a
`[[regenerate]]` row runs at every `govkit update` unless GOVKIT_RERENDER=0 is exported; a home already
armed is left as it is. The seed is the registration's own argv, `ratchet.py keys-not-scalar --measure`
in the memory-tree kit, run at
the repository root, so an adopter whose kits sit under another prefix, or where `python` does not
resolve, reads `unarmed conf-scalar-pins` until that argv resolves there.

**The pins and cutoffs it grades** (TOOL-dWitnessedBar-17). The seven count pins once set in the confs
are keyed populations: `ORPHAN_ID_PIN` and `DEAD_PATH_PIN` fold into `id-orphan-waiver` and
`corpus-path-unresolved`; `ROW_DUPLICATE_PIN`, `RECORD_UNBOUND_PIN` and `DOSSIER_DECISIONS_EMPTY_PIN`
are `row-duplicates`, `unbound-records` and `dossier-decisions-empty`, seeded by `row_grammar.py
--list-duplicates`, `corpus_ids.py --list-unbound` and the codebase-map kit's `map_diff.py
--list-empty-decisions`; `SEVERITY_UNLABELLED_PIN` and `LIVE_ROW_PIN` are `severity-unlabelled` and
`live-rows`, registered with `seed = []`. Every `*_CUTOFF` date of the root confs in the working tree, ignored ones excluded, is a row of the
`ceiling` population `date-cutoffs`, seeded by `ratchet.py measure-cutoffs` over every key ending `_CUTOFF`
that `tree_lib.parse_conf_line` reads, an indented, exported or mixed-case line included, the class
the drift-audit kit's `cutoff_keys_armed` counts (TOOL-dEarlyVerdict-10), its count the date as
eight digits and a blank one `99991231`: a date moved later reds in `both ways` as `count rose`, and
in `never gains` as `above ceiling` unless a widen record admits it. A seed argv spells its program
`{prefix}/<kit>/<file>`, which the factory resolves against the tool root above its own copy.

**A cutoff row's value is graded at commit** (TOOL-dEarlyVerdict-4). The pre-commit hook runs
`ratchet.py cutoff-dates --staged` when a staged path's last segment is `date-cutoffs.txt`. It reads
each `cutoff`-keyed registration's home from the index git hands it and refuses the commit, naming the
home, the conf, the key and the value, for a row whose value field is not eight digits naming a real
calendar day (`1`, `20260230`, `2026121` and `020261214` are refused; `20260102` and the blank
`99991231` pass), and for a row the ledger parser refuses. The field is graded as the row spells it,
not as its integer. A commit staging no such path starts no python. It does not check that the date
is its conf's date, which `both ways` grades at the bar, nor a conf's own `*_CUTOFF` value; and the
hook does not select a `cutoff` home under another file name.

**The widen route.** A raise is admitted only with its reason on record:

```bash
python <prefix>/memory-tree/ratchet.py widen <population> --key "$(printf '%s\t%s' <field> <field>)" --reason "<why>" --unit <id>
```

The key is the row's key fields joined by one TAB, as the ledger row spells them.

writes `<memory root>/builds/<build>/build/<date>-build-<id>-widen-<n>.md` (`Population`, `Keys`,
`Reason`, `Caused-by`) and the row `widened:<record stem>` at HEAD's sha. Commit the record with the
row: `never gains` admits a widened row only where that record is tracked, names the population and
the key, and gives a reason. Under `retrofit.widen = "refuse"` the door writes nothing and the leg
admits only a record the compare base already tracks; a `measured` key is measured first, so one at or below its row is
still refused as a drain and only a grown one by the policy. A widened row's count is not checked.

The count the door writes is the table's `count` kind (TOOL-dEarlyVerdict-7), an optional
`[[ledger]]` key the ratchet pack alone reads, one of `offences` (the default) and `measured`:

```toml
[[ledger]]
population = "shell-role"
# ...the existing fields...
count = "measured"
```

Under `offences` a held key's row rises by one and a new key's row is 1. Under `measured`, which
`shell-role` (code lines) and `date-cutoffs` (a date as eight digits) declare, the door runs the
population's seed once, through the seed run `ratchet (both ways)` reads its measurement by, and
writes each key's row at the count it measures. It refuses, exit 2, writing neither record nor row, when the seed fails, when
the seed measures no row for a key, when it measures a held key at or below its row (a lower count is
a drain, not a widen), and when `count` holds any other value, the refusal naming the descriptor, the
population and the value. Not checked: that the declared kind is true of the population, so a
measured offence count admits every offence its seed sees under one record; that the seed and the
population's leg measure alike. A population whose seed reads its own ledger back measures each held
key at its row, so a measured widen there always refuses: such a population declares no `count`.

## The record-kind registry — one declaration per kind (TOOL-dTotalRecall-1, -18, -25)

`<prefix>/memory-tree/record-kinds.toml` declares every kind of record the memory tree holds, and one
witness row per family of pockets outside it, one `[[record-kind]]` row each, and
`<prefix>/memory-tree/record_kinds.py` is its reader, gate, view and factory. Its columns, in order:
`name`; `tag`, `record.<name>`; `layer`, the `layer.<name>` tag of the kit whose writer writes the
kind; `home`, one glob or a list, each a tracked-path glob, `refs/gov/<glob>` or
`<git-common-dir>/<glob>`, a `fields` row's one tracked glob, the population it grades; `id-rule`,
the name grammar or `""`; `schema`, `{ form, source, fields, validator }`, `form` one of `fields`,
`header`, `rows`, `generated` or `fence`, `source` an optional `<path>:<NAME>[.<key>]...` literal another
module declares the same fields in, read by `ast` and never imported, `validator`, on a `fence` row alone
and required there, `<module>:<function>`, a `<module>.py` of this kit's directory and a function at
its top level that takes a record's text and returns its reds; `writer`, the door writing the kind,
`generator:<path>` or `hand`; `readers`, the work-order read keys a handoff fills from a record of the
kind, or `[]` beside `readers-none`, the reason no role reads it; `lifecycle`, one of `append-only`,
`current-state`, `frozen`, `generated` or `out`; `check`, the leg grading it; `purpose`, last,
`{ text, source }`, one line of at most `PURPOSE_BYTES` bytes, cited `<path>:<line>` or `owner`, or
`{ pending = "<id>" }` (TOOL-dTotalRecall-16). The four columns
`home`, `lifecycle`, `readers` (or `readers-none`) and `layer` are REQUIRED on every row, as are
`name`, `tag`, `schema`, `writer`, `check` and `purpose`; `root`, `sections`, `cardinality` and `claims` are
admitted for their owners, `claims` on a `CLAIMS_KINDS` row alone, the `log` row, with its one value
`own-slug`, which check 13 reads, and an absent `claims` meaning every anchor claims
(TOOL-dUnclaimedCitation-1, -2); and `unarmed`, set by hand on a `fields` row or a typed kind's `fence` row whose home holds no
record yet, is the reason its unarmed line gives, naming the writer that will arm it (TOOL-dTotalRecall-42):
red on an untyped `fence` row, on any other form, as an empty or non-string value, and once the row grades a
record; and `root-until`, a quoted ISO date on a `root = true` row alone, is the date from which
`record_causes.py` grades the kind's records (TOOL-dWellOiledMachine-27); and `member`,
`{ lines = [<regex>, ...], not = [<glob>, ...] }`, tells a kind whose records carry no Serves line, as a
playbook does: a file is the row's where its `home` admits the path, no `not` glob does, and each regex of
`lines`, read by Python's `re`, matches a line of the text (TOOL-dIndexedDesign-10). A tracked-path home names its records' glob: one ending in `/`, or one with no `**` segment for
which `<glob>/**` lists a tracked file, names a directory, which `:(glob)` reads as no file, and is red.
A `pending` is graded by the policy key `memory.map-purpose`: under `review`, its default, an open
ask of a tracked `BACKLOG.md`; under `ledger` `purpose-pending`, the node a row of that ledger
population, which the repository setting `ledger` registers; under `derive` `none-found`; under
`refuse` none. The view renders each `text`, or `—` for a pending.

The view's `Read by` cell names the roles whose `reads:` holds one of a row's `readers` and the loop
items whose `inputs` hold a typed record reference `<layer tag>:record-kind.<name>[@<n>]`; its
`Written by` cell the roles whose `writes:` folder covers a row's home and the items whose `returns`
is `record-kind.<name>`. Both are read afresh from the roles and loop kits, each a `requires_if` row
of this kit's `kit.toml`, on every `--check`, `--write` and `new`, so the byte compare is with a live
re-derivation; an unresolved kit, an empty role population or a definition that does not read is
`unarmed`, red under `--check`. The kind once named `journal` is `log`: `tree_lib.KIND_ALIASES` keeps
`journal` a read-only alias, bound as written and compared through `resolve_kind`, and the runlog
kit's `SERVES_ALIASES` is held to it.

| Verb | What it does |
|---|---|
| `--check` | the `record-kinds` leg: every row's columns and their grammar, its readers against the roles, its `check` leg and its `source` both ways, the factory's `TYPED_RECORD_KINDS` joined to the rows both ways, every `fields` record outside the legacy ledger carrying its fields in order, each deviation's `Follow-through: gap <key>` resolved, the view byte for byte against a fresh read of the roles and items, the common git dir's entries each matched by a witness row's home or, where none matches, read as another branch's where a local branch's committed registry adds a matching home since its merge-base with HEAD (TOOL-dOwnedPocket-1), and the runlog kit's alias literal; one `view · <kind> · read by … · written by …` line per row |
| `--write` | renders the `gen:record-kinds` region of `HYGIENE.template.md`, which `adopt-memory-tree.sh --render` carries into `<memory root>/HYGIENE.md` |
| `--template <kind>` | prints the skeleton one `fields` row defines, the layout `build_records.py` writes |
| `new <name> --tag record.<name> --writer <door> --check <leg> --home <glob> --layer <tag> --lifecycle <value> --purpose <text> (--reader <key>... \| --readers-none <reason>) (--field <Key>... \| --form fence --validator <module>:<function> \| --form generated)` | the factory: appends one conforming `fields` row, with `--form fence` a `fence` row naming its validator, or with `--form generated` a row carrying no field, which its writer's own check grades, its purpose `source = "owner"`, a typed kind's `source` the factory's `KINDS.<name>.required` and its `id-rule` the typed name, and re-renders the view, exit 2 writing nothing on a missing column or one outside its grammar, a `--field` on a `fence` or a `generated` row, a `--validator` on a `fields` or a `generated` row, or a validator that does not resolve |
| `--purpose-review [--from <path>]` | the purpose review: each registry row with no `text` and each chain registry row with no `purpose`, tried by the H1 of its file, then the `--from` record's table row naming the kind; one `derived <node> · <text> · <source>` or `none <node> · <found>` line each and one `ask <namespace> · …` draft per namespace holding a `none` node; `unarmed chain` where the playbook kit's CHAIN_REGISTRY does not resolve |
| `--purpose-review … --write [--ask <id>]` | writes each derived purpose into its node's own field, one inserted line each, and each `none` registry row's pending by `memory.map-purpose`: `--ask`'s open ask, `purpose-pending` or `none-found`; exit 2 writing nothing on a closed or unknown ask, or `ledger` with no registration |
| `--print-purpose-pending` | prints the `purpose-pending` population, `<node> TAB 1` per registry row pending on it and per chain row with no purpose, for `legacy_ledger.py seed` |
| `--seed-legacy` | prints the `record-kinds-legacy` population keyed by path, section and check, `check` each row's third key field: its `kind-schema` slice, `<path> TAB <row name> TAB kind-schema TAB 1` per record a `fields` row grades, then its `causes` slice, `record_causes.py`'s rows, `<path> TAB <section> TAB causes TAB 1`, for `legacy_ledger.py seed` (TOOL-dTotalRecall-52) |
| `--print-gap-keys` | the `gap-key` native class's members, the first cells of every tracked gap register; exit 3 where none is tracked |
| `--fixture [--plant <case>]` | builds a throwaway repository and runs `--check` there, its registry holding a typed `stream-plan` `fence` row and one well-formed plan of two streams; the `stream-unordered`, `stream-empty`, `stream-order-text`, `stream-unit-twice`, `stream-fence-missing` and `stream-validator-missing` plants each red the plan or the row; `unarmed-reason` prints the stream-plan row's key on its unarmed line, `unarmed-with-record` and `unarmed-untyped` red the key beside a plan and beside the `research` row's records, `unarmed-untyped-empty` prints an untyped row's key on its unarmed line and reds that row's home once the key is taken out, `home-slash` and `home-directory` red a directory home, and `shared-home` grades a `log` record under the research home by the `log` row alone; `--selftest` asserts every plant red and `new`'s two `fence` refusals |

A typed kind's row grades only the records its `build_records.py` name grammar matches, so a
`…-probe-design.md` its glob also matches falls to the `research` row. An untyped `fields` row grades a
record its home admits unless the record's Serves kind names another row whose home admits it too
(`derive_record_kind`), so `spec-audit` and `diff-review`, sharing one home, each grade their own; such a
record is counted `<kind> <n> graded <m> legacy <k> other-kind`, and a home every record of which is
another kind's reds nothing. A typed kind with no record yet prints `<kind>: unarmed — no record yet`,
then `; <reason>` from its row's `unarmed` key, and passes, as an untyped `fields` row does only where it
carries the key; any other empty population reds. A `fence`
row's records are graded by its validator, each red prefixed `row <kind>: <path>:` and the row counted
`<kind> fence <n> graded`; the `stream-plan` kind's, `check_stream_plan`, reds a missing or unparseable
fence, a stream with no units, a unit with no `order` or one that is no whole number the spec header's
`· order <n>` grammar reads, and a unit id in two streams, and while no plan exists its unarmed line
gives the reason its row's `unarmed` key holds. A `rows` row whose `home` and `check` are both `ledger`,
the `baseline` row, is the ledger sentinel: its homes are the `[[ledger]]` populations, each leg one must
name a leg of `gate-legs.json` or the row reds, and a home no file tracks prints `baseline: unseeded
<home>`; `ledger` anywhere else reds. The step
gate's `record-kind-schema` class holds `<kind>.<field>` per field of every row, so a removed field is
a vanished member; `journal.Serves`, which left with the rename, is named by a `[[retired]]` row of
the govkit registry. What it does not check: whether a `writer` writes its kind, a field's value, a
`header`, `rows` or `generated` row's records, which its `check` leg's owner grades, a pocket's
contents, a pocket's row another branch has not committed, a detached HEAD's rows or a
remote-tracking ref's, so that entry reds every branch until the row is committed, or which code writes
a pocket, so an entry this branch writes and another branch adds a row for reads as that branch's,
whether a `layer` tag is a row of the layer register, whether a derived purpose describes its node, and
an ask closed only by a spec header's `closes`, which reads as open.

### The record door — `gov_record.py new <kind>` (TOOL-dTotalRecall-2)

```
python <prefix>/memory-tree/gov_record.py new <kind> --build <slug> --unit <id> --title <text> [--caused-by <target>] [--name <stem>] [--field <Name>=<value>]... [--edge "<anchor> <type>=<target>[,<target>]"]... [--reconstructed-from <sha> --source <path>... | --imported-from <path>]
python <prefix>/memory-tree/gov_record.py new build-readme <slug> --asks <IDLIST>
python <prefix>/memory-tree/gov_record.py new spec <id> --tier 1|2 [--order <n>] [--base <sha>]
```

The one write door of every kind whose registry row names `gov_record.py new <kind>` its `writer`:
`deviation`, `research`, `log` and `design-record`, and the two scaffolds as kinds, `build-readme` and
`spec`, which run `gen_build_index.py`'s `--new-build` and `--new-spec` with every flag passed through. A
kind with no row, or whose row names another door, exits 2 naming it, so a factory door's kind
(`build_records.py new exception`) stays that door's. `new <kind> --help`, for a
kind whose input is a field list, names its fields in order, each closed set with its values, and one command line that passes once `<slug>` and
`<unit id>` are filled in, `<stem>` too for a kind that takes `--name` (TOOL-aStraightErrand-2); each is read from
the registry row and the kind's `build_records.KINDS` entry, whose optional `example` map gives a value for a field
with a pattern of its own. A `fields` kind is `build_records.write_new_record`:
the row's `--template` skeleton filled with each `--field`, a key the row does not name following; the
bytes parsed back by the kind's own check before anything is written (`check_typed_record` for a typed
kind, the row's field lines for any other); then the kind's home is listed, and a record whose content
key (`derive_content_key`, over the kind, a given `--name`, the build, the unit, the title, the cause, the edge
lines and the field values in schema order, so everything the caller supplies) matches
is the same write, `exists`, while a different value under a given name is refused. The build's
authority is read next, `check_mint_authority`: the build lease, classed by the loop kit's
`read_lease_class` where the unattended driver resolves, `mine` admitting and a holder or an unread lease
refusing; then the claim's `session` in this node's cache ref `refs/gov/remote/claims/<slug>`, this
session's admitting and a named other's refusing; with neither, `minted under the session rule: no claim or
lease for <slug>`, and where the claim names no session, `minted under the session rule: the claim of <slug>
names no session`. A field name outside the key grammar or given twice is refused before any other read. A typed
kind's `<n>` is `write_record`'s, a row with an empty `id-rule` takes `--name`, one path segment placed in
the row's home and refused where a typed kind's name grammar matches it, and a `<FAMILY>-<slug>-<seq>`
rule is minted by `gov-claim.sh ask` with the content key as its claimant, the family the unit's; a clone
with no remote takes the unattended driver's `derive_ask_seq`. The file is staged, never committed, and one
git will not stage is refused naming git's refusal, with nothing left written, unless another writer moved
the file since the write: that file is left as it stands, unstaged, and the refusal says so.
Exit: 0 `wrote <path> key <key>` or `exists <path> key <key>`; 2 `refused <kind>: <why>`, nothing
written; 4 `waiting offline <ref>`, a counter mint offline under `warn` or `follow-leases`.
`new shape-run --review <path>` (TOOL-dTotalRecall-11) takes no other flag: a tracked review record of a
build's `reviews/` folder, its one `review-shape` line parsed by `shape_run.py`, written as a typed
`shape-run` record of that build serving the first id of its `**Serves:**` line, `Caused-by` its stem.
Every record the door writes carries one origin, `build_records.derive_record_origin`'s, derived and never
typed (TOOL-dLinkedLibrary-8 S2): `written`; `reconstructed@<sha8> <sources>` under `--reconstructed-from
<sha> --source <path>...`, refused where the sha names no commit or a source is no file at it; or
`imported:<path>` under `--imported-from <path>`, refused where the path is untracked or under the memory
root. A typed kind carries it as a `- **Origin:**` field after its `- **Made-by:**`, an untyped kind as an
`**Origin:**` line after its header lines; `--field Origin=` is refused as `--field Made-by=` is, and the
origin stays out of the content key, as `Made-by` does. A record written before origins carries no line
and reads as unrecorded.
WHAT IT DOES NOT CHECK: whether a record's cause is reached from a root, which the causes check below
grades; whether a record written by hand in a spelling the door does not render says what a call says,
since it keys as another record.

### Finding and reading records — `gov_record.py find`, `show` and `budget` (TOOL-dTotalRecall-9)

```
python <prefix>/memory-tree/gov_record.py find [<question> --terms <words>] [--kind <k>] [--tag <t>] [--build <slug>] [--paths <glob>] [--all]
python <prefix>/memory-tree/gov_record.py show <key>[#<tag>][@<blob>]
python <prefix>/memory-tree/gov_record.py budget --role <role> <key>...
```

Three read verbs over the one tag index, held in `record_find.py` beside the door and writing nothing in
the tree. A record is keyed by its id (an id-anchored entry, a spec's defining H1 among them) or, for a
file under a build's `build`, `reviews` or `prompts` folder, by its file stem; the playbook-render kit's
`record` and `section` namespaces index them, `memory/archive/` included. `find` lists at most 40 records,
`key · kind · build · origin · bytes · path:line`, by build then key, never their content and never a superseded
one; past 40 its last line names the total and the three narrowing flags. `--all` prints every
match and no total line, for a program that reads a whole population; beside a question, which ranks only its
nearest 200, it is refused (TOOL-dWellOiledMachine-1004). The origin is the stored one
`tree_lib.read_header_origin` reads from the record's file, or `unrecorded` where its head carries none, a
spec's id among them (TOOL-dLinkedLibrary-9 S5). A question ranks by the fusion
memory-recall's `query.py` used to hold, now `record_find.py`'s and imported back there, over that kit's
FTS tables. `show` prints `origin <value>`, read the same way, then one record, or with `#<tag>` one section inside that record's own lines,
`TOOL-dTotalRecall-9#section.goal` say; `@<blob>` reads that blob, one no live tree holds sectioned from git. `budget` sums each key's
`show` slice, its origin line out, against the role's `memory.item-budget` and answers as `memory.over-budget` says, a key the
supersession map names superseded refused or marked as `memory.superseded-slices` says; `handoff.py
render --read <key>` runs it before rendering a work order. A spec's required sections are the
`sections` column of `record-kinds.toml`, `record_kinds.py`'s `read_sections`, and `new spec` refuses a
skeleton lacking one by its tag, nothing written. Exit: 0 an answer; 2 `refused <verb>: <why>` naming
the key, tag, blob, policy key or kit that refused. `record_find.py --fixture --plant <case>` runs one
plant in a scratch repository, its kits copy-installed. WHAT IT DOES NOT CHECK: a per-role
`memory.item-budget` value, which the catalogue's values cannot spell.

### The origin check — `record_origin.py` (TOOL-dLinkedLibrary-9)

```
python <prefix>/memory-tree/record_origin.py --check
python <prefix>/memory-tree/record_origin.py --rank <value>...
python <prefix>/memory-tree/record_origin.py --of <path>...
```

`--check` re-derives each record's stored origin from history, independently of the door that wrote it,
and calls none of the door's checks. Its population is the tracked records `tree_lib.read_bindings` returns;
each one whose `tree_lib.read_header_origin` answers a value is graded, and the rest are counted as
`unrecorded`, never red. `derive_origin` reads the record's landing commit (`tree_lib.read_adding_commits`),
its landing build (the build folder it sits in), its subject (its Serves ids), and the newest commit before
the landing one on its first-parent line whose subject or `Pass:` trailer names a served id, from one
`routed_commits.read_routed_commits` pass: `written` where none does or its build is the landing build, else
`not-written`. A stored `reconstructed@<sha8> <sources>` also needs the sha to be the landing commit or an
ancestor holding each source, and `imported:<path>` a path outside the memory root present at the landing
commit's first parent. One red line per record names the path, the stored value, the derived answer, and
the commit and build that decided it. With no record graded it prints `origin — unarmed: 0 of <n> records
carry an origin line`, exit 0. Two legs run it: `record origin (stored origin against history)`, the check,
and `record origin selftest`, every `--fixture --plant <case>` red and green. `derive_origin_rank` is the
one order of the values, `written` and `unrecorded` 0, `imported:` 1, `reconstructed@` 2; `--rank` prints
values in that order and `--of` prints `<path> TAB <origin> TAB <rank>` per path, so another kit ranks
records with one call. Exit: 0 green, unarmed or an answer; 1 a red; 2 a refusal naming it (a shallow
clone, a failed git call, an origin given twice or behind another prefix, an unknown value). WHAT IT DOES
NOT CHECK: whether a reconstructed record's sources support its text; a codebase-map dossier, which no
binding reads; a record no commit adds yet, named `uncommitted`; a subject change on a merge's second parent.

### The `gov` marker words — `marker-words.toml` and `annotations.py check` (TOOL-dLinkedLibrary-12)

Every word that follows the `gov` prefix and a colon in tracked text marks a line for a machine, and
`marker-words.toml` holds one `[[marker]]` row per word: `word`, `reader` (the tracked path that reads
it, or `none`), `reads`, `kind` (`marker`, `pair`, `waiver`, `fixture` or `label`) and `owner`. A
reader under the tool root is spelled `{prefix}/<path under the tool root>`, the render token the
install-prefix ban drains, and `read_marker_words` resolves it against this kit's own tool root, the
parent of `tree_lib.kit_rel()`; a reader outside it is spelled as its repository path.
A row is owned where its `owner` is an id a tracked spec of this repository defines, the set
`gen_build_index.spec_ids` returns, read only on a run with a stale or an absent-reader row. A
well-formed `{prefix}/` reader the tree does not track is refused on an owned row, naming its word,
reader and owner (TOOL-dLinkedLibrary-62); on a row owned outside this repository, as in an adopter
(TOOL-dLinkedLibrary-48), it reads `not installed`, announced once among the `unread` notes and never
red, its row still registered. A `{prefix}/` reader whose rest is empty, absolute, or holds a
backslash or an empty, `.` or `..` segment is refused as not a path under the tool root, and an
untracked repository-path reader stays refused, whatever its owner. A registered word no file carries
is red only on an owned row; every other such row is counted on one `owned outside this repository`
line.
`python <prefix>/memory-tree/annotations.py check [--only markers]` grades it both ways over the tracked
files outside `MEMORY_ROOT`, the words found by the playbook-render kit's `extract_marker`, reached at
call time through `record_find.py`'s `load_tag_index`, one trailing hyphen stripped so a stem reads as
its pair: a word no row declares is red at its path and line, and so is a row whose word no file
carries; a malformed row is red by its number; a row read by `none` prints `unread` and stays green. An
empty population prints `unarmed` and exits 1, and an unresolved playbook-render kit prints one
`refused` line and exits 2. A new word lands with its row. Records quote words as evidence, so the
memory tree is outside the population. WHAT IT DOES NOT CHECK: that a row's reader still reads its word;
that a `{prefix}/` reader read `not installed` on a row owned outside this repository was not deleted
or renamed; a kit homed under another directory, whose readers on rows owned outside this repository
read `not installed`; and a row whose `owner` is mistyped or names a unit with no spec here, which is
owned outside, so its stale word is counted there and its missing reader reads `not installed`.

### Every record names its cause — the header, edge lines and `record_causes.py` (TOOL-dTotalRecall-19)

```markdown
# <title>

**Serves:** log TOOL-dTotalRecall-19
**Made-by:** owner
**Caused-by:** TOOL-dTotalRecall-19
```

The door writes each record's header: `**Made-by:**` and `**Caused-by:**` after the Serves line, each a
line of its own, and for a typed kind `- **Made-by:**` and `- **Caused-by:**` among its fields after the
row's own. `Caused-by` is `--caused-by <target>` or a `Caused-by` field, one target: a family id the corpus
defines, or a record key, the stem of a tracked Markdown record (the `record-key` native class). It is
required on every kind whose registry row is not `root = true`, so `new log` with none exits 2 naming
`log` and `Caused-by`, nothing written; `build-readme` and `claim` are the roots, standing in until the
intake and binding kinds land. `Made-by` is `lease-<slug>` where the mint runs under the build lease this
session holds and `owner` otherwise (the `made-by-stand-in` class, which the `made-by` edge row admits).
A process with no session id of its own, `CLAUDE_CODE_SESSION_ID` unset or empty, is the node writer
(TOOL-dWellOiledMachine-32 S12): the door compares the lease with the `session:` fact under `## Run facts`
of its build's `RUN.md` (`read_run_session`) in place of its own, so a supervisor on this node mints under
`lease-<slug>` while the build's run holds the lease live under this node's fleet tag, and is refused,
naming the holder, under any lease another session or node holds; with no run session it reads as before.
Each `--edge "<anchor> <type>=<target>[,<target>]"` is a column-0 `**Edges:** <type>=<targets>` line under
the heading of that derived anchor, one line per type; an unregistered type, an anchor the record lacks,
a second line of one type under one heading and a target the edge grammar cannot classify each exit 2.
The render is read back through `tree_lib.read_header_edges`, the one header reader (both forms, a key
given twice refused naming both lines), and the edge parser before any write; `Made-by` is never part of
the content key.

```
python <prefix>/memory-tree/record_causes.py --check               # the record causes leg (gov's own)
python <prefix>/memory-tree/record_causes.py --measure             # the legacy population's causes rows
python <prefix>/memory-tree/record_causes.py --fixture --plant legacy|causeless|typed-causeless|orphan|claim-root|none|made-by-bound|made-by-not-local|cause-not-local|cause-malformed|cause-in-trailer
```

The causes check reds a tracked Markdown record with no `<path> -` row of the `record-kinds-legacy`
population's `causes` slice whose kind is no root and which carries no resolving `Caused-by`; a typed kind whose row
declares no `Caused-by` (a card, a probe, a flake record) is graded on its Serves units instead. An act id
in `Made-by` is checked too, on every new record, a root kind's included (TOOL-dWellOiledMachine-1005): the
runtime kit's `bindings.py --read <act>` must answer `local` or `ref`, and `not-local`, `malformed` or a read
that fails is red as `Made-by <act> does not resolve: <answer>`. Any other `Made-by` value is not graded, nor is
a legacy record's. `--check` prints `<n> act id(s) in Made-by · <k> resolved` on every run, so zero act ids
reads as nothing checked. It does not prove that the act wrote the record.

An act and an intake key live in the clone that made them, and so does a session no `Gov-Session` trailer of a commit
HEAD reaches names, so a cause of these three that does not resolve is judged by some clones alone (TOOL-aForeignRunner-1). A clone holding a session binding of the build's node, the slug's
first letter, reds one it cannot find, `this node holds no <class> <id>`. Every other clone, a fresh one and CI's
included, prints `not judged · <file> · caused-by <class> <id>`, reads it as no red and lets it root what it caused,
then prints `<n> cause(s) not judged · this clone holds no session binding of node <x>`; the count prints at zero
too. A family id, a record key and an id no class matches are graded in every clone. The record door stays strict: it
refuses a `--caused-by` it cannot resolve, wherever it runs. A second clone on the build's own node judges as soon as it
holds one session, so it reds a cause the first clone alone holds; and a clone whose bindings read `node: none`, no fleet
tag set, judges none.

The orphan check walks from the roots, each build whose `README.md` is tracked and each whose claim this
clone's cache holds at `refs/gov/remote/claims/<slug>`, where the claim CLI's fetch and its own writes put it
(the check fetches nothing), through the README's `ids:` and each record's cause, and reds a new
record no root reaches, so two records caused by each other are both orphans. The population is gov's
own, a `[[ledger]]` table of govkit's registry keyed by path, section and check, whose `causes` slice
was seeded with today's records (`legacy_ledger.py seed --population record-kinds-legacy`, the
`kind-schema` slice beside it): one row per record and, under `memory.legacy-anchors = "derived"` (the
default), one per untagged `##` or `###` heading, its anchor `derive_anchor`'s; `none` seeds no section
row and reads a legacy record as reached, `retag` reads authored `[section.<anchor>]` tags alone. No
record is rewritten. An adopter's tree registers no population, so the check prints `unarmed` there.

### The stream planner — `plan_streams.py` (TOOL-dIndexedDesign-15)

A stream is a run of a build's units one machine takes in order, and a stream plan is the record that groups the units
into streams several machines take at once. The review-harness kit's `plan-streams.js` runs one planner over the verbs
here; the verbs work without it.

| Verb | What it does |
|---|---|
| `when <slug>` | prints `run — <why>`, exit 0, or `skip — <why>`, exit 1, by `design.streams-when`: `always` runs, `off` skips, and `opt-in`, the default, runs where the build README's front matter carries `stream-plan: <date>` |
| `context <slug>` | prints the newest overlap record's path, a `unit` line per unit with its declared order and write set, a `meets` line per pair whose write sets meet, and a `foreign` line per other build, counting its overlaps with this one and those nobody acknowledged |
| `write <slug> --from <file>` | grades a TOML file of `[[stream]]` tables and, on no finding, writes the next `<date>-build-<first unit>-stream-plan-<n>.md`, its path the last line printed; on a finding it writes nothing and exits 1 |
| `check <slug>` | grades the newest record again over the specs as they stand, a unit that closed since read as done, exit 1 naming each finding |
| `--fixture [--plant <case>]` | runs one case over a scratch repository; `gen_build_index.py --selftest` runs every one |

The units are the build's tracked specs whose status is neither `CLOSED` nor `WONTDO`. A finding opens with its arm:
`shape`, the record kind's own check; `coverage`, a unit planned other than once, or no unit of the build; `order`, two
units of one stream planned against their declared orders; `pairing`, two units that can run at once whose write sets
meet; `unknown`, a unit with no Files touched sub-head that can run at once with another. Two units can run at once
where they sit in two streams, whatever their orders, or in one stream at one order. A `foreign overlap` line is no
finding: this build's plan cannot sequence another build's unit. Exit 2 is a refusal, never a skip.

The write sets meet by `design_lib.py`'s `derive_write_meet`, which the build-order region's `Parallel` cell reads too.
Its paths are the words `check_meet_path` admits, a file at the repository root such as `.memory-tree.conf` included;
it reads no root file whose name holds no `.`, and no edge between two streams.

## Backlog modes — authored shards and per-build asks

Where an ask lives, and who decides its status, is one conf key. This section is the author-facing
statement of the per-build model: the grammar a row is written in, the fold that derives a status,
and the verdicts that name a record the fold disagrees with. The code is `backlog.py`, and
`gen_build_index.py --selftest` fails when a verdict code or a row kind that module declares has no
defining line below — it checks that each is DEFINED here, not that the definition is true.

| Part | What it is |
|---|---|
| default | `BACKLOG_MODE` absent or blank reads `shards`: the authored `backlog/<FAMILY>.md` files, one status slot per row, with every render, gate and merge behaving as it did before per-build asks existed. `builds` switches to them, and any other value refuses by name. `ASK_CUTOFF`, `BACKLOG_EXCERPT_CHARS` and `PROBE_ALLOW` matter only under `builds`. |
| row kinds | an ask row, filed once, and nine disposition kinds, each with its writer — [Row kinds](#row-kinds-and-who-writes-each) |
| the fold | an ask's status, derived from sets of records by `backlog.derive_statuses`, in the order [The fold](#the-fold-in-order) gives |
| verdicts | one code per record the fold disagrees with — [Verdicts](#verdicts) |
| ask clauses | `seen`, `accept`, `out`, `may`, `verify` and `data`, the READY grade over them, and `PROBE_ALLOW` — [Clauses and READY](#clauses-and-ready) |
| print modes | `gen_build_index.py --asks` and what qualifies it, and the `--new-build` scaffold — [Print modes](#print-modes) |
| stragglers | the transition audit, and `migrate_backlog.py --stragglers`, `--relocate`, `--ingest` and `--repair`; the recipe itself is what `migrate_backlog.py --recipe` prints and is not copied here — [Stragglers](#stragglers) |
| signed records | the two records an owner signs before the switch, their header cells `Ask`, `Verdict` and `Field`, and the verbs that read them — [Signed records](#signed-records) |

### Row kinds, and who writes each

The separator in every row is ` · `, U+00B7 between two spaces. A build's `BACKLOG.md` holds an H1,
optional `>` quote lines, then `## Asks` and `## Dispositions`, each at most once; every row is ONE
physical line.

- ask — `- <ID> · filed <YYYY-MM-DD> [· unit] · <text> [· <label> <value>]… [→ <pointer>]`, under
  `## Asks`. Written by sessions holding the id's own slug, in `builds/<that slug>/BACKLOG.md` and
  nowhere else. `unit` declares that the same-id spec is the ask's answer; the pairing is never
  inferred from two equal ids.

Every row below sits under `## Dispositions`, and its writer puts it in ITS OWN build's `BACKLOG.md`,
never in the ask's home file. A writer changes its mind by editing its own row.

- `CLOSED` — `CLOSED · <id> · by <id|sha> · <why>`: closes an ask after the fact, by a record or a
  commit. The forward tool is a spec status header's `closes`.
- `WONTDO` — `WONTDO · <id> · <why>`: declines it. Its Decided-by value is the writer's build slug.
- `BLOCKED` — `BLOCKED · <id> · on <id> · <why>`: holds a live ask while the target, an ask or a
  spec, is live.
- `DEFERRED` — `DEFERRED · <id> · until <id> · <why>`: the same hold, read as a deferral.
- `KEEP` — `KEEP · <id> · <why>`: somebody looked and the ask stays live. It derives no status; it
  answers V10 for an ask on a finished build.
- `REOPEN` — `REOPEN · <id> · of <spec-id|sha|slug> · <why>`: cancels the one closing or declining
  record it names.
- `SEV` — `SEV · <id> · <BLOCKER|HIGH|MED|LOW> · <why>`: a severity. The most severe row wins, and
  an ask with none reads `unlabelled`.
- `SCOPE` — `SCOPE · <id> · <label> <value>…`: adds clauses to somebody else's ask. It derives no
  status and may not carry `may`.
- `RELOCATED` — `RELOCATED · <id> · by <sha> · <kept|dropped|amended>: <why>`: provenance for a row
  a pre-switch branch changed. Written by `--relocate`, `--ingest` and `--repair`, never typed.

A spec's own status header carries `closes <ids>` and `advances <ids>`, written by that spec's build.
The family views, the build README regions, `LIVE.md` and the ledger are the generator's alone.

### The fold, in order

Terminality first, reading no hold at all; then the live statuses, reading terminality. A record a
`REOPEN` names leaves every set below before any rule reads it.

1. `CLOSED` — a closing record survives: a CLOSED spec whose header `closes` the ask, the ask's own
   same-id spec when the ask carries `unit` and that spec is CLOSED, or a `CLOSED` row.
2. `WONTDO` — else a declining record survives: a `WONTDO` row, or a `unit` ask's same-id spec
   reading WONTDO. A closing spec without `unit` that reads WONTDO declines nothing: one attempt was
   abandoned, not the ask.
3. `INPROGRESS` — a linked spec, one whose header `closes` or `advances` the ask, reads INPROGRESS.
4. `SPECCED` — a linked spec reads OPEN or SPECCED.
5. `BLOCKED` — a linked spec reads BLOCKED, or a `BLOCKED` row's target is still live.
6. `DEFERRED` — the same, for DEFERRED.
7. `UNRESOLVED` — a hold names a target that is neither a filed ask nor a spec H1.
8. `OPEN` — none of the above.

Every rule is a set test, and the Decided-by value each names is the least member of a sorted set,
so no date, file order or row order decides anything and a permuted corpus folds to the same bytes.
A hold cycle among live asks is V6, not an undecidable status.

### Verdicts

`gen_build_index.py --check` prints them under a `VERDICT` header, apart from drift, because the
remedy is an edit to the record named rather than `--write`. `--asks` still runs while one stands.
Forward-only means graded only for an ask filed on or after `ASK_CUTOFF`.

- `V1` — an ask's id slug is not the build folder it is filed in.
- `V2` — a line no row shape reads: a continuation line, a heading other than the two sections, a
  row under the wrong section or above both, a malformed row, or a file that parses to nothing.
- `V3` — two ask rows for one id, anywhere in the tree.
- `V4` — two status rows, or two `SEV` rows, for one target in one file.
- `V5` — a derived token, `OPEN`, `SPECCED`, `INPROGRESS` or `WITHDRAWN`, written as a verb.
- `V6` — a hold on itself, a hold whose target resolves to nothing (the ask reads `UNRESOLVED`), or a
  hold cycle among live asks.
- `V7` — a verb row, or a spec header's `closes` or `advances`, naming an ask nobody filed.
- `V8` — a `CLOSED` row `by` a value that is neither a filed ask nor a spec H1; a sha is checked for
  shape only.
- `V9` — forward-only: an ask whose id is also a spec H1 and which does not carry `unit`.
- `V10` — a finished build still holding an ask that derives OPEN with no `KEEP` or `REOPEN` row anywhere:
  no status row at all, or only a `BLOCKED` or `DEFERRED` hold that released when its target went terminal.
- `V11` — a `REOPEN` naming no record that currently closes or declines its target.
- `V12` — forward-only: an ask with no `SEV` row anywhere.
- `V13` — the clause tail's grammar: an empty clause, one label twice on a row, a malformed `seen` or
  `may`, a `may` on a `SCOPE` row, a `SCOPE` row naming an unfiled ask, or two `SCOPE` rows for one
  target in one file.
- `V14` — forward-only: an ask whose merged clauses carry neither `accept` nor a `seen … run`. The one
  predicate is `backlog.py`'s `check_ask_acceptable`, which READY's R5 and the filing path call too: an ask
  is filed through `gov_record.py new ask --build <slug> --family <FAMILY> --text <text> --sev <LEVEL> <why>
  [--clause <label> <value>]... [--keep <why>]`, which grades its clauses under `asks.acceptance` before any id
  is minted, refusing (`refuse`, the default) or filing it graded not ready (`grade`). `--keep` writes a `KEEP`
  row beside the `SEV` row, so an ask filed for a finished build is not a `V10`. A second filing of the same ask
  is `exists` only where the filed rows hold the `--sev` and the `--keep` it supplies; else it is refused, exit
  2, naming the ask, each row to write by hand, and each filed row to edit instead, where a second row of its
  class would be a `V4`. The first caller is
  `build_records.py new override`: an override of `practice.bar` or `practice.land` files the red legs of the
  gate ledger as one ask of its build, says the whole bar is owed where no whole bar judged HEAD or one that did
  was not green, and prints one `owed reds` line.
- `V15` — `ASK_CUTOFF` blank under `builds`, which disarms the forward-only verdicts.
- `V16` — `ASK_CUTOFF` not a zero-padded date, which disarms them the same way.

The generator continues the same sequence with three verdicts about the population it walks:

- `V17` — a family view carrying content the view grammar never emits. `--write` leaves it
  byte-unchanged, and the remedy is the relocation recipe, never `--write`.
- `V18` — under `shards`, a tracked `BACKLOG.md` or a spec header carrying `closes` or `advances`:
  half a migration, inert and otherwise silent.
- `V19` — under `builds`, a rotated backlog archive named for a declared family.

### Clauses and READY

An ask row, and any `SCOPE` row naming it, may end in clauses. The tail is read right to left, so a
text that happens to contain a label costs its writer that one clause, which V13 then names.

`seen <locator>` says where the claim is observable — `` `<path>`@<sha>[:<line>] ``,
`` `<path>` matching `<pattern>` ``, or `<repo>:<path>@<sha>` in another repository — and may end in
`run` and a backticked command that re-observes it, which only `--probe` ever executes. `accept` says
what done looks like, `out` where the cut-line is, `verify` how to verify it (the bar when absent),
and `data` the data boundary an external locator owes. `may` lists grants, backticked paths or
decision ids, or `none`: it is a PROPOSAL, honoured only from a build README an owner committed.
Across an ask row and its `SCOPE` rows, five labels conjoin and `may` is a union with `none` absorbed.

`--asks --ready [IDLIST]` grades each ask `yes`, `legacy` or `no` over six rules, all graded every
time so every failing rule comes back at once: R1, filed exactly once in its own slug's folder; R2,
live — OPEN, BLOCKED or DEFERRED, SPECCED or INPROGRESS with no foreign live claim, or a `unit` ask
of the `--target` build; R3, every live hold names a target inside the mandate; R4, a pointer or
`seen` names a path the tree holds, or an external locator; R5, an `accept` or a `seen … run`; R6, an
external locator carries `data`. `legacy` is an ask filed before `ASK_CUTOFF` failing only one of R4
and R5; every other failure is `no`. A grade never sets the exit status.

`--asks --probe <id>` runs the one `seen … run` command an ask's merged clauses carry, and only when
a `PROBE_ALLOW` entry admits it by whole-token prefix. Blank, which the kit ships, refuses every
probe: ask text is written by whoever filed it.

### Print modes

`python <kit>/gen_build_index.py --asks` prints the live asks as a table and writes nothing.
`--asks <FAMILY>` narrows it to one family, and `--asks <ID>` prints one ask's detail, terminal or
not. `--all` adds the terminal asks. `--json` prints one object, `mode`, `examined` and `asks`, for a
program: under `shards` its `mode` reads `shards` and its asks are empty by design, so a reader
falls back to the authored shards. Every JSON row carries the ask's `pointer` tail, a `summary`
of its text, capped in UTF-8 bytes at `ASK_SUMMARY_BYTES`, and `data`, the ask row's own `data` clause
values, `[]` for none (TOOL-dFurnishedOrders-7). `--path <path>…` keeps the asks whose
pointer or merged `seen` locator is one of those paths or a directory on either side of one, ranks
them by severity then newest filing, and caps them at `--limit <n>` (`ASK_PATH_LIMIT` when omitted,
0 lifts it); the JSON object then adds `paths`, `matched` and `cut`, and `--path` refuses an id,
`--probe`, `--tsv` and the READY options. `--tsv` prints the READY grades as TAB rows. `--status <token>`,
`--build <slug>`, `--ready [IDLIST]`, `--target <slug>`, `--live-builds <slug>…`, `--at <rev>` and
`--probe <id>` qualify `--asks` and never run alone; `--at` reads the records and the conf at that
revision. `--new-build <slug> --asks <IDLIST>` scaffolds the build README an owner lands: it prints
the readiness table first, refuses when an id is filed nowhere or every id grades `no`, and
otherwise writes and stages that README and its contract row, then renders.
`--bind-readme <slug>` adds the contract row of a build README somebody already wrote, and stages the
registry alone (TOOL-aProppedDoor-2). It adds nothing where a row of either binding names the README, an
exempt one included, and refuses a slug whose README is not in the tree. The unattended kit's `--open-build`
calls it before its render, which refuses a README that no row names.

`--write --blobs` renders as `--write` does and names what it writes, one `build-index: rendered <blob> <path>` line
just before each file, `<blob>` the name git gives the bytes and `-` a file it removes. So a render that stops part way
has named all it touched. A caller that shares the
tree with another process, as `--open-build` does, stages those files alone and leaves every other change.

`--new-spec <ID> --tier <1|2> [--order <n>] [--base <sha>] [--fields]` writes one spec skeleton,
`<MEMORY_ROOT>/builds/<slug>/spec/<today>-spec-<ID>.md`, and prints its path and its slot count. The
header is filled: status `OPEN`, `rev-1`, today, the node from the slug, `--tier`, `base` from
`--base` or `HEAD`, `streams` from the id's family, and `order` only when `--order` is given. The
`##` headings are read from the skeleton fence of the installed `TEMPLATE-SPEC.md`, each written
`## [section.<seg>] <Title>` once today is on or after `SPEC_TAGS_CUTOFF`, the tag as `design_lib.py
--section-table` prints it, and the body already carries every shape a dated cutoff in the conf demands. Each part only an author can write
is a slot opening with the fill marker `<fill:`, which hygiene check 12 refuses as an unfilled
skeleton placeholder on both tiers. It refuses before writing on a bad tier, id, family, slug,
duplicate id, existing file, `--base` or `--order`, and it stages nothing and renders nothing. `--fields`,
or a date at or after a set `SPEC_TAGS_CUTOFF`, adds the three field sub-heads below. After
filling every slot, run `git add <the printed path>` and then `python <kit>/gen_build_index.py --write`.
In the filled spec's Gates section, the first path-shaped token of two or more segments in a `New arm:`
line's first field, after one interpreter word (`python`, `python3`, `bash`, `sh` or `node`) and with
one trailing comma stripped, joins the build-order write set beside the Files touched words, so an
annotated arm such as `<kit>/gen_build_index.py --selftest` still serialises its step; a bare filename
or `none` joins nothing (`design_lib.derive_arm_suite_path`).

**The structured fields** (TOOL-dIndexedDesign-7). A spec may state its definitions, its invariants and its
interfaces under `### Definitions`, `### Invariants` and `### Interfaces`; `TEMPLATE-SPEC.md` gives each one's
section and grammar. The spec-token checker's `fields` join grades a live spec that carries any of the three on
all three, and prints one `spec-tokens: fields ·` line on every run, with a second line when it graded nothing.
A finding is a hit like any other join's: a waiver row reaches it by its token,
`fields <- <spec path> <field>:<what>`. `SPEC_TAGS_CUTOFF` is the one switch: from that filename date a Tier-2
spec owes the tagged headings and the fields together, and blank asks neither of any spec. It stays blank until
a trial on real units says the fields win. The trial compares CLOSED Tier-2 specs that have an audit record, those
with the fields against those without, on findings per spec, revisions after the first build commit and size; its
rule and its instrument are the build record of TOOL-dIndexedDesign-7.

**The design index** (TOOL-dIndexedDesign-2). Two live specs of different builds can declare one path, and nothing on
either branch says so. `design_lib.derive_design_overlaps` is the one join: over every tracked spec that is neither
CLOSED nor WONTDO, DEFERRED included, one row per pair of units in different builds and per path both declare
under Files touched, by the containment rule `check_writes_intersect` that `--dispatch` holds, over the words
`check_meet_path` admits, a root file among them. A one-segment root such as `tools/` or a glob declares nothing, and a `New arm:` suite path is not read. `python <kit>/design_lib.py --overlaps
[<spec>...]` prints the rows and one counts line, over every live spec or for the named ones alone.

A spec acknowledges a pair with an `**overlaps**` bullet under its `### Edges`, naming the other unit's id or the
shared path; either side's bullet is enough, and hygiene check 12 asks it for a backticked payload and no mirror. A
payload holding a `/` or a `.` is a path by `check_meet_path`: a root such as `tools/`, `.`, a glob or a `..` acknowledges
nothing, `--overlaps` prints it as refused, and check 12 reds its bullet.
The policy key `design.overlap` says what an unacknowledged pair does. Under `warn`, the default, the spec-token checker's
overlap arm prints one line per live spec that holds one, and the unattended driver's `--overlaps` prints up to
three for the specs the branch changed. Under `refuse` the arm makes each such spec a hit, so the check exits 1 and
`--dispatch` refuses that build. Under `index-only` both print one line and name no pair. `LIVE.md`'s `## Design overlaps`
section lists the unacknowledged pairs by build under every value.

`--overlaps --record <slug>` writes the build's overlap record,
`<date>-build-<first unit id>-overlap-<n>.md` in its `build/` folder, a typed record of the kind `overlap`: the value of
`design.overlap` as `Policy`, the commit read as `Read at`, and one row per pair, acknowledged or not. Each run writes the
next `<n>`. A slug that is no build slug, or names no build with a README, is refused with exit 2 and nothing written.

**The feature level** (TOOL-dIndexedDesign-8). A build may group its units into features, each with one `feature-design`
record, `<date>-build-<first unit id>-feature-<seg>.md` in its `build/` folder, naming the feature's units, one
`- **Interface:** <name> · producer <unit id> · consumers <unit id>[, <unit id>] · contract <token>` line per interface
between them, and the paths it may write. A unit joins its feature by `**Edges:** implements=feature.<seg>` in its spec.
`python <kit>/design_lib.py --decompose [<slug>]` joins the records to the README's `roster:units` table and to the specs:
a unit off the roster, a feature no record designs, a listed unit that declares no membership, an interface naming a unit
of no such feature, a `**hands-off**` bullet or `### Interfaces` row between two units of one feature that backticks no
interface it declares, and a declared write outside the feature's boundary, a root file nobody has written yet included
where its extension says it is a file. The last line names each other write word with no `/`, a policy key or a dotfile,
which the boundary did not grade. A build with no such record is graded by none of these. It also joins each resolved
F-item of a spec dated on or after `SPEC_FORK_RECORD_CUTOFF` to its `fork` record as `design.forks` admits. A record's
`Level`, `Class` and `Resolver` hold a value of the kind's closed set, its `Pick` is one of its `Options`, and its
`Class` reads `fact` exactly where the F-item carries `FACT-QUESTION`. Exit 1 is a finding, 2 a record that cannot be
read or a key that does not resolve.
`--decompose-fixture <dir> --plant <case>` writes a scratch build for each case.

**Re-entry** (TOOL-dIndexedDesign-20). When a design changes, an additive interface change stays at the unit, and a
breaking change or a held trigger re-designs the feature. Three verbs carry it.
`python <kit>/design_lib.py --input <slug> --kind <kind> <path> [--at <rev>]` pins the design's input as `<path>@<sha8>`
and prints the route of its kind; the kinds are the outcomes of the loop kit's `item.design.input` row, and no other list
of them exists.
`python <kit>/design_lib.py --reentry <slug> --base <rev> [--head <rev>] [--flag <value>]... [--write]` reads the feature
designs at both commits and compares their interfaces by name. An interface or a consumer added is `additive`; an
interface or a consumer removed, and a producer or a contract changed, are `breaking`. It prints each change, each
feature's affected units, and its level, `unit` or `feature`, with the triggers of `design.reentry` that hold and the
item it routes to. `interface-change` holds on a breaking change, `two-plus-units` where the changes touch two units, and
the other two values only when passed as `--flag`, for every feature read. `--write` writes one `diff` record per changed
feature, `<date>-build-<unit id>-diff-<n>.md`, `<n>` the build's next `diff` number, given by the record factory. Exit 1
is a usage error, 2 a record, a revision or a key it cannot read.
`python <kit>/gen_build_index.py --inventory <slug>` joins a revised plan's re-design inventory to the units already
built. The architect writes the record by hand, `<date>-build-<unit id>-inventory-<n>.md` in the build's `build/` folder,
bound `inventory`, with the `Input` pin `--input` printed, one `- **Of:** <slug> @ <rev>` line per build whose units it
rules on, and one `- **Verdict:** <unit id> · <verdict> · <reason>` line per unit that reads `CLOSED` there. A verdict is
`kept`, `amended <unit id>`, naming a unit of the revised build whose Goal or Scope backticks the built one, or
`retired`. Exit 1 is a finding, 2 a record that cannot be graded. Both are typed kinds, so check 21 reds a `diff` or
`inventory` record its file name does not match.

`--doctor <slug>` prints every failing rule one build folder owes, in one run, and writes nothing.
`--doctor` runs two graders past their first failure: `hygiene`, the gate's full `--offenders` run
filtered to keys naming the folder or an id of its slug, and `slot-contract`, the registry row,
slots and slot budget of that folder's README. `--doctor` costs one full hygiene run, one to three
minutes on node a. `--doctor` needs the folder tracked, since both graders read tracked files: an
untracked file is counted with the `git add` remedy, and a folder with nothing tracked exits 2
ungraded. It exits 1 on a failing rule and 2 when a grader cannot answer; the spec-token checker
is not consulted.

`--check-coverage` is hygiene check 29's delegate and writes nothing. With `SPEC_CARRIES_CUTOFF` set it
loads the spec-token checker from the kit directory's parent and reads the carries join's coverage
once, the value the `build-coverage` region renders, then prints one line per chain build's spec at
`INPROGRESS` whose build has any finding at the Design exit, naming the spec and each finding's arm
and reference. It exits 1 on a refused spec, 0 otherwise, and 2 when the coverage cannot be read: a
checker that is not there or a design key that does not resolve. With the key blank it prints the one
line `build-index: coverage off — SPEC_CARRIES_CUTOFF is blank` and exits 0. The policy key `design.coverage`
decides what a finding does: `refuse`, the default, as above; `warn` prints one `coverage WARN` line per finding
and exits 0; `off` reads no join and says so. `--check-coverage --staged`
runs on the render's trigger, a staged path the build index reads or the carries checker, and
otherwise prints one held line and exits 0. Once it runs, when no chain spec stands at INPROGRESS it
reads the statuses only, no spec history and no join, and prints the same count line the full read
prints (TOOL-aLightenedLoop-1 S4). On a full hygiene run, `--staged` off and no `--only`,
check 9's `--check --with-verdicts` runs this verb inside its own process and prints its lines under
`build-index: verdict 29 exit <rc>`, the section check 29 reads in place of a process of its own
(TOOL-dTrueNorth-27 S4).

`--design-exit <slug> [--unit <id>]` reads that same value at a build's Design exit, for the unattended
driver, and writes nothing. After a head line naming both policy values and the counts it prints
`design-exit: spec <path> · <arm> <ref>` for each finding of one spec, `design-exit: build · <arm> <ref>` for
an uncarried clause or an unnamed node, and `design-exit: lens <id>@rev-<N> · <none|past <M>|blocked>` for
each unit whose coverage reading `design.coverage.semantic` owes and no tracked record gives. A reading is a
`coverage-lens` record, or a `spec-audit` record whose review-shape line says `coverage=with`, pinning the
spec's header revision with a verdict other than `BLOCKED`. A spec audit's `BLOCKED` is of the units its blockers name on
their `**Specs:**` lines, one line per item heading of the report's blocker section, a wrapped line read to the next blank
line. It is of every unit the audit pins where those lines cannot be told apart: an item with no line of its own, a line
holding a word that is no unit id of the build, `@rev-<N>` included, or naming no pinned unit, no blocker item at all, or a
`blocker=` tally that is unreadable, below the items, or above the finding ids their headings list. Under `with-spec-audit` a reading is owed where
`check_spec_audit_declared` says the build declares an audit: the policy key `review.design` first, read by the loop
kit, and only under `opt-in` a dated `spec-audit:` key of the README, else a dated `SPEC_AUDIT_DEFAULT` of the
`.unattended.conf` at the landed revision, else the owner's placed `spec audit` there. A key of either that is present and
holds no date, and a conf that cannot be evaluated to its end, is refused, never read as absent. With `--unit` it prints
that unit's lines alone. It
exits 1 when `design.coverage` is `refuse` and any line printed, 0 otherwise, and 2 where it could not read.

`--audit-pins <slug>` prints one line per unit of a build, in unit order, for the same driver's hand-off, and writes
nothing: the unit id, its spec's header revision and a verdict, TAB-separated. `current` says a `spec-audit` record
of the build pins that revision or a later one, or that only the audit's own fold moved the spec since; `past <N>`
that the highest pin is revision `<N>` and the spec moved on; `blocked` that the highest pin, at the header revision or
later, is a record's whose verdict is `BLOCKED` and whose blockers name the unit, read as `--design-exit` reads them, an
audit with no review-shape line that reads holding every unit it pins; `none` that no `spec-audit` record pins the unit. A
`coverage-lens` record is no audit here. It exits 2, on stderr, for a slug no build holds.

`--reuse-scouts <slug>` prints one `<record> TAB <ids> TAB <index sha or ->` line per reuse scout record of a
build, newest first, and `--reuse-scouts [<slug>] --check [--staged]` is hygiene check 32's delegate; neither
writes anything. Both read through `tree_lib.read_reuse_scouts`, the one reader, which hands a record bound
`seams` back with its eight sections parsed and one bound `research` without them (TOOL-dIndexedDesign-13).
`--reuse-scouts <slug> --bug-classes <id>` prints one `<class> TAB <record>` line per bug class the unit's newest
`seams` record names, at most `BUG_CLASS_CAP`, for the roles kit's work order (TOOL-dIndexedDesign-14).
`check_reuse_scout` holds the grammar and the caps, `MATCH_CAP`, `MUST_CAP` and `BUG_CLASS_CAP`, 0 until the
`bug-class-intent` experiment is won, so `## Bug classes` reads `none`. It exits 1 on a finding, each
naming its record and line, and 2 on a record whose `**Index:**` line names no commit here. A MUST's symbol stands in its
file at that commit as a whole token, in a definition for a `.py`, `.sh` or `.js` file and as a key or a heading
elsewhere, so a comment naming it is no implementation. The last line counts
the records graded and the `research` ones passed over.

`--check-asbuilt [--staged]` is hygiene check 30's delegate and writes nothing. It prints the as-built
view's verdicts, the findings `--write` cannot cure, a view `git check-attr merge` does not answer
`merge: ours` for among them (`asbuilt_view.check_view_merge`, TOOL-dTrueNorth-26 S16), read over the
TRACKED deviation records (S7), under `as-built VERDICT` below a `build-index:
as-built <k> finding(s)` line and exits 1; armed and clean it prints `build-index: as-built clean ·
<n> deviation records`; it exits 0 with one off line when every `DESIGN_*` key is blank, and 2 on a
partial key set, an unreadable pin (TOOL-dTrueNorth-20 S4) or a `DESIGN_VIEW` not named as a dated
record (TOOL-dTrueNorth-27 S7). Under `--staged` its trigger is the
render's, as check 29's is: it runs when any staged path is a build-index input, this kit's own code
included, or is `DESIGN_RECORD` or `DESIGN_VIEW` outside that set, and otherwise prints its held line
(S20). On a full hygiene run the same `--check --with-verdicts` prints its lines under `build-index:
verdict 30 exit <rc>`, and `build-index: verdicts end` closes the two sections above `--check`'s own
lines, whose exit is the flag's; beside `--staged`, or with any mode but `--check`, the flag is the
usage refusal, exit 2 (TOOL-dTrueNorth-27 S4).

### Stragglers

A branch that forked before the switch and kept editing authored shards carries row changes with no
file to land in. Hygiene check 26, `transition_audit.py`, finds every merge that joins such a lineage
to a switched one, and refuses until each row change it carries has exactly one `RELOCATED` row. It
is dormant under `shards`. `python <kit>/migrate_backlog.py --stragglers [--local] [--tsv]` lists
the refs still owing a relocation. `--relocate --as <slug>` moves a straggler's changes into build
files after it merges the default branch; `--repair <merge-sha> --as <slug>` does the same for a
transition that already landed; `--ingest <ref> --as <slug>` takes a ref nobody will revisit. Each
takes `--dry-run`. The recipe a straggler follows is what `migrate_backlog.py --recipe` prints — one
constant, rendered by every view banner, the row driver's refusal and V17's remedy.

### Signed records

The switch applies an owner's answer to two questions the planner cannot decide: which same-id pairs
are one subject, and what becomes of each open ask on a finished build. In order:

1. `migrate_backlog.py --plan --record <dir> --record-as <unit-id>` files the worksheets.
2. The owner signs two markdown records, one per worksheet.
3. `migrate_backlog.py --plan --signed same-id=<path> --signed triage=<path>` previews the result.
4. `migrate_backlog.py --write --as <slug> --signed same-id=<path> --signed triage=<path>` applies
   exactly what is signed; `--triage-ask <id>` names the ask the legacy holds naming no id are held on.

- Each record's header carries one line per worksheet it signs, naming the worksheet's path and
  its git blob sha: ``the same-id worksheet: `<path>` · blob `<40-hex sha>` ``, and the same with
  `triage`. `--write` refuses a record whose worksheet is untracked or has moved since it was signed.
- Columns are located by header cell, never by position, and a header lacking one refuses by name.
  The same-id record carries `Ask` and `Verdict`, where Verdict is `unit` or `not-unit`. The triage
  record carries `Ask`, `Verdict` and `Field`, where Verdict is `KEEP`, `CLOSED`, `WONTDO`, `BLOCKED`
  or `DEFERRED` and Field holds the `by`, `on` or `until` value, or `-`. Other columns are read by
  nobody; this repo's own records add `Rule`, `Spec`, `Evidence` and `Severity`.

## Upgrading past the keyed pins — seven conf pins leave the confs (TOOL-dWitnessedBar-17)

`ORPHAN_ID_PIN`, `DEAD_PATH_PIN`, `ROW_DUPLICATE_PIN`, `RECORD_UNBOUND_PIN`, `SEVERITY_UNLABELLED_PIN`
and `LIVE_ROW_PIN` leave `.memory-tree.conf`, and `DOSSIER_DECISIONS_EMPTY_PIN` leaves
`.codebase-map.conf`, through one `[[upgrade]]` step each at your next `govkit update`
(`<kit>/<pin>-pin-to-ledger`). A counted pin's population is seeded at your HEAD first, and only then
is the key removed and its `conf-scalar-pins` row drained; a seed that fails leaves both in place.
The three counted pins' steps are the `-2` successors (TOOL-dMendedShelf-5), whose up first creates
the home's directory, `memory/project`, where a release older than it has none.
A blank `ORPHAN_ID_PIN` or `DEAD_PATH_PIN` takes its waiver home with it, so checks 13-15 stay off as
the blank pin left them; a home present arms them. The sections below that name these pins, and
`row_grammar.py --emit-pin`, which `--list-duplicates` replaced, describe the kit before this step.

## Upgrading to 2.73 — check 20's population widened, and your bar may red on arrival

Before 2.71, hygiene check 20 admitted a rotated archive only when its basename began `DECISIONS.`,
so **every rotated BACKLOG shard went unscanned**. From 2.73 an archive is recognised by the name of
the document it ROTATED — `DECISIONS` or a value declared in `FAMILIES`, plus a date and an optional
same-day disambiguator: a lower-case `b` after the date for the second rotation of one day.

**Your `ROW_DUPLICATE_PIN` may red on the first upgraded bar, with no change of your own.** A
duplicate id that has always been sitting in a rotated shard becomes visible, and the pin is an
EQUALITY: too high reds as well as too low.

**The remedy is the duplicate, not the pin.** Raising a shrink-only pin to absorb a defect our upgrade
made visible is a weakening move caused by us, and it is permanent slack nobody will drain. Run
`python <kit>/row_grammar.py --report`, read the named ids and lines, fix the rows, then re-run
`--emit-pin` and take the number it prints.

Two smaller changes ride along. Check 10 now resolves a rotated archive's live index by BASENAME
anywhere under the memory root instead of at `<MEMORY_ROOT>/<stem>.md` — if your backlog shards live
one level down, which the shipped layout does, that check has never graded them and may now have
something to say. And `ROTATION_MODE` is a new `.memory-tree.conf` key (`cut` or `snapshot`): leaving
it undeclared changes nothing and reds nothing, an unrecognised value aborts the engine at exit 2,
and **no check grades the declared mode** — it is validated and then read by nobody.

## Upgrading to 2.88 — `check-arms.py` refuses a blank `ARMS_FLOORS`, and two backlog-row pins arrive unarmed

**The harness meta-gate reds on arrival if your conf declares no `ARMS_FLOORS`.** A blank value left
both floor arms iterating an empty mapping, so neither could fire. The refusal applies once any gate
is discovered, and this kit installs one. Run `python <kit>/check-arms.py --emit-floors` and paste
the one line it prints into `.memory-tree.conf`; it exits 1 without a usable line if a gate errored.

**`SEVERITY_UNLABELLED_PIN` and `LIVE_ROW_PIN` are new, and blank is UNARMED.** Each takes one
`<shard-path>:<count>` token per backlog shard and is a shrink-only ceiling for it. Undeclared, check
20 counts the shard and prints a NOT MEASURED line naming it on every green run, and the hygiene gate
now shows that line rather than swallowing it. `python <kit>/row_grammar.py --emit-pin` prints both,
measured. A row that closes lowers its shard's live count, so a declared `LIVE_ROW_PIN` is lowered in
the same commit.

**`tree_lib.py` is a new engine file.** It holds the conf parser, the fence reader, the status
vocabulary and `kit_rel`, and `corpus_ids.py` and `gen_build_index.py` re-import them. A tree that
replaced either of those two with its own program no longer breaks `check-arms.py`, `row_grammar.py`
or `gotchas.py` on import.

## Upgrading to 2.100 — per-build asks arrive dark

**An upgrade changes nothing until `BACKLOG_MODE` is set to `builds`.** Absent or blank, the key
reads `shards`: your authored `backlog/<FAMILY>.md` files stay the backlog, no family view is
rendered, and check 26 prints its dormant line. `backlog.py`, `migrate_backlog.py` and
`transition_audit.py` arrive with the kit and grade nothing on a shards tree, with one exception that
reds only a tree already half-switched: V18 names a tracked build `BACKLOG.md`, or a spec header
carrying `closes` or `advances`, in a tree still on `shards`.

Switching is its own build in your repository, never a step of an upgrade: it migrates your corpus,
so it takes signed records and one switch-over commit, and the adopter runbook gives the order. The
grammar, the verdicts and the fold it switches to are
[Backlog modes](#backlog-modes--authored-shards-and-per-build-asks) above. Check 26 keys every row
through this kit's `id_grammar.py` anchor grammar and has no degraded mode, so keep that file installed.

## Upgrading to 2.135 — `check-arms.py` grows a second discovery signature, shipped dark

**Nothing changes until `ARMS_REFUSALS` is set to `graded`.** Blank or absent, `--check` grades
exactly what it graded before and prints one more line, the OFF line, counting the refusal sites it
does not grade. A refusal site is an `exit 1` or `status=1` in a tracked `*.sh` outside the memory
root that is not a `fail <n> "…"` call: an adopter's `--check` that prints a reason and exits, or a
gate's delegated block that prints a module's capture. The module docstring states the predicate,
the reason walk, the `# arm-signature:` marker and what it does not check; read it there.

**To switch it on**, set the key, then run `python <kit>/check-arms.py --emit-pin`. It prints each
unarmed key's fields and count, `<gate> TAB <exit|status> TAB <signature> TAB <count>`, the measured
rows the ledger factory reads: `<MEMORY_ROOT>/project/unarmed-branches.txt` is a ledger population
(TOOL-dWitnessedBar-16), so write each as a ledger row under its header, the sha and `seeded` after
the count, and record why no arm reaches the site in the commit or a widen record, never on the row.
A site your sibling suite already drives is better ARMED than waived: lengthen that arm's assertion
to the whole signature `--report` prints, or, for a delegated block, add a marker naming the text the
arm already asserts. Then re-run `--emit-floors` and paste its line, because every script holding a
site is now a gate whose floor counts sites. Every waived site prints a `check-arms: waived` line on
every run, so the leg's log grows by one line per site.

**Check 24's block now prints its capture on a green run**, as blocks 20, 27 and 28 already did. A
tree with `ROTATION_MODE` unset gains one `check 24: ROTATION_MODE is UNDECLARED` line on every full
run; it was computed before and thrown away.


## Upgrading past 2.139 — check 10 resolves a declared home, and a half-staged rotation is refused

**Check 10 no longer searches for an index by name.** A rotated archive's live index is now
`<MEMORY_ROOT>/DECISIONS.md` for a decision archive and `<MEMORY_ROOT>/backlog/<FAMILY>.md` for a
family one, and only those. The basename search it replaced counted every tracked file that shared a
stem's name, so a build folder holding a `DECISIONS.md` red every rotation of the decision index with
`resolves to 3 live index(es)`. If you renamed such files to get a rotation through, the rename stays
correct and need not be undone. If your index sits anywhere else, check 10 now names the home it
expected, `declares its live index at <path>, which is not tracked`. Check 24 resolves the same home,
so its exclusivity half is graded where a namesake used to leave it ungraded. TOOL-dHomedResolver-1.

**The build-index generator refuses a half-staged rotation.** `gen_build_index.py --write` and
`--check` now refuse while any file under `<MEMORY_ROOT>/archive/` is untracked, naming each one and
the `git add` that clears it, and write nothing. Every artifact derives from `git ls-files`, so a row
moved into an unstaged archive looked deleted and a render rewrote every README citing it. Hygiene
check 9 carries the refusal. A rotation script that writes an archive should stage it before it
renders. Ignored files are not refused. TOOL-dHomedResolver-2.

## Arms and pins that travel with their gates — TOOL-aRepatriatedFork-18

**A shipped gate ships its sibling suite.** `check-arms.py` reads `<stem>.test.sh` for the arms of
every tracked gate, so a kit that withheld its suites shipped gates whose branches arrived unarmed,
and each pull left `gate-arms` red until someone hand-merged gov's suites. The arm-bearing suites of
the memory-tree, unattended, kickoff-manifest and line-length kits now land as `engine` files. They
are still no adopter's LEG: check-arms reads the text and never runs it.

**Fork a gate, arm it locally.** A branch your fork adds is armed in `<stem>.local.test.sh` beside
the gate, which check-arms reads after `<stem>.test.sh` and which no descriptor claims, so the
shipped suite stays byte-identical to gov's and an update never conflicts with your arms. An empty
or absent local suite arms nothing and is not an error.

**Gov's pins arrive beside the gates they pin.** A tracked `unarmed-branches.txt` in any directory
other than `<MEMORY_ROOT>/project/` is a SIDECAR: the same four tab-separated fields, with the gate
column relative to that directory, so gov's rows mean the same branch at your prefix. The unattended
kit ships one. Shrink-only, stale-signature and vanished-gate refusals apply to it exactly as to the
central file, and a branch pinned in both is refused. Delete any row of your own central pin that a
sidecar now carries.

**A signature drops a `$(...)` command substitution** the way it drops a variable, because no run
prints the call's source. A pin row of yours whose signature carried one now reads as stale:
re-key it from the row `--emit-pin` prints.

## Retiring a refusal, and the ceiling on adding one — TOOL-aSparedSpawn-14

`ARMS_FLOORS` stops a gate shrinking without a reason; nothing stopped one growing, and a refusal
that has never fired still costs every run of its suite. Three readers inside `--check` close that.

**The review.** A refusal site is a retirement CANDIDATE only when all four hold. **R1**: it was never
observed firing in a real run — run records, backlogs, gotchas, the decision log and every node's
local runlog store, read by hand; a suite or an acceptance ledger does not count. **R2**: it cites no
record whose Goal shows an observed occurrence. **R3**: its condition survives — in another refusal or
leg cited by file, in a family's shared table or helper, or in one structural check. **R4**: it is not
security-shaped: self-authorization, git object or config substitution, record forgery at a write
boundary, or any surface of the charter's `[security]` practice is never a candidate, whatever R1 to R3 say. An agent PROPOSES a
batch with those columns filled; the owner decides each row. Cadence: each minor bump of the kit that
owns the gate, or monthly, whichever comes first, and always when a ceiling reds.

**The retirement commit**, one per batch: the site and its arm gone; any pin row gone; the floor in
`ARMS_FLOORS` lowered with a comment naming the decision; one row per retired row in
`<MEMORY_ROOT>/project/refusal-retirements.txt` (declare the name in `PROJECT_REGISTRY_EXTRA`); and NO
tombstone — a new refusal policing the retired surface is the growth this review exists to stop. The
registry is an `append-only` ledger population (TOOL-dWitnessedBar-16), every field the check grades a
key field, TAB-separated, under the header its `[[ledger]]` table renders. A row:

    <decision id> TAB <gate> TAB <check n> TAB <R1 stores read> TAB <R2 ids> TAB <R3 how it survives> TAB <R4 why not security-shaped> TAB <survivor file> TAB <its signature> TAB <replay line> TAB 1 TAB <sha> TAB seeded

The retired signature's head, its site count and the row it supersedes are the batch's commit and
record, never the row's. `--check` reds a row with too few fields, the factory's malformed line; a
unit field that is no decision id; a row whose R1 to R4, survivor or replay field is empty; a survivor
file that no longer carries its signature; and a decision id no `<MEMORY_ROOT>/DECISIONS.md` row
carries. The replay is the line the surviving refusal printed when the changed program was run once
after the batch. Recording a new survivor rewrites a key field of an append-only row, which the
`ratchet (never gains)` leg reds as `removed`: that edit is a new row, never a rewrite.

**The ceiling.** `REFUSAL_CEILINGS="<gate>:<count>:<date>:<decision id> …"`, beside `ARMS_FLOORS`, counts
the census the floor's first number counts. Above it is red, and the remedy is the review, not the
number: raise a ceiling only with a dated decision id. A malformed token, or one naming an id the
decision log does not carry, is red; every ceiling prints with its date and id on every run, and
`--report` names the gates no token budgets. Blank budgets nothing.

**Families.** A `<stem>.families.txt` beside a gate prices a family of variant refusals, one row each:
`<family><TAB><ceiling><TAB><date><TAB><decision id><TAB><ERE>`, the ERE read over each fail branch's
whole message and each refusal site's signature. Over its ceiling reds with "a new per-verb site:
extend the family's shared table instead"; a pattern matching no site reds, because a pattern that
cannot match cannot price anything.

What none of these checks: that a decision row decided the number beside it, that a family pattern
means what its name says, or that a survivor refuses the SAME condition — only that it still carries
the signature it was recorded with. The replay line is prose; nothing re-runs it.

## Notes

- Determinism: the scripts export `LC_ALL=C` and emit LF, and the build index normalises CR before it
  compares — stable across Windows/Linux. Add `memory/LIVE.md text eol=lf` and
  `memory/ledger/*.md text eol=lf` (+ the two manifests) to `.gitattributes` anyway: check 9
  BYTE-COMPARES the generated index against an LF render, so an unpinned generated file on a Windows
  checkout is CRLF in the tracked copy — the normalisation keeps the gate honest, the pin keeps the
  committed bytes right, and you want both.
- The gate is Bash (git-bash on Windows works). The `--staged` leg grades the staged files and their
  own build folders, not the whole tree: the name checks (1, 3, 4, 5) run only when a commit stages a
  NEW name, check 10 and the legacy/debt stale-line guard are held unless their inputs are staged, and
  each says so; a check whose staged selection is empty starts no process. Its check 9 runs
  `gen_build_index.py --check --staged`, which renders only when a staged path can move the index (a structural path, an added or absent file, or a file whose cited ids change) and
  otherwise prints one `render SKIPPED` line; the push boundary renders in full.
  A modified record in a build's build/ folder counts as structural only when its first
  `BIND_HEAD_LINES` unfenced lines or its cited ids move; a deviation record and a file in a folder a
  `DESIGN_*` key names always render (TOOL-aLightenedLoop-1 S3).
  `--write` leaves a render stamp, a digest of HEAD, the tracked set, the working-tree bytes that
  differ from HEAD and the untracked set, in the git directory when its own `--check` would be green;
  once a render is owed, a `--check --staged` on that exact tree prints
  `render answered by the stamp` and exits 0, so a commit right after `--write` is not rendered
  twice. The owner set the charter's `[class]` practice aside for this stamp (TOOL-aLightenedLoop-1
  S2); no other verb reads it.
- **`memory/project/stale-header-waiver.txt` — a build README header that is PRESENT and unparseable
  is not one that is ABSENT.** The generator raises on the first and would otherwise treat it as the
  second, regenerating the index around a corrupted header. A row here (one build README path, then
  the reason) tolerates a known-bad header; the run prints how many it tolerated on EVERY invocation,
  so growing tolerance is visible without opening the file. **Shrink-only**: delete a row when the
  header is repaired, never add one to clear a red. A row naming a path the tree no longer tracks is
  a refusal, and the file itself is required even when empty — a file nobody created is a decision
  nobody made. It ships EMPTY, and the kit declares a `[[hole]]` whose discharge probe reports it
  unarmed rather than passing silently.
- **`legacy_ledger.py seed` admits a home whose directory exists, tracked files or none** — so the
  codebase-map and drift-audit adopters, which seed through this kit's copy into a directory they have
  just made, seed on a fresh install before its first commit, and a registered home under the
  `memory/project/` the adopter creates does too. `seed` never creates a directory: a home whose
  parent is absent is printed `unarmed <population> no directory <parent>` (the `--home` form names the home) and nothing
  is written.
  What it does not check: a file name the hygiene check's structure check refuses inside an existing
  directory is written, and that check reds it at its next run, never silently (TOOL-dWitnessedBar-47).
- No brand gate, no product-specific migration lives here — those stay in the adopting repo.

## Codebase-map interop

Adopting the sibling `codebase-map/` kit with `MAP_ROOT` under this tree (e.g. `memory/map`)?
The hygiene + TREE scripts read `.codebase-map.conf` and carve that subtree in automatically —
see the "Codebase-map interop" section the HYGIENE template ships. No conf keys here change.

## The build method's displaced sections

`memory/guides/BUILD-METHOD.md` DECLARES NO BUDGET OF ITS OWN. It held one until `TOOL-aHonedRuleset-6`
deleted the passage on an owner ruling, taking with it the admission that no gate enforced the pair; the
file is capped now only by the hygiene class cap for `guides/`. The two figures were retyped into this
README once and both were stale within a build, which is the argument against retyping
them. It is re-read WHOLE at every pass boundary, so it grows only by displacement. The sections below live here
because they are EXPLANATION: nothing below changes what an agent does next, and the rules that do stayed in the
method.

### M5 — the probe-failure taxonomy

**Never read a probe's exit status as a verdict — these exit 0 on a miss.** A clean "nothing found" is an ANSWER:
record it as the no-seam evidence, and do not re-run with softer words until it says something.

**A partial-recall or blind-layer notice means the probe cannot see that layer at all.** Its banner names
every unscanned layer, derived from the tree; where it names one, `grep` that layer specifically and say so
in §10.

**A miss on one phrasing is not absence.** Try the behaviour, then the artifact noun, once.

**An absent tool does not remove the obligation.** Grep the tree and the nearest record, and write in §10 what you
did instead.

**A hit can be STALE.** A record describes what was true when it was written. Verify any claim about current code
against source before building on it, and say in §10 where a record and the source disagreed. This one is not
theoretical: a recall pass during `TOOL-aWrittenMethod-1` returned four hits asserting the parity render runs
LIVE to SHIPPED, which the source contradicts.

### M6 — why the disjointness clause 3 is worded as it is

The method's parallelism test names `memory/DECISIONS.md`, an authored backlog shard, the run-state file, and a
generated index TOGETHER WITH its generator. That last pairing is the whole point of the clause, and it replaced a
form that could not fail.

Which backlog file is which depends on `BACKLOG_MODE`. Under `shards` the family files under `memory/backlog/`
are the authored shards the clause names. Under `builds` they are generated views, so they fall under the
generator pairing instead, beside both files that render them, `gen_build_index.py` and `backlog.py`; and each
build's own `BACKLOG.md` is written only by that build's passes, a disposer writing in its own folder, so two
passes that could both write one already intersect under clause 1. The unattended kit's `--dispatch` is where both path lists
are recorded, and it refuses a declaration pairing an index with its generator.

The vacuous form was "neither touches a shared mutable record". Every pass touches some shared record, so read
strictly it forbade all parallelism and read loosely it forbade none — and which reading applied was decided by
whoever wanted an answer. A test whose verdict depends on how generously you read it is not a test.

Naming the files fixes the first half. The generator pairing fixes the second, which is the case nobody predicts:
two passes can write provably disjoint paths and still collide, because one edits a generated index while the
other edits the generator that renders it. The second pass regenerates and silently reverts the first. Neither
wrote the other's path, so clauses 1 and 2 both pass, and the loss surfaces later as a mystery diff.

### The method's pointer table

Read these, do not restate them — a rule appearing both in the method and in one of these is a defect in the
method.

- `skills/session-kickoff/SKILL.md` + `memory/guides/SESSION-KICKOFF.md` — starting a unit, closed scope,
  the tier rule. The six interactive exits moved to the unattended protocol's §13 (`TOOL-aHonedRuleset-3`).
- `memory/TEMPLATE-SPEC.md` — spec sections, tiers, sub-spec form, the §8 mark grammar, §10.
- `memory/guides/REVIEW-PROTOCOL.md` — fan-out and concurrency caps, find→verify→synthesize, the stop rule.
- `memory/HYGIENE.md` — record placement, filename grammar, size budgets, the status vocabulary.
- `coding-governance-agents.template.md` — the one-line practices: verify, gate, land, bound, signal,
  and the micro-formats with their emission rules. (v4.0: three sections, one line per rule; the
  detail lives in the tools, gates and protocols it names.)
- `memory/guides/UNATTENDED-PROTOCOL.md` — mandate, run state, phases and witnesses, DoD, keepalive, landing.
- `memory/guides/UNATTENDED-VERBS.md` — the verb entries, the contract's second half. Same byte-compared pair discipline.

### M2 and M3 — the judgment calls, and why they are not procedure

**Sub-spec disagreement (M2)** is a read you perform, and its only trace is the §9 line naming what disagreed.
Nothing can check that you performed it.

**M3's vetoes 2 and 3** — a new dependency or install location, and a widened security, data or write surface — are
what a run under token pressure reads generously, because both are phrased as judgements about scope. Under a mandate
either one ranks an option last, picked only where no other survives and recorded with the veto it trips; "no
survivors" means the unit is deferred against an ask the run files, not the least-bad option. What a run may never
pick is the closed list under "What still waits for the owner" in the unattended protocol.

**M7's honest limit:** a compaction landing mid-pass is not caught until the next boundary. Small passes are the
only mitigation; there is no detector.

### M4 — the spec-audit lens catalogue

The one source of the catalogue is `<prefix>/workflows/lenses.toml`, and `SPEC_LENSES` in `<prefix>/workflows/tier2-review.js` is its render; each lens's brief is in both. The coverage stage is no lens of it: its one brief is `COVERAGE_BRIEF` in that file.

## Running this engine verbatim — the four adopter routes

A carve-out against `check-memory-hygiene.sh` or `HYGIENE.template.md` is a fork, and a fork goes
stale on every kit bump. Each shape an adopter has needed so far has a route that runs gov's bytes
unchanged:

| Carve-out shape | Route |
|---|---|
| an extra registry under `<MEMORY_ROOT>/project/` | `PROJECT_REGISTRY_EXTRA` in `.memory-tree.conf` |
| a pre-governance file or folder name — a build-root status file, a free-named record, an unbound old record | a row in `<MEMORY_ROOT>/project/legacy-files.txt`, which checks 4, 5 and 21 all read |
| undated build artifacts, a JSON result or an HTML report, that cannot carry a Serves line | `RECORD_UNDATED_ARTIFACTS="exempt"`, which prints its exempted count on every run |
| a rule gov does not have | a project leg in the gate manifest, above |

Two things are not carve-outs at all. A value in the rendered `HYGIENE.md` that states the shipping
repo's figure is a render gap, and `INDEX_CAP_LINES` and `ENTRY_CAP_UNIT` now render from your conf.
A registry a KIT ships, such as `pass-order-waiver.txt`, or reads at its default path, such as
`census-kept-paths.txt`, is admitted by name.

**Keeping a census hit in your own build folders.** The writer census (`record_causes.py`) and the
alias census (`record_kinds.py`) read the scripts under `<MEMORY_ROOT>/builds/*/build/`. A hit in one of
them is kept by a row naming that file in `<MEMORY_ROOT>/project/census-kept-paths.txt`, since no pass may edit
a landed build's script; the kit ships no row. A row is seven TAB-separated fields, the ledger factory's
grammar: the census (`check_cause_writers` or `check_alias_compares`), the file's path, the reason,
`-`, `1`, a commit sha and `seeded`. A pinned writer gives the glob of the records it writes in
place of `-`, and `keep:<ask id>` in place of `seeded`. One row per census and path; a `#` line is
skipped. A file a pass may edit keeps its hit by the census marker on its line instead.

**The worked instance is adopter nc**, measured 2026-09-23 by running gov's engine over its tree:
its registries under `project/` go to `PROJECT_REGISTRY_EXTRA`; its ten build-root status
files and thirteen run-protocol records go to `legacy-files.txt`; its undated JSON, HTML and Python
artifacts go to `RECORD_UNDATED_ARTIFACTS`; and its check 90 becomes the project leg worked below.
The per-carve-out table is the spec for the unit that shipped these routes, `TOOL-aRepatriatedFork-10`
§4.

## Adding a check gov does not have — the extension point, and its limits

A project with a rule this kit does not implement does **not** edit the engine. It writes its own
script, under its own tree, and registers it as a leg it owns. `govkit apply` then leaves that leg
alone.

That is a MEASURED claim, not a reading of the code. The probe: a fixture target whose gate manifest
held exactly ONE leg — project-authored, named `project build-README comment convention` — then
`govkit apply`. Afterwards the manifest held 23: gov's 22 emitted alongside the project's own, byte
for byte unchanged, argv and ceiling intact.

```json
{ "name": "project build-README comment convention",
  "argv": ["bash", "scripts/check-build-readme-comments.sh"],
  "chunk": "product", "subject": "repo", "ceiling": 3000 }
```

The leg's script sources `.memory-tree.conf` for `MEMORY_ROOT` exactly as this kit's own checks do,
so it reads the same tree from the same declaration.

**Give it a ceiling.** The runner reds a leg that arrives without one, and finding that out from a
red bar is a worse first experience than reading it here.

**The worked example, runnable as written.** Adopter nc's check 90 is the case this seam was ruled
for: a `<!-- status derived: … -->` comment justifies a DECLARED `status:` key in a build README,
and once the key goes the comment is a false claim nothing regenerates. Save this as
`scripts/check-build-readme-comments.sh` beside the leg above:

```bash
#!/usr/bin/env bash
# Project leg: a '<!-- status derived:' comment in a build README whose front matter declares no
# 'status:' key. Exit 0 clean, 1 on a finding, 2 when it cannot run.
set -u
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
MEMORY_ROOT=memory
[ -f .memory-tree.conf ] && . ./.memory-tree.conf
readmes=$(git ls-files "$MEMORY_ROOT/builds/" | grep -E "^$MEMORY_ROOT/builds/[^/]+/README\.md$")
[ -n "$readmes" ] || { echo "build-readme-comments: no build README under $MEMORY_ROOT/builds/ — graded nothing"; exit 2; }
bad=""
for f in $readmes; do
  grep -q '<!-- status derived:' "$f" || continue
  grep -q '^status:' "$f" && continue
  bad="$bad  $f
"
done
[ -z "$bad" ] && { echo "build-readme-comments: clean"; exit 0; }
printf 'build-readme-comments: a status-derived comment survives with no status: key — delete it:\n%s' "$bad"
exit 1
```

It refuses an EMPTY population at exit 2 rather than printing `clean`, for the reason this kit's
rule 5 gives. Two facts about the seam around it:

- **If the script is missing, the leg reds; it does not skip.** The leg's argv is `bash <path>`, and
  bash exits 127 naming the path: `bash: scripts/check-build-readme-comments.sh: No such file or
  directory`. That exit is observed directly. That the runner then reports the leg red rather than
  holding it is `TOOL-dRetiredFork-16`'s one unobserved claim, and the unit that shipped this
  example leaves its observation to the merge bar that closes it.
- **It runs at the push bar, not at pre-commit.** The engine ran nc's check 90 under `--staged`;
  a project leg does not, and gov ships no pre-commit hook to adopters. To keep the earlier signal,
  call the script from your own `.githooks/pre-commit`. Nothing in this kit needs to change for that.

### Two limits, both measured, neither of which is "declines and reports"

**A non-colliding leg is preserved SILENTLY.** The run says nothing about it at all. Do not expect a
line confirming your leg survived; its absence from the output is the normal case.

**A COLLIDING name aborts the verb, after a partial write.** If your leg's name is one gov also
emits and your receipt does not already claim it, `apply` refuses:

```
govkit: the target's runner already has a leg named 'memory hygiene' and this target's receipt
does not claim it — overwriting a leg the target wrote silently deletes their own coverage
```

Measured: exit 2, with **41 paths already changed in the working tree**. The refusal protects your
leg — it is not overwritten — but it arrives after the install has partly landed, so the tree needs
`git checkout` or a re-run once the name is changed. Pick a name gov will not: prefixing yours with
the project name is enough.

### What this kit will NOT grow

**No plugin loader, and no `PROJECT_CHECKS` conf key naming scripts the engine invokes.** An engine
that loads project code is an engine whose behaviour the kit cannot state, and every gate it runs
becomes ungradeable. The conf-key version is the same loader under another name: it inverts
ownership, making this kit responsible for a script it cannot read.

The seam is the gate manifest, and it is already the seam. Your check is your code, in your tree,
run by your bar.
