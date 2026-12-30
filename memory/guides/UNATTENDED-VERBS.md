<!-- gov:kit unattended@1.170 -->
[memory/guides/UNATTENDED-VERBS.md · Level 3 · Binding with the unattended protocol, the verbs a run calls; yields to levels 0 to 2]
# Unattended runs — the verbs

*This file is the second half of the binding contract; `UNATTENDED-PROTOCOL.md` is the first. Two
legs byte-compare it against the template it ships from. **They compare the two copies to each
other, so a claim FALSE IN BOTH is green** — a parity leg is a copy check, not a truth check, and
only a reader grades a sentence against the code. This file was created by moving section 7 of the
protocol verbatim, and one bullet arrived carrying a sentence the same build then measured false.*

Every verb but `--version` and `--plan` also writes a START and an END line to the machine-local
run log `UNATTENDED-PROTOCOL.md` §2 describes, and no verb reads it.

- `--preflight` — asserts the authorization, pins the BASE, CREATES and stages the run-state file,
  records the keepalive id the agent hands it, and accepts `--waive <handle> --reason <text>` where no
  other verb does (`UNATTENDED-PROTOCOL.md` §10). It refuses on a dirty tree, on the default branch, and on an unwired repo. It
  OBSERVES the anchor from the remote rather than reading a local ref, and refuses when the remote
  does not answer or advertises no default branch of its own — failing closed there costs nothing
  real, since a run that cannot reach the remote cannot land on it either. It delegates wiring to the
  project's **check** mode, never the repairing one: that mode rewrites tracked bytes and sets git
  config, and the run's first act must not be the mode whose past over-firing this protocol cites.
  Where the project declares `GATE_PROFILE_CMD` it pins the bar's backstop, the runner's wall plus
  its queue bound plus a margin, as the `gate-backstop` fact, and it refuses a wall below the
  largest leg ceiling that profile reports. It resolves this node against `LANDING_NODES` at BASE
  and at the advertised tip, lander only where both list it and undeclared only where neither
  declares the key, prints `landing — lander`, `handoff` or `undeclared`, and records the first two
  as `landing`. A record `--settle` marked `abandoned` it retires like a finished one.
  Where `RUN_CLAIMS` is `on` it reads every run claim on the remote right after the anchor, lists the
  ones of OTHER slugs that are not terminal, and refuses at check 107 a live, held or unreadable claim
  another session holds on this slug; it takes over a stale or terminal one. Its own claim is written
  by compare-and-swap after every precondition and BEFORE the rotation and the scaffold, so a race it
  loses (check 108) or a write that does not complete (check 109) leaves the tree untouched.
  `UNATTENDED-STOPS.md` §7 is the contract; undeclared, the switch is `off` and one NOTE says so.
- `--open-build` — `--open-build <slug> --keepalive-id <id>` opens a build whose folder you have written,
  or reopens one whose run has finished, whatever `attendance` reads (`TOOL-aProppedDoor-2`). In order: it
  refuses what needs no write to refuse; cuts `branch/<slug>` where `HEAD` is the default branch or
  detached, from the advertised tip under `in-place` and from `HEAD` otherwise; asks check 114 of what
  `HEAD` carries and what lies uncommitted together, an earlier render's views only once they are made
  anew; adds the README's row to
  `<memory root>/project/readme-contract.txt` and renders the generated index; commits the folder with
  both; pushes the branch, never forced, where `ANCHOR_SCOPE` is `published` and the default branch does
  not hold the folder; and runs `--preflight`, whose refusals and lines are its own. It commits everything
  uncommitted, so a stray file is refused by name before anything is staged. What another process saves in the tree
  while the verb runs is not the verb's: it is named, left as it is and in no commit, and a path such a process
  staged stops the commit, whatever its name. So does one it saves in the registry, or in a README that is to get the
  `spec-audit:` line, before the verb writes there; a registry then keeps both rows. Its own refusal is check 122:
  no README, a run that is not finished (go on with `--resume`), no index generator, an anchor that cannot
  authorize a folder the default branch does not hold, an unfinished merge, a git or hook refusal. A stop
  before the commit gives back what the verb wrote, each file only while it still holds those bytes, then the
  index and the branch, and touches no other file. A view comes back with the line endings git gives it.
  Where another process changed one of the verb's own files, moved the branch or held git's index lock, the
  last line opens `could not put back`, says which, and names the tree and the index as found. A stop after it undoes nothing: the last line names the commit
  and whether it was pushed, and the same command goes on from there. Where the build is opened for the
  first time under `authorized-by: prompt` and `## The prompt` of its record quotes the owner asking for the
  spec audit, it writes the dated `spec-audit:` line; any other such ask prints `spec-audit — not taken` with
  the reason, one in words another session wrote among them. It takes no `--waive`: a run with a directive to waive commits its folder by hand and calls
  `--preflight`.
  `--open-build <slug> --attended` is the same opening for an owner who asked to attend
  (`TOOL-aProppedDoor-3`). It takes no `--keepalive-id`, and after the preflight it goes on in the same call:
  it commits the run record, pushes the branch where `ANCHOR_SCOPE` is `published`, holds the run
  `--until attend`, commits the held record and prints the owner's command. A stop between the preflight and
  the hold leaves a live run, and the last line says so with the `--hold` call that finishes the work. With
  no runtime kit installed the flag is refused, since nobody could write the owner's record.
- `--phase` — writes a phase and its witness. Without it the vocabulary is decorative: only
  `--preflight` and `--close` ever wrote one, so every member between them entered the file only by
  hand-editing an artifact this kit calls generated. A move past a step exit is held, before anything is
  written, while an owner gate at that exit reads `held` in the loop kit's breakpoint list, or while
  that kit's phase map refuses either phase; the refusal names the gate and the act that releases it,
  as at `--close`. Where the loop kit does not resolve, nothing is read and the move goes on.
  The move into `BUILDING` is the build's Design exit: under `design.coverage` `refuse` it is refused, check 19,
  while a design clause of the build is carried by no spec or carried wrongly, or a unit's coverage reading is
  missing, naming the first finding and `design.coverage`; `warn` and `off` read as at `--dispatch`, and so does
  a `--design-exit` of any exit but 0 and 1, which is refused.
  The hand-off is graded there too, over every unit of the roster whose spec exists and is neither `CLOSED` nor
  `WONTDO`, by `design.handoff`: `derived-ready` refuses a unit that grades THIN, FORKED or UNCARRIED;
  `ready-plus-audit` refuses those and a Tier-2 unit with no spec audit pinning its current revision, or one that
  reads `blocked` there;
  `status-and-tier` refuses THIN alone. A `DEFERRED` unit is graded too. The refusal, check 19, names the unit, its
  state, the value and the remedy.
  While the owner attends, by `handoff.py owner-question` asked with the run's session and lease start, each held
  gate is also written as a `decision` row
  ending ` · asked live · withheld policy`, and `owner question — asked live · <item tag> · owner-gate` prints
  before the refusal: put the question to the owner now. The owner's record releases the gate, never an answer
  the run writes: a confirmation where `attendance` places it, else a disposition record naming the tag.
- `--park` — records a decision: the question, the reason, and either the run's own pick, `--pick
  "<resolution>"`, or the class that withholds it, `--withheld <class>`. Refused on a terminal
  record, and with no run-state file: a park minted for a run that never started records nothing
  about a run. **A fork is recorded THROUGH THE VERB, and the run continues.** Not noted in prose,
  not left for the wrap-up to notice: `--park` is what a gate reads. The classes, and what each
  withholds, are the closed list under the protocol's "What still waits for the owner"; every other
  fork is picked. While the owner attends, the same door asked with the run's lease start, a park is held
  for them: `--pick` is refused, neither flag writes
  the row ` · withheld policy`, and `--withheld <class>` is admitted as always. An open row that holds a unit never ends the build in a hand-off: the run files an
  ask, defers that unit against it by `--rescope --act defer`, and lands the rest, also where EVERY
  remaining unit waits on such a row. A held unit the carry-forward term cannot carry takes the
  partial-build row of `UNATTENDED-STOPS.md` §15's close-decision table. Two cases do hand off under
  `owner-decision`: the landing itself needs the withheld act, or a `policy` row holds the whole
  build. A park that is not a no-op REFRESHES first: it lists the commits on the advertised tip in
  neither BASE nor HEAD that touch the build's README or a declared write, and records
  `refreshed-at` — the tip and the count, `unlisted` for a tip this clone lacks, or `unobserved` —
  never refusing and never fetching.
- `--brief` — records WHAT a build pass was handed: the unit, and the hash of a TRACKED brief file,
  through `park()` as a `history` kind. `--status` reads it, grading each unit's LATEST row.
- `--propose` — writes a PROPOSAL: an amendment a run would make to the playbook it is following,
  joined to the step that provoked it. Nothing blocks on it, and it is not an edit: a run that
  rewrites the checklist it is graded by has no rules left. It reuses `--park`'s newline, separator,
  bypass and terminal refusals over the new step field, and its exact-line idempotence — with the
  step inside the identity, so one amendment at two steps is two rows.
- `--refused` — records a REFUSED item, the default failure route: `--refused <slug> --item <tag>
  --key <instance key> --reason <text>` writes one `refusal` row through `park()`, the key in the step
  field, a `history` kind nothing blocks on and the owner is not asked about. It shares `--propose`'s
  field guards, terminal refusal and exact-line idempotence, and records nothing unless the loop kit's
  position engine holds the tag as one the composition declares and the key as that tag's instance
  shape. `--plan` then prints the frontier on a `frontier:` line beneath `next:`: the unwitnessed items
  of the build's step whose needs are witnessed, the refused instance still among them.
  Beneath `frontier:`, `--plan <slug>` prints the build's breakpoints, the loop kit's
  `breakpoints.py list` verbatim (`TOOL-dDeclaredLoop-19`), its `review.design` read at the default-branch
  side of the run-state file's pinned BASE and every other key at the landed revision, so a landing under a
  live run changes no review of it (`TOOL-dIndexedDesign-3`): one
  `breakpoint: <name> · <before|at|after> <item tag> · <reviewer|owner> · <cause>[ · <release>]` line each,
  the reviews `review.<stage>` places, the owner gates `autonomy` and `attendance` place, each `review.breakpoints`
  member, and under `decisions.major = "author-owner-ratifies"` the owner item at `item.build.ratify`
  where a tracked spec carries a fork resolved `(agent, <date>, delegated)`. An owner line's release is
  `authorization`, `held`, `released <record> <word>` or, for a gate `attendance` places, `confirmed <record>`,
  and `passed before placement` on each owner gate
  of a build whose README's first commit does not contain the loop kit's placement of the module
  (`TOOL-dDeclaredLoop-53`), which no hold reads as `held`. Under an `attendance` value that adds an
  interaction, a `breakpoints: attendance · <value> · adds <members>` line follows the breakpoint lines, before
  any `breakpoints: held` line, naming each interaction still a stand-in (`KICK-dKeptSession-17`); no hold
  reads it. Before that line `breakpoints: confirm · <tags>` names the gates that wait for the owner's
  confirmation: `lifecycle.py attend <slug> --confirm <tag>` alone releases them, never a disposition record,
  and check 82 prints that line and the one that waits for it (`TOOL-aProppedDoor-3`). Beside an owner gate reading `held` where no
  commit adds the build's README under the memory root, a last `breakpoints: held · no commit adds <path> ·
  root from <conf>` line names the path looked for and the conf its root came from, `.unattended.conf`,
  `.memory-tree.conf` or `default` (`TOOL-dDeclaredLoop-64`, `TOOL-dDeclaredLoop-75`); no hold reads it. Fire a review line through `--trigger` with its
  cause. None print under `--paths` or `--framed`, nor where the loop kit does not resolve.
- `--repaired` — routes each repair of a handed fact a role's return declares, and files the ones the policy
  key `roles.on-contradiction` sends to the producing build (`TOOL-dFurnishedOrders-7`): `--repaired <slug>
  --return <file>`, the slug the build whose role returned it. The roles kit's `handoff.py route-repair` reads
  and refuses the return, and one route line prints per repair. For an `ask` route the verb files one LOW ask in the
  producing build's `BACKLOG.md`, with its SEV and KEEP rows, through the auto-filers' one backup, write,
  read-back and rollback, then re-renders the views and stages both. Its id is minted in the producer's own family. A second repair of
  the same fact with the same finding prints `reused <id>` and files nothing; one with another finding files one
  ask carrying both and prints `route route-back · re-offer never`, naming the producer. With `ASKS_CMD` blank it
  prints the rows and writes nothing. A `route-back`, `driver` or `owner` route files nothing: record it with
  `--refused`. It exits 1 where a repair was refused, naming why.
- `--attest` — **the two agent-attested items have a VERB, and it is the only way to write one.**
  `--attest <slug> --item <item> [--value <text>]` derives the record key so no operator spells
  one, and REFUSES a machine-checked item by reading its declared CHECKER — so a project
  declaring its own agent-attested extra gets the verb and one renaming a machine item gets the
  refusal. Before it existed the keys had no writer, which made `--abort` — the sole documented exit
  from a wedged run, requiring both — reachable only by hand-editing the authored region of a file
  this kit calls generated. The verb removes the hand edit, not the trust assumption
  `UNATTENDED-PROTOCOL.md` §9 states.
- `--record-piece` — writes one leg's verdict for one PIECE into a tracked record joined to that
  piece by content hash. It reuses `--park`'s newline, separator and bypass refusals and its
  exact-line idempotence. The writer takes a records ROOT rather than a slug, and `--records-root`
  reaches it BEFORE the slug and run-state checks — so the attended path calls the same function with
  no run at all, which is what makes it a second CALLER rather than a second implementation. Without
  that flag the verb resolves a slug and requires a run-state file. An earlier revision of this line
  called the verb "unattended-only", which contradicted its own first half and the code.
- `--record-set` — writes one leg's verdict for the WHOLE set of pieces, over a hash list, sorted in the C
  locale, naming which pieces it covers. That population is the one a per-piece review structurally cannot
  see, and a verdict not naming its members cannot be re-checked.
- `--plan` — takes its unit SET and its ORDER from the GENERATED units region, which is why its
  "next" and `--status`'s are the same unit by construction rather than by coincidence. It prints
  each unit's id, status and the build method's M2 classification, and names the next one. It
  COMPUTES that vocabulary and does not define it; M2 does. It reads the SPEC FILES for two things
  the region cannot carry: that classification, and the two `NOT A UNIT` conditions, since a file
  with no parseable status header has no rendered row to appear in. A region that is absent OR
  malformed is a named refusal, never a fall-back to the older spec-derived listing. It still joins
  the build README's AUTHORED roster pair against the tracked specs, so a planned unit nobody has
  specced is reported as MISSING — that question cannot be answered from a region rendered out of
  the specs that exist. A trailing `--paths` swaps the padded table for TAB-separated rows carrying
  a FOURTH field, the spec path this verb already resolves per unit and otherwise discards, and a FIFTH,
  that spec's header rev, each empty for a unit no tracked spec defines; the two `NOT A UNIT` diagnostics
  are keyed on a filename rather than an id and stay padded in both modes, so a caller splits on TAB and
  skips any line with fewer than four fields. The `roster:` and `next:` lines are unchanged, which is
  what makes one `--paths` invocation the resume path's single source for both "which unit is next" and
  "where is its spec". A `spec-disposal:` line sits between those two, carries no TAB and holds the value
  a caller copies as `disposal`. A build with a live run gets one more line there, above `next:`, with no
  TAB either: `start:` names the units a run may start now, at most two in flight, then the ones in
  flight, then `held:`, the first ready unit kept out and why. It names and does not decide: `--dispatch`
  runs every refusal of its own. The `next:` line is the loop kit's position engine's, `position.py
  <slug> --next-line`, handed this verb's rows, the first undecided ask, each `parents:` or `depends-on:`
  build's derived phase, `RESUME_STALE_BOUND` and the owed park sets in `GOV_POSITION_STATES`. It names the
  LEAST-ADVANCED unit, a unit's step read from witnesses — its pass commit and acceptance record, the
  bar's `gates-run` tip, the remote-tracking tip — and never from a typed status word, so a MISSING,
  THIN or FORKED unit beside a READY one takes the line and the loop holds on it. A build whose
  least-advanced unit is built and waiting on its bar prints the terminal shape, or the ask's where one
  is undecided; any answer the five shapes do not carry prints `none - <answer>: <reason>`, a
  stale remote-tracking tip among them, which no reader matches as an all-clear.
  SEVERAL SLUGS may be given, and the single-slug form is then byte-identical to what it always
  was, because the framing appears only for two or more. Each build's output is opened by
  `unattended-plan-open: <slug>` and closed by `unattended-plan-rc: <slug> <rc>`, and each runs in
  its own subshell, so one build's refusal cannot colour the next and the caller still sees a
  per-build status it could otherwise not recover from a summary. It exists because this kit's own
  gate leg grades this verb's output across many builds, and one driver launch per build was the
  largest single item on the bar's longest leg.
  `--framed` asks for that framing at ANY arity, including one slug. It exists because deriving the
  format from the slug COUNT gives a caller two output shapes for one verb: a frame-reading caller
  handed a single-build corpus finds none of the lines it parses and reads the run as having graded
  NOTHING. Without the flag the one-slug form stays byte-identical to what it has always been.
- `--check-specs` — `--check-specs <slug> <unit> [<unit> ...]` makes `--dispatch`'s five spec-file
  refusals, MISSING, THIN, a malformed `order` verb, an unreadable consumes-from line and a
  consumes-from cycle, over the build's tracked AND untracked specs, through the same functions
  `--dispatch` calls and in the same words, under check 49. It needs no run-state file and writes
  nothing in the worktree. It grades each named unit and then the build's edges once, printing every
  refusal it finds rather than the first, and exits 1; clean, it prints one line naming the units and
  exits 0. Two kinds of spec that may be committed are named on a line of their own, in place of that
  clean line and with the exit unmoved: one that grades FORKED, which `--dispatch` holds until each open
  fork is resolved, and one that reads DEFERRED, which `--dispatch` refuses until it is set back to
  INPROGRESS. No unit given is check 14, and an unreadable fork cutoff, check 86, stops it. It is what the
  spec stage runs before the spec commit, so a spec defect is refused while its author can fix it. It
  does not make a refusal `--dispatch` reads from run state, the README or the whole tree.
- `--status` — ONE status line, then the position engine's `position —`, `unit —`, `next —` and
  `interrupt —` lines for the slug. The status line is opened by `unattended: <slug>`, with every
  field after it joined by ` · ` in the order this entry names them. The phase, the witness and the next unit print on every line:
  `phase <phase>`, where a LANDED an owner's hand-off made, derived or settled, reads
  `LANDED (attended)`, any other derived LANDED reads `LANDED (derived: <sha8> on <ref> at <tip8>)`,
  and a LANDING the derivation explains reads `LANDING (not on the remote: <reason>)`;
  `witness <sha>`, the sha reading `NONE` on a record that names none, which the verb then refuses;
  and `next <unit>`, the position engine's least-advanced unit, or `(no non-terminal unit)` where the
  build is terminal, every unit is deployed or the engine does not resolve. Every other field is OPTIONAL and prints only under the condition named
  beside it, so a record none of them applies to prints only the fields above. Between the witness
  and `next`: `halt-code <code>` when the record carries one, then `spec-audit <date>` when it pins
  one. After `next`, in order: `parked <n>` when owed parked rows exist; `noted <n>` when rows the
  owner is told of but owes no answer to exist; `STALE briefs <n>` when a unit's latest recorded
  brief no longer hashes the same, then `briefs gone <n>` when its file is gone; the resume tick's
  `resume-tick <n> attempt(s), last <stamp>` when its sidecar for this slug holds a line; and
  `orphans <n>` when the process ledger names one (`UNATTENDED-STOPS.md` §14, nothing killed). Then
  the two verdicts, the optional fields that print on a pass as well as on trouble, each on exactly
  the records whose `--resume` would run its check, because a report silent on a pass cannot be
  told from a verb that never asked. The pinned-asks verdict prints on every record that pins
  `asks`, a pass included, since `--resume` runs check 73 above every row of its matrix, and reads
  `asks as pinned` or
  `asks moved at HEAD, check 73 refuses a resume: pinned [<pin>] at HEAD [<now>]`. The
  holder-worktree verdict follows it, printing when the record carries `lease-utc`, its phase is not
  terminal and it is not a LANDING the landed log observed, which are the records on which
  `--resume` reaches check 58, a pass included, and reads `worktree holds the run`,
  `worktree not the run's, check 58 refuses a resume here: <where>`, or
  `worktree unanswerable, the record names no run branch`. Both read through the predicates the
  refusals use, so neither refuses anything here. LAST,
  `keepalive <id> present|absent in the harness listing at <utc>` from the stop-guard's newest
  sidecar line, whatever its phase, when the record names a keepalive id and that line exists. The
  status line stays ONE line: a field joins it or does not print, and the engine's lines follow it.
- `--audit` — one line per unit whose dispatch rows at their newest anchor, taken together, are still
  open and whose spec is neither terminal nor deferred (DEFERRED, with its latest rescope defer row
  after every dispatch row naming it): how long the TREE has been idle (newest write, newest commit)
  and `PROGRESSING` or `STALLED` against `UNIT_STALL_BOUND`, a
  `STALLED` line followed by one remedy line. Read-only; the idle-wake runs it. It cannot see what
  the unit is doing or whether a process is stuck — its figures are properties of the tree. After
  the units it prints one line per open REGISTERED task: its heartbeat path, `last-beat <s>s ago`
  or `none`, and `PROGRESSING` or `STALLED` against `TASK_STALL_BOUND`, a `STALLED` line again
  followed by one remedy line — or `no heartbeat-bearing tasks registered`. A heartbeat that exists
  and cannot be dated is check 51; one not written yet is graded from its registration.
- `--wake` — `--wake <slug> --keepalive-id <id>`, the tick's first act, one line, exit 0:
  `unattended-wake: <slug> · HEALTHY|FULL · [<reason> · ]tasks <n> open · cadence <c>`. The
  reason, first to hold: the phase, then `--resume`'s (`abandoned`, `asks moved`,
  `worktree`, `holder`, `lease`, `claims unread`, `claim` where another session holds it,
  `orphans`), then `--audit`'s (`clock probe`, `tree idle`, `task probe`, `task stalled`), and last
  `claim` where a due claim did not renew; each sufficient, not necessary. Where a due claim is the
  only thing left, it renews that claim through `--beat`'s write and reads `HEALTHY` once it lands.
  `<c>`: `KEEPALIVE_INTERVAL`, or `undeclared` when it is blank.
- `--register-task` — `--register-task <slug> --task <name> --heartbeat <absolute path>`, run by
  the STARTER of a background task BEFORE it starts it: the main loop for an `Agent` or a background
  leg, a brief's author for a unit's own long command. It appends one row to the per-slug sidecar
  `tasks.<slug>.tsv` under `<git-dir>/unattended/`. A task beats by writing its heartbeat file; a
  leg or a suite beats by its own output log growing, so that log can be the path. It refuses a
  name or path carrying a tab or a newline, a relative path, a name still open, a missing run and a
  finished one. NOTHING ENFORCES IT: a background task nobody registers stays invisible to `--audit`.
- `--release-task` — `--release-task <slug> --task <name>`, when the task ends, so `--audit` stops
  grading it. A name with no open registration refuses; a released name may register again, and
  its newer row is the one graded.
- `--liveness` — key: value lines and one verdict for an OUT-OF-SESSION reader: the phase, the
  lease, whether the recorded pid exists AND is the leased process (image and start time, not the
  number alone), seconds since anything moved, the last recorded stall, `TERMINAL`, `ELSEWHERE`,
  `FINISHED-UNSTAMPED`, `HELD`, `UNBOUND`, `STALE` or `LIVE`, then the `stale-bound` it was graded
  against and the `holder-ref` a worktree must have checked out. Read-only; the stop-guard, the
  stall-recorder's readers and the resume tick call it rather than deciding for themselves. It
  cannot see what the session is doing or whether a process is hung — existence is not progress.
- `--resume` — re-enters the run from the run-state file; must agree with `--status`. With
  `--keepalive-id <id>` it applies the resume matrix: the holder's own id writes nothing, while a
  take-over, `--replaces`, the holder's restarted process and a pushed landing not yet observed
  re-record keepalive, session and pid and stage the record; refused on a recorded terminal, and on
  a record `--settle` marked `abandoned`, whose next run `--preflight` starts.
  Where `RUN_CLAIMS` is `on` the holder reads its claim on the remote on every call and renews it when
  due, a claim another session holds is check 108 for the holder and check 107 for a take-over, and
  `--replaces` and the landing re-bind write their new keepalive into it (`UNATTENDED-STOPS.md` §7).
  `--scheduled <held-at>` marks it as the restart a DURABLE schedule issued. It refuses, numbered
  and before any write, unless the exact hold that schedule was filed for is still the record's
  state, and on success the take-over runs unchanged, still requires the session's own
  `--keepalive-id`, and writes `scheduled` rather than `manual` on its history row.
  `UNATTENDED-STOPS.md` §8 and §11 are the contract.
- `--close` — evaluates the DoD set, blocks on any unmet item, records any override. The only writer
  of `LANDING`, and it runs BEFORE the landing it authorises, so it cannot observe one. It judges
  every item but `gates-green` BEFORE the bar, and where one is unmet it prints each unmet item with
  its remedy, then `unattended: --close refused before the merge bar — <n> Definition-of-Done item(s)
  above are unmet, so the bar did not run and gates-green was not judged; nothing was written`, and
  exits 1 with no `gates-run` fact. Where all are met it runs the bar, then judges every item again
  (`TOOL-dLeanLanding-4`); a close that overrides `gates-green` judges once. Its bar is
  bounded by the pinned backstop, and `gates-green` names each other way a bar ends as what it is: a
  TREE MOVED exit is run once more, and a HOST exit or a kill before the bar acquired the repository
  prints a `hold ·` line rather than reading as a red leg. Under `primary` it prints `--park`'s
  refresh before the DoD and records `refreshed-at` only with a met DoD's writes. It resolves its own
  node again, at BASE before the anchor round-trip and at the advertised tip after it, and on a
  `landing` hand-off node it refuses any override and, with the DoD
  met, writes the bar's facts and refuses, naming `--handoff <slug> --code owner-landing`.
  Where `RUN_CLAIMS` is `on`, before any item is graded, a run that does not hold its claim
  on the remote is check 108 and a claim that cannot be read or renewed is check 109: a close
  that lands a claim it never read is a double landing.
  An owner breakpoint the policy file places holds the close before the anchor round-trip, check 82,
  while its `breakpoint:` line reads `held`, naming each item: park the question with `--park <slug>
  --item <tag> --reason <question> --withheld permission`, hand over with `--handoff <slug> --code owner-decision`, and the
  owner's disposition record whose `Item` is that tag releases it at the next `--close`. A list that
  refuses is relayed through the same check; where the loop kit does not resolve nothing is read.
- `--authorization` — `--authorization <slug>` grades `authorization-reachable` alone, by the arm
  `--close` grades it with, so it answers what the close would from the same tree. Run it after any
  merge of the remote's default branch into the run branch, mid-build included, and under
  `in-place` between the lander's `--prepare` and `--close`: a merged-in check can refuse a README
  pinned at BASE, and the close reads that item before its bar but only at the close. Met prints one
  `authorization-reachable — met` line and exits 0. A README refused at a derived BASE prints the
  numbered refusal, then one line naming the two exits — rotate by `--abort --code
  repo-state-out-of-mandate` and a fresh `--preflight`, or `--park --withheld permission` then
  `--handoff --code owner-decision` — and exits 1. A predicate that never reached the README, the anchor or the base
  derivation refusing, prints that refusal and `not evaluated` with no exits, and exits 2. It
  writes nothing to the tree, the record or the remote, and grades no other Definition-of-Done item.
- `--spec-run` — `--spec-run <slug>` says whether the build's run is a spec run, by the test the carry-forward
  term asks: at the pinned `base:` the build holds an open ask of its own and an authored unit nobody specced.
  One line, `spec-run — <slug> · yes|no|unread · <why>`; exit 0 yes, 1 no, 2 it cannot be read. It writes
  nothing. The loop kit asks it for a landing past an unbuilt parent (DEPL-dShippedRelease-106), beside the
  unit rows, which it does not read.
- `--landed` — an OBSERVATION rather than a claim, guarded on the RECORDED phase. It accepts a record
  only at `LANDING` and re-observes the anchor. Under `primary` it is the one writer of `LANDED` and
  refuses unless HEAD is an ancestor of the tip the remote advertises; where `LANDER_MARKER` is
  declared it ALSO refuses unless the marker's commit is on that tip and the witness is that commit or
  an ancestor of it — containment, not equality, so a `--no-ff` landing stamps from the run worktree
  and an earlier landing's marker does not. Under `in-place` it writes nothing to the tree: `LANDED`
  is DERIVED from the advertised tip (`UNATTENDED-STOPS.md` §12), and the verb prints that derivation
  or refuses, numbered. It does
  not refuse the default branch: the mandated lander refuses every other one, so landing happens
  exactly where that guard would otherwise fire. It READS THE REAP BACK: the newest line of the
  stop-guard's sidecar carries the harness listing of the cron store, and the verb compares the
  recorded keepalive id with it before the anchor round-trip. Two refusals — the line is post-close
  and still names the id (reap it, end the turn so the listing is recorded again, re-run), or the
  newest line predates the close, so the check could run and has not (end the turn once; the
  stop-guard blocks a finished-and-unstamped stop and continues you). A post-close line without the
  id prints `keepalive-reaped: checked`; no sidecar, or no recorded id, prints `unchecked` with the
  reason and lands. It parses nothing beyond a substring test for the id, and it does not check that
  the id was ever this run's job. Under either mode it writes no lease: the build lease stays `live` until
  `--deploy unlease`, so a node that finds the holder gone can take the build over and finish its walk
  (DEPL-dShippedRelease-4), and where `RUN_CLAIMS` is `on` its last line, `next: --deploy run <slug>
  <sha>`, names that walk, or, with no loop kit beside the driver, the lease release that ends the build by hand.
  On both success exits, with `RUN_CLAIMS` `on`, it posts one `landed` message, subject `landing
  <slug>` and the landed sha as its body, to each build the loop kit's `loop_transition.py dependents`
  lists as naming the slug in `parents:`, printing each post's line; a failed post, or a dependents
  read that does not answer (one `NOTE — no landed notice` line), never moves its exit
  (KICK-dKeptSession-7).
- `--rescope` — records an AMENDMENT to the build's own scope: `--act retire|supersede|add|defer`, the
  unit as `--item`, an optional `--successor`, and a reason. M3 delegates that scope and M2 names the
  first three acts; this verb is the record. `defer` sets a roster unit aside against an open ask so
  `build-complete` can carry it forward (`UNATTENDED-STOPS.md` §15); it refuses `--successor`, and like
  `retire` and `supersede` it is owed to the owner at the wrap-up. It RECORDS rather than acts: a row derived from the change it just
  made is a summary, and a check comparing the two confirms the driver instead of
  checking it. Nothing forces the call to precede the edit, so the row is a declaration in shape
  rather than in enforced ordering: the pair catches an amendment made with NO record, never a
  truthful-looking row attached to a different edit.
  With `--flow <tag>` it records a change of the build's own FLOW instead (TOOL-dDeclaredLoop-28):
  `--act add|amend|exclude|supersede`, the proposing unit as `--item`, the row file as `--row` on every
  act but `exclude`, and a reason. The loop kit's `adapt.py propose` makes every check of the proposal and
  writes its change record and its `rescope · flow` row; this verb stages the run-state file, and any
  refusal of that verb is its one refusal, naming the verb's first line. The change applies, waits for
  the owner or is refused at the build's next step boundary under `flow.adapt`.
- `--fork-state` — `--fork-state <slug> <unit>#<F-id>`, who decided one F-item of a unit's section 8, read
  from the unit's tracked spec: `agent` or `owner`, the resolver of its first conforming mark; `open` where it
  carries none, or its fork record does not hold; and `absent` for no such unit or F-item, or a spec dated
  before the memory tree's `FORK_ITEM_CUTOFF`. One word on stdout, exit 0; exit 2 for an item of another shape,
  exit 1 for a slug that is no build-folder name. It writes nothing. The loop kit's `placement.py place --late`
  asks it whether an owner's answer came after the run had decided.
- `--dispatch` — records the WRITE-SET DECLARATION a concurrent dispatch owes: `--pass <unit-id>`
  and `--writes`, which takes every path up to the next flag: a whitespace-joined value splits into
  its paths, and the flag may repeat. The build method requires two path
  lists written down before two passes run together, and until this verb nothing read one. It decides
  two of that condition's three clauses — the intersection test, and the shared-record refusal in
  BOTH halves, so a generated index alone is accepted and only the index TOGETHER WITH its generator
  is refused. The third clause is a judgement about meaning and is refused as undecidable rather than
  faked. A DECLARATION IS APPEND-ONLY: every call parks its own row at the current
  anchor and nothing rewrites, supersedes or retracts an earlier one, so a re-declaration of the same
  unit is ACCEPTED whatever its relation to the row before it — wider, NARROWER, or disjoint. A pass
  that discovers it needs fewer paths than it declared says so, and both rows stand. M6 sanctions
  several pass kinds per unit, and a later row is read the same way whichever it is. What the verb
  REFUSES is overlap with a SIBLING pass still open, the disjointness question it exists for and the
  one thing here that is unchanged; a unit's own rows are never siblings of each other.
  A declared path that an effective generated output covers, a kit's `[[generated]]` row or a `GENERATED_INDEXES` pair, is left out of that comparison on either side, because every pass may rewrite one and `--check-commit` admits it undeclared; the call names its own such paths in one stderr note, and its row still records them and the generator pairing still reads them.
  A `--writes` path in a spelling git does not use, with a backslash or differing from a tracked path in letter case alone, is refused with git's spelling named.
  A pass of a unit whose spec is CLOSED or WONTDO is not a sibling: it reserves nothing, and a later pass for such a unit reserves its paths only once its spec is set back to INPROGRESS. A pass of a deferred unit, whose spec reads DEFERRED and whose latest rescope defer row follows every dispatch row naming it, is not a sibling either, until the unit is dispatched again.
  A unit whose own spec reads DEFERRED is refused under check 49, with a defer row or without one, before any slow check and before anything is written, because the write gate would deny its builder: set the spec back to INPROGRESS, then dispatch it again.
  Once its row is staged it gives the orientation card this build's route, once for each build: where this
  session's card does not route the build, it runs the kickoff check script's `--card --append` with this unit,
  its spec and the build's README as the brief. A route that cannot be written costs one stderr line with the
  reason, and the dispatch stands. A later unit is admitted by its dispatch row and needs no append, except where
  a spawn's marker names an `item=` tag, whose unit must stand on the card.
  The Design exit is read here for this unit, after the FORKED hold below. Under `design.coverage` `refuse`,
  its spec's own finding, a clause carried stale, dropped or in conflict, or a coverage reading its revision
  owes and lacks, is refused at check 49 naming the first one and `design.coverage`. Under `warn` each prints
  as a `WARN` line and the dispatch stands: file the ask the line names. Under `off` nothing is read, and it
  says so. A coverage that cannot be read refuses, and so does a `gen_build_index.py --design-exit` that exits neither
  0 nor 1: the refusal quotes its exit and what it printed. Only a build the design view names is read.
  The hand-off follows in every build: `design.handoff` reads `derived-ready`, `ready-plus-audit` or `status-and-tier`.
  `derived-ready`, the default, admits a unit whose derived state is READY and refuses UNCARRIED;
  `ready-plus-audit` also refuses a Tier-2 unit unless a `spec-audit` record pins its spec's current revision, or
  only that audit's own fold moved it since, and one whose audit at that revision reads `blocked`, its verdict being
  `BLOCKED`, until the spec is revised and audited again; `status-and-tier` refuses neither. No value admits a THIN unit, and the
  FORKED hold below stands under all three.
  The refusal, check 49, reads `hand-off refused — <unit> · <state> · design.handoff <value>` and the remedy. A key
  or an audit that cannot be read refuses; `gen_build_index.py --audit-pins <build>` prints what each audit pins.
  A unit whose spec grades FORKED is refused at check 49, `run.on-owner-question` naming the next act. While the
  owner attends, by `handoff.py owner-question` asked with the run's session and lease start,
  that act is theirs whatever the key reads: each open F-item is
  written as a `decision` row on `<unit>#<F-id>` ending ` · asked live · withheld policy`, never twice, and
  `owner question — asked live · <unit>#<F-id> · fork` prints before the refusal. Put the question to the owner
  now, write their answer in the F-item as its mark, `RESOLVED (owner, <date>)`, and dispatch again.
  A pass's COMMIT is the one whose `Pass: <unit-id>` trailer names it; a commit with no trailer falls back to
  its subject, and `Pass: none` names no unit. After every cheap refusal and before the claim read it runs the DECLARED spec-token checker, `SPEC_TOKENS_CLI`, over the
  live tree: the checker's bar join grades LIVE specs, an unattended build closes each unit spec in the
  records commit after its pass, and this verb is the one point that sees a spec before its unit builds.
  Its packet join checks this build's packet alone, because a red in another build's never refuses here.
  It is started just before the open-pass reader and read after condition 1, because it costs a tree-wide
  scan: it runs beside the reader, a refusal between the two waits for it and discards its answer,
  and its own refusal still prints after every refusal above it — the order gate, the edge and hold
  gates, the path and shared-record refusals, condition 1 — each decided from the run-state file, the
  spec headers or `git`. It refuses on any red but a hit in another build's spec,
  which it notes and admits, because the bar's whole-tree leg still grades that build.
  It skips the run when its inputs match the last check it admitted for this build, keyed on the
  slug, the checker, the launcher and
  a digest of every file and git answer its last admitted run read,
  recorded under the sidecar root only when the tree and HEAD held still while it ran, and never for
  a run that checked a packet, whose replay would render it again; with no
  fingerprint it announces that the cache is off and runs the checker.
  On a miss it runs the checker's incremental mode, which reuses each live spec's findings from a
  per-spec cache under the sidecar root while that spec's own inputs hold,
  re-grades the rest and runs every cross-build join whole,
  so its output is the whole-tree run's but for that packet scope; a new generation of that cache goes live only where the key is recorded.
  One dispatch of a build at a time holds that cache, under a lock in the sidecar root; a dispatch
  that cannot take the lock says so, runs the checker whole and records nothing, and a dispatch
  breaks a lock whose driver is gone and whose checker has ended.
  A blank or absent key is an ANNOUNCED skip on stdout,
  never a silent pass. Where `RUN_CLAIMS` is `on` it reads the run's claim as the holder after every
  local refusal and before the row: another session's claim is check 108 and no row is written.
  A FIX PASS KEEPS ITS CHECK: `--fix-of <red>`, `<red>` one of `leg:<leg name>` or `acceptance`,
  declares the pass a fix of that red. The kit's `fix_keeps.py` derives the red check's own files:
  for a leg, every word of its manifest `argv`, `{prefix}` resolved, that names a tracked file, its
  gate script first; for `acceptance`, the check files (`*.test.sh`, a name ending `selftest.py`,
  `test_*.py`, a file under `fixtures/`) the unit spec's acceptance commands name. Every `--writes`
  path that covers or sits under a kept file is refused under check 49, after the per-path shape
  refusals and before the rework budget's draw and the row, so a refused fix pass draws and records
  nothing; so is a red of any other shape and a red the module cannot read, an unknown leg among
  them. On success one `fix-of` row records the red at the pass's key, a history kind, and a later
  `--dispatch` of that key without `--fix-of` is held to the same keeps, as `--check-commit` is: it
  refuses a staged kept file before its undeclared-path refusal. Both refusals print the route: a
  red check's own files change only through the tester, `gov-tester`, judging the red `spec-wrong`,
  which routes to Design as a new unit whose own `--dispatch` is no fix pass; for a leg they also
  name the `feature.<f>` targets of its `tests` edge, where a `code-miss` fix belongs. An empty keep
  set prints `fix-of: no kept file` and admits every path. A leg whose gate script is also product
  code keeps that file out of a fix pass too, so a code miss there goes to a new unit.
- `--review` — records ONE review round for a subject and reports what the loop is doing:
  `CONVERGING`, `CONVERGED`, `NON-CONVERGENT`, `CEILING` or `BOUNDED`. The round is an append-only
  `review` line in the parked region, a `history` kind, so it never inflates the count of decisions
  the owner must be shown. A round re-arms the loop only if its confirmed-blocker count is STRICTLY
  smaller than the round before — and a subject that is NOT the build slug, a spec audit, takes at
  most its spec bound before it exits `BOUNDED`, and the build slug, the closing diff review, its
  closing bound: both are policy keys, read by the loop kit's `review_bounds.py show` (one round under
  the default `review.design.rounds`, `review.max-rounds` under the default `review.follow-up`), and a
  round one past `review.max-rounds`, default 3, reads `CEILING`. Where that module or the policy kit
  does not resolve, the driver takes its four `REVIEW_*_DEFAULT` constants and says so on stderr; a
  bound the module refuses refuses the round, writing nothing. At a TERMINAL exit — `CONVERGED`, `NON-CONVERGENT`, `CEILING` or `BOUNDED` — on EVERY
  subject, spec subjects included, the round REQUIRES `--highs <n>` and `--minors <n>`, the confirmed
  HIGH and MEDIUM-plus-LOW findings standing at the exit, and writes them before the disposition.
  The build slug, and a spec subject before `SPEC_FOLD_CUTOFF` or under a blank one, write
  `blockers <b> · <EXIT> · highs <h> · minors <m>[ · disposition promote]`. On the closing diff
  review, the build-slug subject, a BLOCKER alone is promoted (owner, 2026-12-22): one fix pass
  repairs everything below it, or the run files it as an ask, before this call, so what stands is
  `--highs 0 --minors 0`. On a spec subject before that cutoff every finding is promoted (owner,
  2026-10-05), one unit per BLOCKER and HIGH and the MEDIUMs and LOWs batched into one unit, two
  only across disjoint write sets. `promote` is the ONLY value either exit can record. It is
  REQUIRED whenever anything stood,
  "because every confirmed finding there is promoted", and refused when nothing did, since it
  "promotes nothing, and the gate would read the row as owing a unit". `fold` is refused there, which
  "folds nothing: every confirmed finding is promoted, the MEDIUMs and LOWs batched into one unit or
  two". On this shape `fold` survives only as the reading of a row written before spec subjects
  counted their exits, which carries no counts. A record naming no value where one is owed leaves the
  gate inferring one from ids. A spec subject in a run preflighted on or after `SPEC_FOLD_CUTOFF`
  writes `blockers <b> · <EXIT> · highs <h> · minors <m> · folded <f> · promoted <p>[ · disposition fold|promote]`
  and also REQUIRES `--folded <f> --promoted <p>`. `f + p` counts findings, never units, and reaches
  `b + h + m`, more where the disposal adjudicated an UNVERIFIED finding. The disposition is DERIVED
  from the counts and stays the row's last field: `promote` when p > 0, `fold` when p = 0 and f > 0,
  absent when nothing stood, and a `--disposition` naming anything else is refused.
  `review.spec-audit.disposal` picks the rule past the cutoff: `by-nature`, the default, folds a LOCAL
  finding and promotes one that needs a new mechanism, and `promote-all`, the old rule, writes the
  same row with `--folded 0` and refuses `fold`. A row before the cutoff keeps its shape and its
  grading, which is why it holds neither count. The verb refuses a verdict or a disposition outside
  its closed set, a missing subject or count, a terminal exit missing either count or a disposition it
  owes, `fold` at a terminal exit its rule does not admit, `--folded` or `--promoted` anywhere but a
  spec exit past the cutoff, a sum short of the findings counted, a disposition or either count on a
  round that is not a terminal exit, and a round on a subject whose loop has already ended. Check 2
  reads a row of the first shape carrying both counts as owing `blockers + highs`, plus one for the
  minors when any stood, new non-WONTDO unit ids, and a row of the second as owing nothing on `fold`
  or no disposition and, on `promote`, one per blocker and high its folds cannot account for plus one
  for its minors, at least one, and reds a short sum or a disposition its counts do not derive; every
  other row keeps the floor of one.
  THE ROUND COUNT (TOOL-dDeclaredLoop-32) is blockers plus THIS round's highs: `--round-highs <n>` and
  `--round-minors <n>`, optional on every round of every subject and held to the canonical decimal,
  write ` · round-highs <n>` and ` · round-minors <n>` directly after `blockers <b>`, and a round
  recorded without them reads as its blockers alone. They are not `--highs` and `--minors`, which keep
  their meaning and their terminal-only refusal. Each subject converges at its TARGET count reading
  zero: `review_bounds.py show` prints `spec-target=` and `closing-target=`, each `blockers`, `highs`
  (plus round-highs) or `all` (plus round-minors too). The build slug also ends `NON-CONVERGENT` once its
  rounds before this one are past `flow.route-backs`, default 3; a spec subject takes no strict-fall
  rule and ends at its target or its bound. Every exit row recording `disposition promote` records
  its target before it: ` · to units`, or on the build slug ` · to asks` once `budget.py target`, read
  after the round's draw, answers `on-exhausted`. Check 2 reads a ` · to asks` exit as owing its floor in
  asks the build's `BACKLOG.md` gained since BASE, never unit ids.
  THE COUNT'S RULE (TOOL-dDeclaredLoop-20) is `review.findings`, read with the bounds: `blocker-high-own`, the
  default, owes the floors above; `all-own` one unit per confirmed finding, the promoted count past
  `SPEC_FOLD_CUTOFF`; `blocker-own` one per blocker plus one for the highs and minors when any stood. A terminal
  row under a value other than the default records ` · findings <value>` after its counts and before
  ` · to <target>`, the exit note names that value's clause, and check 2 computes the row's floor from the field,
  an absent one reading the default.
  THE IMPROVEMENT STEP (TOOL-aHonedEdge-3) comes before a round on the BUILD SLUG alone. Where the improve kit is
  installed, the verb asks `improve.py owed` with its derived BASE, and refuses the round while the answer is `owed`,
  naming the next command: nothing is recorded, no budget is drawn, and the review has to run again over the head that
  holds the step's commits. `--trigger` on the slug asks first, so that no review is paid for before it. The step is
  owed under `improve.close: every`, or under `opt-in`, the default, where the README at BASE carries `improve: <date>`
  and the owner asked, by the rule of `spec-audit:`. Run the command it names and go on from the steps that one prints; `improve.py settle <slug> --drop
  "<why>"` ends the step at any time. Any answer but `owed` lets the round go on, and all but the bare `not owed` print
  one `unattended: improve: …` line.
- `--trigger` — `--trigger <slug> --subject <s> --cause owed|opt-in|recommendation|placement [--pin <path>]...`
  fires ONE review (TOOL-dDeclaredLoop-20) and prints what its call takes, so no caller types a pin value. It
  refuses a cause outside `TRIGGER_CAUSES` and a subject whose review loop already ended, by `--review`'s own
  terminal predicate, and relays a review policy or pin that does not read. On the build slug it first asks for the
  improvement step, as `--review` does, and fires nothing while the step is owed; the step's line, if any, goes to
  stderr, so stdout holds the JSON lines alone (TOOL-aHonedEdge-12). It reads the four `review.dispose`
  keys through `review_bounds.py show` and the five pin values through `review_bounds.py pin`, refusing a
  non-empty `review.opt-in`. With a `--pin`, it runs the workflows kit's `review_pin.py` with one `--subject` per
  path and prints each line that prints with `"trigger"` and `"reviewPolicy"` added; with none, a diff
  review's call, it prints one line of `unclassed`, `twin`, `trigger` and `reviewPolicy`. `reviewPolicy` is
  `{findings, unverified, leftShift, blocks}`, `blocks` `yes` under `review.blocks every-review`, under
  `owed-only` when the cause is `owed`, else `no`. It writes no row: a non-round `review` row would hide the
  subject's terminal token. The build harness takes the `trigger` and `reviewPolicy` it prints. A finished run is
  refused, check 26, but for the subject `landing:<full sha>` where the landing record of that SHA names the build
  (DEPL-dShippedRelease-14): a landing is reviewed after it, when its run is over.
- `--recommend` — `--recommend <slug> --stage <s> [--reason <text> --verdict review|no-review]` scores ONE
  stage exit's review recommendation (TOOL-dDeclaredLoop-22), `item.<stage>.recommend`, and records Design's
  reason, `item.design.reason`. The SCORE form reads `review.recommendation` and
  `review.recommendation.source` through the policy kit, scores the stage from the build README's generated
  units region (`unarmed` for `plan`, `test` and `deploy`, which hold no signal source; `none` for `design`
  under `agent-judgment`; else `review` on any signal and `no-review` on none, the signals two or more units,
  a spec grading `FORKED` for `design` and a Tier-2 row for `build`) and binds it (`no` under `advice`, `yes`
  under `binding`, under `binding-above-tier` `yes` where a row reads Tier 2). It writes a score record
  through the record factory's `new recommendation` door under the build's lowest-numbered unit and stages
  it; a build with no unit gets the line and no record. The main loop calls it at each stage exit, Design's
  once the spec set is committed. The REASON form, `design` alone, writes the role's answer as a reason
  record answering the stage's newest score record. THE DECIDING RECORD is the score record under
  `signals-only` and for every stage but `design`; for `design` under the other two sources it is the reason,
  and the score line then names the spawn: the main loop runs `handoff.py render --role gov-spec-writer`,
  hands it the score line and one question, should this be reviewed and why, and records its `review` or
  `no-review` with the reason form. Where the deciding record reads `review` and binds, it prints
  `unattended.sh --trigger <slug> --subject <s> --cause recommendation`, `<s>` `<slug>-specs` for `design`
  and `<slug>` for `build`. It refuses, writing nothing, a stage outside the five, one of `--reason` and
  `--verdict` alone, a verdict outside the two, a reason for any stage but `design` or under `signals-only`,
  and a reason with no score record to answer; and it relays the policy reader's or the factory's refusal,
  or names the kit that did not resolve. It needs no run-state file and writes no row; the answer is
  recorded, never acted on, since the spec audit's opt-in is the owner's.
- `--fix-pass` — `--fix-pass <slug> --unit <id> --reds <n>` records ONE fix pass against a unit's
  acceptance, `<n>` its criteria still red after the pass, as a `fix-pass` row
  `reds <n>[ · <EXIT>][ · to <target>]`, a history kind like `review`. Its state is the review loop's
  over the unit's earlier passes, the count and the target both the reds, under `flow.route-backs`
  and the strict-fall rule, so an acceptance red that never greens records `reds 1` twice and the
  second pass reads `NON-CONVERGENT`. A terminal pass with reds standing records ` · to units` while
  the rework budget remains and ` · to on-exhausted` once it is spent, the build then ending as
  `flow.on-exhausted` says. It draws nothing: the dispatch before a pass draws it. A unit whose last
  `fix-pass` row is terminal takes no further `--fix-pass` and no `--dispatch`. It refuses a unit that
  is not id-shaped or a reds count off the canonical decimal, and relays a review bound or budget
  target that does not read. Check 2 reds a unit whose passes stay flat with no exit token.
- `--pay-leg` — `--pay-leg <slug> --leg "<leg name>"` runs ONE held leg a red-fix record of the run's
  range names `OWED` or `RED`, at `VERIFYING` or `LANDING` only (TOOL-dSettledFork-5). It runs the leg's
  manifest argv under the leg's ceiling, else `GATE_BOUND`, and writes one row to the worktree's gate
  ledger in the bar's own nine-field form, so `seen red-fix` then reads the record `SEEN` or `RED`. It
  exits 0 on a green run and when every record naming the leg already reads `SEEN`, which runs nothing,
  and 1 on a red one. It refuses, writing nothing, at another phase, a leg no record names, a leg the
  plain bar runs, and a tracked tree that differs from `HEAD` before the run or after it; a suite that
  exits 77 writes no row, the verb exits 77 and the leg stays `OWED`. It exits 2 where the leg could not
  be started, where `HEAD` or the manifest could not be read, or where the ledger row could not be
  written; it then writes no row and leaves the leg as it read. gate-guard.js grants the leg's
  suite for this command on its touched-kit conditions, and an owner's typed refusal withholds it.
- `--exhausted` — `--exhausted <slug>` ends a build whose rework budget is spent (TOOL-dDeclaredLoop-31).
  It reads `budget.py ending`, whose ending `flow.on-exhausted` names: `best-effort-ending`, the
  default, reads `land-green` where every unit not `WONTDO` is `CLOSED`, `descope` where some unit is,
  else `close-incomplete`; `park-for-owner` and `close-incomplete` read themselves. It parks ONE
  `decision · item flow.on-exhausted · reason ending <e> · spent <s>/<t> · open <ids> · pick <e>` row,
  owed at the wrap-up, with ` · withheld policy` in the pick's place under `park-for-owner`. It stages
  the row and prints the act that ending owes: `close-incomplete` files each open unit with
  `--rescope --act defer`, then `--abort --code budget-exhausted`; `park-for-owner` reaps the keepalive,
  then `--handoff --code owner-decision`, the row its parked decision; `land-green` and `descope` go on
  to `--close`, a descope first deferring each open unit against an ask. It prints that only the owner
  raises `flow.rework-budget`. A standing exhaustion row is printed and nothing is written, and a
  budget that is not spent, or a module that does not answer, is refused writing nothing.
  `--exhausted <slug> --by spend-cap` ends the build while rework budget remains
  (TOOL-dWellOiledMachine-990): it reads `budget.py ending --any-state`, skips the spent test, and
  parks the same row with the cause, which the spend-cap check named, before its tail: the row ends
  ` · cause spend-cap · pick <e>`, or ` · cause spend-cap · withheld policy` under `park-for-owner`; a
  `--by` that is empty or outside the closed set `spend-cap` is refused in fail 37 writing nothing. Once the
  budget is spent, a refused round or dispatch names `--exhausted <slug>`, or the recorded ending once
  the row stands. A hold under `owner-decision` whose exhaustion row reads `park-for-owner` is refused
  by `--resume` until the owner's newest disposition record of the item `flow.on-exhausted` names reads
  `continue`; it releases on `continue`, and on `none` the abort above ends the build.
- `--record-round` — `--record-round <slug> --subject <s> --audited "<ids>" --blockers <b> --highs <h>`
  with a repeatable `--finding <id>/<severity>/<nature>/<spec>[,<spec>]/<unit>/<rev>` and a repeatable
  `--sibling <unit>@rev-<n>`: appends ONE spec-audit round to the build's one tracked chain record,
  `<date>-build-<first audited id>-chain-rounds.md` in its `build/` folder, and stages it. It needs no
  run-state file, so an attended run takes the same route, and the record is append-only. The build
  harness renders this command as `chainRecord` on every hand-out past the disposal and never runs it:
  the caller commits the disposal's folds and specs, runs it, and commits the record. The round's
  number is the record's own, the last plus one and never the harness's `round`, and `--subject` is
  the generation, so a replay is refused. A row is a `local` or `new-mechanism` finding or a sibling
  edit, and a sibling edit counts as a fold. Before writing a byte it refuses a token outside its
  grammar, a slug with no build folder, two `-chain-rounds.md` files, a tracked record gone from the
  worktree, rows disposing fewer BLOCKER or HIGH ids than `--blockers` or `--highs` count, so a round
  whose HIGHs reached neither a promotion nor a fold is a refusal, and a `local` or `--sibling` row that
  never reached the tree: a unit no tracked spec carries, a rev below 2 or above the spec's header, or a
  rev with no Revision log entry. `--record-round <slug> --owner-stop <path>` records the owner's
  ruling that the chain has ended instead: it appends `round <N> · owner-stop · record <path>` on a
  round of its own, counted over every row of the record, and names a new record from the roster's
  first id. `<path>` is a tracked file directly under the build's `prompts/` folder, and the whole
  path, the memory root included, stays inside `[A-Za-z0-9._/-]`. No round flag sits beside it, and it refuses one given, a path outside that
  folder or that charset, a path git does not track, and a roster that yields no id for a new record.
  It does not check that the owner wrote the cited record: the row is evidence a reader opens.
- `--chain-verdict` — `--chain-verdict <slug>`: derives whether a spec audit's chain goes on from that
  record and the roster alone, and writes nothing. It prints one line, and every word exits 0:
  `unattended: chain <slug> · round <N> · <word> · reason <reason>[ · audit <ids>][ · override specs-audited <ids>][ · record <path>]`.
  The word is `CONTINUE`, `STOP` or `HOLD`, in the five ordered steps the build method's
  spec-audit section states, and the reason names the step: `unreviewed`, `clean`, `own-work`,
  `ceiling` or `open`. Ahead of the five, a last round holding an `owner-stop` row reads `STOP` with
  reason `owner-stop` and the cited record after `record`, naming no override, and `--dispatch`
  prints that record on its own line; an audit round recorded after the row takes the verdict back.
  On CONTINUE, re-invoke the build harness at the next `round` with `auditIds`
  the ids after `audit`, no `subjectRound` and no `subjects`, and dispatch nothing, because a folded
  spec is audited again. On STOP, dispatch the roster; a unit after `override specs-audited` is built
  from its spec as written and closes under a recorded `--override specs-audited`. On HOLD a second
  line prints the recipe: `--park <slug> --item spec-audit-chain-ceiling --reason <what stands>
  --withheld permission`, reap the keepalive, then `--handoff <slug> --code owner-decision --reaped <id>`, because `--hold` refuses that code; an
  attended run asks the owner. A HOLD stays the answer until the owner moves the ceiling or rules,
  and a ruling to stop is recorded by `--record-round <slug> --owner-stop <path>`.
  THE VERDICT IS COMPUTED ONCE, here: the harness renders the two commands and reads no set. Three
  policy keys answer, each reported by `policy.py get`, and with no policy kit each takes its kit
  default with a note. `review.spec-audit.disposal` is the rule above, its old value `promote-all`.
  `review.spec-audit.chain-stop` is `own-work` by default, with `clean-only`, the old value, reading
  only the clean stop. `review.spec-audit.chain-ceiling` is the round that holds for the owner, a new
  bound with no old value, and it is no `CEILING` state: that backstop counts one subject's rounds
  and this counts a chain's. Most chains end at round 2. A HIGH naming one older spec keeps the chain
  alive, because that spec sits outside the previous round's work. An empty set of HIGHs never reads
  as the own-work stop. A HIGH with no address is refused at synthesis: `tier2-review.js` holds it a
  tally fault, both counts go null, and the harness refuses the stated absence.
- `--check-commit` — `--check-commit <message file>`, run by the `commit-msg` hook on EVERY commit.
  It binds the run whose branch this worktree has checked out and is silent when there is none. A
  `Pass: <unit-id>` trailer must name an open dispatched pass, and the staged paths, less the
  run-state file, the unit's brief rows, the generated outputs and gen-region-only changes, are read
  against that pass's declarations. A path outside them that nothing holds is ADMITTED, with one line
  naming it. A HELD one is refused, naming its holder: a shared record, a path another open pass
  declared, or the generator of an index another open pass declared. Leave it out of the commit, or
  commit it once its holder has closed. `pass-tree.sh --merge` asks the same of a pass's branch, and
  refuses too an undeclared path the run's branch changed since the fork. No trailer on a subject
  naming an open pass is refused too, asking for `Pass: <unit-id>` or `Pass: none`. It also refuses a
  `Decided:` line outside the message's final trailer block, where git reads no trailer. It writes
  nothing; a `--no-verify` commit skips it, and check 23 still grades that pass at the close. An
  AMEND of a pass commit is graded too, and every undeclared path in it is refused, held or not:
  a `--dispatch` would anchor at the commit the amend replaces, which check 23 never grades.
  **WORK WITH NO RUN IS ASKED FIRST, run or no run on this branch** (`TOOL-aProppedDoor-5`). A commit belongs
  to each build whose folder it touches and each whose unit id stands in its subject or a `Pass:` trailer. For
  one opened on or after `RUN_RECORD_CUTOFF` with no live run, check 123 refuses a new file under its `spec/`,
  `build/` or `reviews/`, and a path outside every build folder that opening it may not write, an index passing
  by its name, and a path that reads again as it does where the branch left the default one, the registry with this
  build's row added included. Except under an in-place `LANDER_MODE`, a commit being made must read so where it left the
  local default branch too, since undoing what landed there alone is work. The run is read in the commit's own tree: none with no `RUN.md`; finished at `LANDED` or
  `ABORTED`, with `abandoned` set, or at `LANDING` or a hand-off's `HELD` once the last fetched default branch
  holds that record; else live, as is the run a commit itself ends. A merge of the default branch is judged by
  what the merge wrote, a path that reads neither as a parent holds it nor as git's own merge of the two gives
  it; any other merge and a `Red-fix:` commit not at all. A blank key asks nothing. A
  question git does not answer is said and passes, since the push asks again. So is one that needs the landed
  tip in a clone that knows no default branch: the note names the repair, and a run waiting to land reads live.
- `--check-pushed` — `--check-pushed`, commits on stdin, one per line, run by the `pre-push` hook over what a
  push publishes where `RUN_RECORD_CUTOFF` is declared. It asks check 123 of each, by its own tree and its first
  parent, so a commit whose hook was skipped is refused here, and work done while a run was live stays good
  after it. It prints one refusal per commit and the way out: a branch from what has landed, the run opened there,
  the commits picked onto it. Exit 1 refuses, and the hook then refuses the push as `work-unrecorded`; exit 2
  is a list that did not read, no commit on stdin among them, or a run whose landing this clone cannot tell,
  said and never taken for a pass.
- `--claims` — every run claim and lease on the remote, one TAB-separated row each: name, node or
  fleet tag, status, beat age in seconds and verdict, `live`, `stale`, `held`, `terminal` or
  `unknown`, sorted by name. The name is the slug of a build lease or a legacy claim and the tail
  of a unit or cadence lease; the second field is a lease's `fleet-tag` and a legacy
  `refs/gov/runs/<slug>` claim's `node`. `--with-key` adds a sixth field, the claim's key, a `k1:`
  key over its ref, `refs/gov/leases/<tail>` or the legacy one, and its run
  record's blob at the default branch's tracking ref (`k1:?` where that record is absent or the lease
  is a cadence run's; `-` where python or the loop kit does not resolve), and only that form spends
  the key's one python spawn; a driver released before the flag ignores it and prints five.
  Any other second word prints `claims — not read`, naming it, and exits 2, having read nothing.
  `claims: none` when there is none, and exit 2 with check 109 when the remote does not answer, never
  an empty list. Where `RUN_CLAIMS` is not `on` it prints the single line `claims: off`, exits 0
  and reads nothing, since no verb writes or reads a claim then; `git ls-remote <remote>
  'refs/gov/*'` still shows a leftover one. It takes no slug and decides nothing about who
  drives: `UNATTENDED-STOPS.md` §7 is what the verdicts mean.
- `--problems-for` — `--problems-for <item>`, the problems `--register problem` filed whose subject meets
  the item's seed, for the work order the roles kit cuts. It reads the seed paths on stdin, one per line,
  then every `refs/gov/problems/*` ref by one bounded fetch, afresh on each call. It prints one state line,
  `problems-for <item> · <state>`, and for a register it read the counts of records read, met, non-path and
  malformed; then one row per problem met, `- problem#<id> · finding · <subject> — <the body's first
  line>`, that line cut to 200 bytes, sorted by subject and then id. The state is `filled` where a row
  prints; `searched-empty` where the register was read and nothing met, an empty stdin included; and
  `not-installed: <why>` where it was not read, `RUN_CLAIMS` not `on` or a remote that did not answer, so
  an unread register never reads as one holding no problem. A subject meets a seed path when either is the
  other or holds it. A subject that is no path, a definition or a tag say, is counted `non-path`, and a
  record with no `subject:` line or no 12-hex id `malformed`; neither prints a row. It takes no slug,
  writes only this clone's private cache and the feed's sightings, and exits 0 in every state, or 2 for a
  missing item or one that is no tag. No record says a problem is resolved, so a stale one still prints.
- `--lease` — one lease of a build, a unit, a cadence run or a request: `--lease acquire|renew|release|take-over
  build <slug>`, `unit <slug> <id>`, `run <cadence> <period>` or `request <content key>`, the key twelve
  lower-case hex digits (PINNED) that `--request` printed, `--witness <sha>` on a renewal and
  `--as landed|aborted|withdrawn` on a release; `--lease flush` pushes this node's queued offline
  writes. `--lease acquire build <slug> --for draw` holds a closed build for a patch's draw on its budget, over
  its tombstone or, where the remote holds no lease of it, over nothing, refused `live-root` (exit 1) while its
  README on the default branch reads live and `no-root` (exit 2) where there is none. Any lease that is not over is
  refused `live-holder`, the caller's own and one released between two runs among them, and a remote that does not
  answer refuses it `offline`, since no hold is queued; it runs no overlap probe. `--lease draw build <slug>
  --row 'draw · <cause> · <item> · <spent>/<total>' [--after <tip>]` then writes that row and releases the hold in one commit,
  `lease — <tail> · drawn · epoch <n>`, and refuses `no-hold` (exit 1) a lease that is no draw's hold, `epoch-fence`
  (exit 1) one that is not at `<tip>`, the hold its caller counted the budget over, exit 2 any
  other row (DEPL-dShippedRelease-69, DEPL-dShippedRelease-30). Both are the acts of the loop kit's `budget.py draw`,
  which takes the lease, counts and ends it itself, so no other caller holds it around a draw. `--lease offer <kind> <name> [<sub>] --to <fleet tag>` offers an absent or `released`
  lease to one node for `leases.offer-seconds`, printing `lease — <tail> · offer <target> · epoch <n>`,
  and `--to <fleet tag>/<session>` to one session of it; inside the window every other node, and
  every other session of the named one, is refused `offered`. A tag `fleet.toml` does not hold, or
  a session half that is empty, `absent` or no legal segment, exits 2 before any read. Each reads
  the remote's leases, derives its row through the stops guide's `lease` column,
  writes by compare-and-swap and prints ONE line: `lease — <tail> · <act> · epoch <n>` (exit 0),
  `lease refused — <cause> · <tail> · <holder>` (exit 1; `live-holder`, `tombstone`, `epoch-fence`,
  `overlap`, `offline`, or an offer's `offered`, naming its target, and `terminal`), or
  `lease not written — <why>` (exit 2: no session, `CLAUDE_CODE_SESSION_ID` unset, empty or
  `absent`, at a holder act, `acquire`, `take-over`, `renew`, `release`, `offer` or `draw`, before any read,
  while `flush`, `prune` and `fence` run with no session; a bad segment, a level `leases.granularity` excludes, a refused policy key, a node with no `fleet.toml` row, a witness
  that records no transition and is no open question, or an offline write whose ref's newest queued
  line is no readable queued commit, `<tail> · queued commit unreadable; nothing queued`, nothing
  queued). An acquisition runs the overlap probe first.
  An acquisition of a request lease first reads `refs/gov/requests/<content key>` alone, one bounded
  `ls-remote` that fetches nothing: a remote holding no such record refuses it `no-record` (exit 1)
  and writes nothing, and a read that does not answer is `lease not written` (exit 2). Then
  `check_request_proof` fetches the record once, bounded, and proves it before any write
  (TOOL-dWellOiledMachine-57): its first-parent chain must hold exactly one `text ·` commit, the one
  `--request-publish` writes, whose `session` and `fleet-tag` are the root record's, both commits by the
  `gov-claim` identity, whose body hashes to its `text ·` digest and scans clean under `secret_scan.py
  payload request`, and whose `proof` recomputes. A miss prints `request — <key> · unproven: <reason>`
  (exit 1), the reasons `no record`, `no text`, `two texts`, `session`, `fleet-tag`, `identity`,
  `redacted-sha`, `token-shape` and `proof`, and nothing is acquired. A request recorded before this
  check carries no text and is unclaimable until its typing session runs `--request-publish`. THE LIMIT,
  the record door's: a writer outside the door holding push rights who computes the proof is not
  stopped. Its record
  carries `kind: request` and `slug: -`, any node may claim it, and its overlap probe names no build.
  `--lease fence build <slug>` is the fence an effect push carries, and it writes nothing: one read,
  then `fence — <lease ref> <tip> <beat>` (exit 0) where this session holds the lease, the beat a
  commit on the tip with a fresh `beat-utc` and `renews: no` that the lander pushes with `--atomic`
  under `--force-with-lease=<lease ref>:<tip>` beside the branch; `fence — none · <why>` (exit 0)
  with `RUN_CLAIMS` off or no lease on the remote; or the `lease refused` line above (exit 1).
  `--lease fence build <slug> --after <tip>` is the re-fence the lander asks for when its fenced
  push failed on a lease tip that moved from `<tip>`, the full sha its fence read: the fence line on
  the new tip only where this session holds the lease, `<tip>` is on the new tip's first-parent
  chain and the new tip's `epoch` is `<tip>`'s; a later epoch, a tip off that chain, leases off and
  no lease on the remote are each `lease refused — epoch-fence` (exit 1), a foreign holder keeping
  its own cause word, and a read that does not answer `lease refused — offline` (exit 1), which the
  lander reads `unreachable`. `--after` on any act but this and `draw`, or no full sha here, exits 2.
  `--lease status <kind> <name> [<sub>]` reads one lease and writes nothing: one TAB-separated line,
  `<tail> <fleet tag> <session> <status> <verdict> <epoch>`, or `lease — none · <tail>` (exit 0); a
  read that does not answer is `lease not written` (exit 2). `placement.py check` reads it, never
  `--claims`, which names no session. `--lease show build <slug>` reads one build lease and writes
  nothing: its `witness` alone, or `-` where it holds none or no lease exists (exit 0), `lease — off ·
  <slug>/build` with `RUN_CLAIMS` off, `lease not written` for a read that does not answer or any
  other shape (exit 2); a dependent build's engine reads its parent's witness with it
  (KICK-dKeptSession-7). `--lease released build <slug> <epoch>` reads which landing handed that lease
  over at that epoch, off the lease's own history, and writes nothing: `lease — <slug>/build · handed over ·
  epoch <n> · <landed sha>` (exit 0), `… · no hand-over · epoch <n>` (exit 1), the off line (exit 0), or `lease not
  written` for a read that does not answer, a record there that names a landing and is no release, or any
  other shape (exit 2); a lease released by hand names no landing, so it is no hand-over
  (DEPL-dShippedRelease-123). `--lease fields <key>...` reads every lease and writes nothing: one
  TAB-separated line per lease, its name as `--claims` prints it, then each named key's value in the
  order named, `-` where the record holds none and a repeated key's values joined by `; ` (exit 0);
  `lease — none` where the remote holds no lease and `lease — off` with `RUN_CLAIMS` off (exit 0);
  `lease not written` for a read that does not answer, no key, an option or any other key (exit 2).
  The keys are `lease-utc`, `beat-utc`, `epoch`, `kind`, `renews`, `witness`, `offer`,
  `offer-deadline`, `last-fetch` and the node beat's `node-capacity`, `node-free-slots`, `node-load`,
  `node-load-source`, `node-hold`, `node-plan` and `node-unaccounted`, which only a `--beat` writes, so
  a lease whose newest write is another act reads `-` there (TOOL-dWellOiledMachine-1007). An offer is refused `offered` over an offer still open, whoever
  it names, and when `--to` names the caller's own tag or its own session on it, and `tombstone` over
  a build or unit tombstone, `terminal` kept for a cadence or legacy claim. A create whose feed commit
  git cannot read is refused `epoch-fence` for a build or unit lease and is a plain create at epoch 1
  for a cadence run (TOOL-dPlacedRequest-34).
  Dark behind `RUN_CLAIMS` like every claim: while it is not `on` every act but `fence` prints
  `lease — off · <tail>` and exits 0, writing nothing; `UNATTENDED-STOPS.md` §7 is the grammar, the
  record, the epoch and the four `leases.*` keys.
- `--quiesce` — `--quiesce <slug> [--request <id>]`, the build-lease holder's (or the owner's guarded
  command's) wait before a close (TOOL-dWellOiledMachine-58 S7): it posts one `question` with default
  `ceiling` to each live unit lease's holder, `unit:<id>`, and judges each `ack` where its mail reads
  acked or answered, or `ceiling` past `runtime.act-ceiling` hours (default 1.5): `quiesce — waiting ·
  <n> unit lease(s)` exit 3 while any waits, re-runnable; then one `quiesce` record, its `Unit-leases`
  line `<ref> ack <id>` or `<ref> ceiling <utc>` per lease, `; ` between, and `quiesce — done · <slug>`
  exit 0. Not the holder: `quiesce — refused · not-holder · <why>` exit 2.
- `--unlease` — `--unlease <slug>`, the close of a build that ends unlanded, under
  `GOV_DOOR_VERB=life.unlease` (S9): the holder's
  binding names `<slug>` its closing build, each live unit lease is tombstoned `withdrawn`, which the
  door admits only where the newest quiesce record names it, the build's mail is copied to `mailbox-message` records, `State` undisposed,
  every `refs/gov/mail/<slug>/` ref is deleted, then the build lease is released `withdrawn`:
  `unlease — <slug> · <n> unit lease(s) · <m> mail ref(s) · build lease withdrawn` exit 0;
  `unlease — not done · <why>` exit 2, re-runnable. Over a tombstone it prints `unlease — <slug> · already
  closed`, exit 0, and writes nothing. A build that landed is closed by `--deploy unlease` below, on the same body.
- `--deploy run` — `--deploy run <slug> [<sha>] [--to-land]`, the walk (DEPL-dShippedRelease-4): Deploy's
  items in the order the loop definition's `needs` give, each through its own `--deploy <item>`. With
  `--to-land` it runs those before the landing, `current`, `mandate` and `parents`, after the last
  `--prepare` and before `--close`; with no flag those after it, once `--landed` has observed the push.
  `<sha>`, here and in each item that takes one, is the landed commit, read off the build's run-state file
  where it is left out; under `primary` the file reads `LANDED` by then, so give it, as the `next:` line of
  `--landed` does. An item a `[[stand-in]]` row holds prints `stand-in <owner>`, one this driver has no verb
  for prints `unarmed · no --deploy <item> · <owner>`, and the walk goes on past both. The first exit that is
  not 0 stops it and is its own, 3 meaning held and not failed. Where `core` is held or gives no answer, `record`
  runs before the walk stops, and where that fails its exit is the walk's (DEPL-dShippedRelease-106). Every item is idempotent, so the same command
  resumes, from this node or from one that took the build over. The items around the landing:
  - `--deploy current <slug>`: whether a green verdict still stands for the tree about to land. Under
    `verdict.tree` `prepared-merge` the landing merge HEAD holds, under any commits of records, must sit on the
    tip the remote advertises now; under `build-tip` the build's own side is judged and the tip is not. `current`
    exit 0, `stale` exit 1, back to Test, the answer kept at `refs/gov/comparison/<compared sha>`; a verdict of
    `HELD`, `NONE` or `DEAD PROBE` is no answer, exit 2, and keeps none.
  - `--deploy mandate <slug>`: under `autonomy` `plan-only` the plan's authorization, as `--authorization`
    reads it, or a placed patch's ratification; under `three-gates` and `every-stage` the owner's disposition
    of the gate before `item.deploy.mandate`, never the plan's alone. Exit 1 names what is missing.
  - `--deploy parents <slug>`: the loop kit's `deploy_items.py parents`, 3 for a parent not landed.
  - `--deploy land <slug>` (DEPL-dShippedRelease-58): the landing, which neither walk runs, by the loop kit's
    `deploy_items.py land`: the build takes its place in the landing queue, then the lander's `--land` runs once
    from this tree and its outcome is routed. 0 the remote holds the landing; 3 held behind another build or a
    parent, or the remote unreachable, so run it again; 4 refused, back to Test; 2 nothing was tried. Exit 3 is
    also `admission-error`, a queue that could not be asked: nothing was tested, so the build keeps its place and
    its owner gets one item, `landing-admission` (DEPL-dShippedRelease-106). Repair what the lander names first.
  - `--deploy recommend <slug> [<sha>]` (DEPL-dShippedRelease-58): `--recommend <slug> --stage deploy`, its record
    committed alone, `Pass: none`, on this branch. One per landing: where the build folder holds a deploy-stage
    record that `<sha>`'s tree lacks, it prints `already recorded` and that record, and writes none. A build with no
    unit in its generated region has none to write. Exit 1 is `--recommend`'s refusal; 2 is an index holding
    staged changes, or a commit refused, the record left staged for the same command.
  - `--deploy review <slug> [<sha>] [--refire]` (DEPL-dShippedRelease-14): the `landing review` breakpoint, which the walk runs ahead
    of `item.deploy.notify` and which is no item of it. Where the policy places none it sets the landing record's `review` to
    `not-placed · review.deploy=<value>`, exit 0. Where one is placed, by `review.deploy`, `review.breakpoints` or the owner's
    request, it fires `--trigger <slug> --subject landing:<sha>`, sets `review` to `pending` and prints the arguments
    `review_pin.py --landing <sha>` pins, exit 3: the review never holds the push, and holds the close. A refused trigger is
    its own exit, 1, the field as it was; 2 is a read or a write that did not complete. Where the pin refuses, since the landing has
    no range here, nothing fires: `review — <sha8> · unfired · pin refused · <class> · <why>`, exit 3, and the owner gets the item
    `landing-review-stalled` below, `dispose-with-reason` recommended (DEPL-dShippedRelease-125). Run the review into the build's
    `reviews/`, then the loop kit's `deploy_items.py dispose-landing <sha> <report> --root <the return's root>`, in the tree
    that holds the landing: it files each confirmed finding as a patch request, by the text `landing-review <sha> <finding id>`,
    and sets `disposed · <n> finding(s) · <report>`, the report's path from the root (DEPL-dShippedRelease-133). `--root` is the
    tree the review ran in, which an absolute `<report>` is stripped of, by default this one. A report that stands only there is
    copied here, to the same path (DEPL-dShippedRelease-144). One outside it, not directly in this build's `reviews/`, in neither
    tree, or with another file at its path here is exit 2, named, and nothing is copied. A report is
    exit 2 unless exactly one line of it opens `## Verdict:` and says `CLEAN`, `CLEAN WITH FIXES` or `BLOCKED` and nothing
    more. `BLOCKED` with no confirmed finding is exit 2 too, and so is any verdict but `CLEAN` with no table of findings
    (DEPL-dShippedRelease-84). So is a report whose opening does not state this landing's one range, as `<base>...<head>`:
    the verb writes nothing into the report. A review that found nothing writes no report: the harness returns `report`
    null. Save that return as a JSON file and run `deploy_items.py record-clean <sha> <return.json>` in place of
    `dispose-landing` (DEPL-dShippedRelease-113). It writes the clean record into `reviews/` and disposes it,
    `disposed · 0 finding(s) · <record>`. A return whose `exit` is `deferred-platform`, with `report` null, is no result: it writes
    nothing, prints `landing review — <sha8> · deferred-platform · <pending>`, exit 3, and `review` stays `pending`
    (DEPL-dShippedRelease-114). Run the harness again with identical args and give the verb the new return. It writes nothing
    either, exit 2 and the first such key named, where `report` is not null, `exit` is neither word, or any other key it reads says
    what no clean review of a diff returns: an agent still in `pending` beside `complete`, a finding counted in `confirmed`,
    `unverified`, `uncertain` or `blockers`, another `note`, a `shape` of another kind of review, or no `round` or `appendix` to write
    from (DEPL-dShippedRelease-135). `no workflows kit` is exit 2 too, where no review harness kit is here to pin the landing. So is the return of a review of other commits, an earlier landing's among them, by its `key`; where
    this node cannot tell the landing's range the line reads `pin refused` or `unpinned`, exit 2 (DEPL-dShippedRelease-142): run it
    on the node that landed. The report rides the records landing of
    `--deploy unlease`. The field is read first (DEPL-dShippedRelease-60): `disposed` and `not-placed` are printed, exit 0;
    `pending` is held on again, exit 3, and prints `fired already` with the pin; `unfired`, its first value, goes on as above;
    any other is exit 2. So after the disposal run `--deploy run` again. A `pending` review has a wait, `landing-review`, to
    `flow.wait-ceiling` hours after it was fired: past it the owner gets one item, `landing-review-stalled`, whose two answers
    run nothing (DEPL-dShippedRelease-106). `re-fire` is this verb with `--refire`, which fires a `pending` review once more, and
    one disposed with no range that `close` holds on `pin now answers`, and refuses any other, exit 2; `dispose-with-reason` is the loop kit's `deploy_items.py dispose-with-reason <sha> --reason <text>`.
  - `--deploy notify <slug> [<sha>]`: each dependent's `landed` notice found, as the landing's push carried it,
    `already posted`, or posted once. A build whose lease is over is sent nothing: its mailbox is closed.
  - `--deploy released <slug> [<sha>]` (DEPL-dShippedRelease-5): the release that `build.closes`, as the landing record holds
    it, waits for. `released — <sha8> · pass · <why>` exit 0: the value waits for none, the release of `<sha>` or of a later
    commit that contains it verified, the owner answered `close-unreleased`, or no release can come and
    `policy-file.on-missing-expansion` reads `fallback-reported`; under `refuse` that is exit 2, naming the key. Otherwise it
    declares the wait `deploy.released`, its deadline the seconds left of `build.release-ceiling`, and `build.release-hold`
    says what waits: under `close-only`, `released — waiting · close held` exit 0, so the walk ends the leases and `close` is
    held on `check_released`; under `whole-close`, `released — waiting · whole-close held` exit 3, leases, mail and card as they
    were, and the holder runs the walk again. Past the deadline, or once a release ended otherwise, the owner gets one item,
    `release-hold`, answered `keep-waiting` or `close-unreleased`. The third `keep-waiting` parks the hold, `released — <sha8> ·
    parked at the third keep-waiting answer`: no wait is declared and nobody is asked again, and it ends by a release that
    verifies or by the owner's `deploy_items.py hold-close <slug> <sha>` at a terminal (DEPL-dShippedRelease-30). The node tick's sweep wakes a build whose lease is over and
    closes it, so nothing of this is run by hand. The answers are the commits of `refs/gov/release-hold/<slug>/<sha>`.
  - `--deploy snapshot <slug>`: the card's terminal snapshot, one commit in this tree.
  - `--deploy unlease <slug> [<sha>]`, under `GOV_DOOR_VERB=deploy.unlease`: the build's mail is copied into its
    folder and, with the snapshot, the review records and, where the close is due, its transition, landed as one records-only
    landing through `LANDER --prepare` and `--land`, gated as any landing. No mail ref is pruned until each copy
    is on the default branch. Then the unit leases and the build lease read `landed`, for good, unless the
    landing left a unit DEFERRED, a spec run's among them: then the build lease and each deferred unit's read
    `released`, so the next run of the slug acquires them (DEPL-dShippedRelease-69). That release's record ends in
    `handover: <sha>`, and the last step writes its epoch to the landing record's `handover-epoch`, which no other verb does
    (DEPL-dShippedRelease-95). Asked again it writes that epoch where a killed walk left it out, whoever holds the lease
    since, and prints `already handed over`; with no landing record it is exit 2, naming `--deploy record`. `unlease — held`
    or `records — held`, exit 3, leaves the refs and the lease as they were. It runs from a clean run branch that
    holds `<sha>`.
  - `--deploy close <slug> [<sha>]`: the build's transition into `landed`, recorded once every lease and the
    mailbox are over, or, for a landing that handed the lease over, once that lease is at or past the record's
    `handover-epoch`, whatever run holds it, where that epoch is no earlier than `record-epoch` and is the one at which the
    lease's own history hands this landing over, `forged` else (DEPL-dShippedRelease-123), `build.closes` lets it, now or once its release ended, the full bar on the landed commit is settled, and the
    landing's review is disposed or was not placed, which it prints as `landing review — <sha8> · not placed · <value>`. `close — <slug> ·
    held · <term> · <why>` exit 3 names the first that does not hold. A filed red declares one wait, `core-settled`,
    to `flow.wait-ceiling` hours after the landing was recorded: a core verdict of any landing asks the close again,
    and past it the owner gets one item. The transition is recorded and landed from a worktree of the advertised tip at
    `<git common dir>/gov/close-wake/<slug>`, on a branch `records/<slug>`, both removed again
    (DEPL-dShippedRelease-68), so this runs from any tree, a dirty one too: `LANDER --prepare`, then
    `LANDER --land --slug <slug> --records-after-close`, which passes the fence only where `--claims` reads the build
    lease terminal, or its newest landing defers a unit and the lease is another run's or nobody's
    (DEPL-dShippedRelease-94), and nothing but the build's records would land. Where the lease lets nothing by, `close` is
    held on `test_late_records_lease` before any worktree is made, and as a `dead probe` where that was not read. `records — held`, exit 3, is asked again, and
    `records — not landed`, exit 2, names what stands in the way, such as a path or a branch of that name which is not
    its own.
  **`--close` and `--deploy close` are two acts, and neither runs the other.** `--close` is before the push: it
  grades the Definition of Done on the graded merge and commits `LANDING`. `--deploy close` is after the push and
  after `--deploy unlease`: it records that the build is over. Dark behind `RUN_CLAIMS`: `recommend`, `review`, `notify`,
  `released`, `snapshot`, `unlease`, `close` and the walk after the landing print `deploy — dark: RUN_CLAIMS is off` and exit 0;
  the items before the landing answer either way, and `land` lands with no queue.
- `--deploy` — the landing record, `refs/gov/landing/<sha>`, one ref per landed SHA over the empty tree
  (DEPL-dShippedRelease-1). `--deploy record <slug> <sha>` creates it: what landed, how it was gated,
  the core verdict where the bar has already answered, and each field a later item fills, still unset. The
  outcome is the lander's own record on this node, and on a node holding none it is what the remote says,
  `landed-ungated` with `pre-push: ungated · no outcome record on this node`; the units are the
  `units-at-landing` fact of the build's run-state file at `<sha>`; `record-epoch` is the epoch at which that landing held
  the build's lease, `-` with no lease, and a lease that does not read is exit 2 (DEPL-dShippedRelease-123). It prints
  `landing — <sha8> · recorded · from <the tip before>`, or `· already recorded` where a record stands, whatever fields have moved since (exit 0); `· refused · <why>` where the commit is no
  landing or the record there fails the reader's check (exit 1); `· not written · <why>` (exit 2).
  `--deploy field <sha> <key> <text>` sets one of `core`, `patch-key`, `distill`, `review` and `carries`
  by a commit on the tip read, re-read and applied again on a lost write, three attempts at most:
  `· <key> set` or `· <key> unchanged`, which writes nothing (exit 0); `· absent` (exit 1); a key no
  item sets, `handover-epoch` and `record-epoch` among them, a value holding a line end, or a write that did not complete (exit 2); a refused record, or
  a write lost three times (exit 3). The one reader is the loop kit's `deploy_items.py read-landing
  <sha>`, which refuses a record whose SHA, fields or outcome do not hold and one whose commit the
  default branch lacks, since any push grant can write the ref.
  `--deploy carries <sha>` (DEPL-dShippedRelease-27) sets `carries` to what the landing moved, by the loop kit's
  `deploy_items.py landing-carries`: `<the tip before>..<sha> · <n> commit(s)`, merges left out and the lander's own
  commits in, then ` · squash: lossy · <n> commit(s)` for squashes that lost their trailers under
  `commits.squash`, ` · outside: <n> commit(s)` for commits of the default branch no landing names, and
  ` · prior-derived` where the tip before came from the graph and not from the lander's record. A derived range never
  replaces a recorded one. Where nothing says what tip
  the landing was made on the value is `- · prior underived`, exit 0, and it replaces no range (DEPL-dShippedRelease-106).
  It ends on `carries: <value>`, its exits are those of `--deploy field`, and a range that does not read is
  exit 2. The walk after a landing runs it once `item.deploy.record` ends 0, and goes on whatever it exits.
  Dark behind `RUN_CLAIMS`, as `field` is.
  `--deploy distill <slug> <sha>` runs `item.deploy.distill` (DEPL-dShippedRelease-2), which confirms that
  the decision rows a build owes are in the log at the landed SHA. Nothing writes those rows yet, so it
  joins nothing: it sets the field `distill` to `unarmed · stand-in <owner> · <sha>`, the owner being the
  build that will write them, and ends on that line, `distill: ` before it (exit 0). `unarmed` is not
  green: it says that nothing was measured, and the route goes on to `item.deploy.recommend`. Where the
  loop definition no longer names a stand-in and no reader of the rows is there, the reason reads
  `no join reader`, with a `NOTE` naming the build that owes it. A second run writes nothing. It reads
  the field back through `deploy_items.py check-distill <sha>`, and `· empty join read green` is a field
  that claims more than `unarmed` (exit 1), as is a landing with no record, `· absent`; a landing of
  another build, or a read or write that did not complete (exit 2); a refused record, or a write lost
  three times (exit 3). Dark behind `RUN_CLAIMS`: each of the three prints
  `landing — not written: RUN_CLAIMS is off` and exits 0.
  `--deploy core <slug> <sha>` runs `item.deploy.core` (DEPL-dShippedRelease-13): the full bar on the landed
  commit, its verdict read off `refs/gov/core-verdict/<sha>`, which the post-merge script writes. With no
  verdict it has the lander start that bar, `push-main.sh --post-merge`, unless a run for the commit shows,
  under `GATE_POST_MERGE` `local` or undeclared; under `ci` it reads the `remote-ci` backend, a
  witnessed answer published as that ref and as `refs/gov/bar-red`, and starts the local bar on a green that is
  only claimed, or with no such backend under `policy-file.on-missing-expansion: fallback-reported`. It ends on one
  `core — <sha8> · …` line. `green` sets the record's `core`. `red` files one patch request, keyed by the
  content key of `default-branch-red <sha>`, then sets `patch-key` and `core`. Both exit 0: the exit says that the
  answer is on the record, and the line says which. A line ending `· record pending` found no record yet:
  the exit is the same, and `--deploy record` copies the answer when it creates one
  (DEPL-dShippedRelease-53). `running` exits 3 for the next beat. A refused bar is run once more
  after a fetch; `refused · twice` sets `core` to `refused`, and `no verdict` is a run past
  `runtime.act-ceiling` hours: each raises the owner item `core-verdict` and exits 4. A failed publication is
  tried once more, then raises that item, and moves no exit. No answer, another build's landing, or a write
  that did not complete exits 2. What settles a red is the loop kit's `deploy_items.py core-settled <sha>`:
  the filed patch's own build landed green on top of it, or an exception record that excuses `landing:<sha>`
  under `core.exceptions`; a red with no filing is `open · unfiled` whatever else exists. With
  `RUN_CLAIMS` off it still starts and reads the bar, and its record writes print the line above.

**The record door.** Every write to `refs/gov/leases|mail|requests|runs/` — `write_gov_ref`'s five
copies, the lander's fence and notice, the commit queue's beat — first runs `gov_record.py door <ref>
<expected> <src>`, the writer `CLAUDE_CODE_SESSION_ID` and its session binding, under the verb
`GOV_DOOR_VERB` each caller exports (`lease.<act>`, `mail.<act>`, `request.record`, `request.draw`,
`request.publish`, `entry.claim`, `life.quiesce`, `life.unlease`, `deploy.<item>`, `land`, `build.push`, and `lease.beat` for
`--beat`). A write names its writer's session and
fleet tag; a `landed` or `withdrawn` lease is the tip's holder's, or a take-over's, or the closing build
holder's under a closing verb; a delete is a closing verb's over its own build's copied mail, or
`lease.prune`'s. A refusal is `door — refused · <ref> · <reason>`, the reason one of `no-session`,
`no-binding`, `cross-session`, `forged-tombstone`, `not-closing-verb`, `not-copied`, `not-holder` and
`delete-refused`, or `token-shape <class id> … · population <population>` (TOOL-dWellOiledMachine-57): a
write the rules admit has its commit messages scanned by the runtime kit's `secret_scan.py payload`, the
population `mail`, `request`, `beat` for a lease written under `lease.beat` or `lease.renew` and `lease`
otherwise, and a token shape refuses it, nothing pushed, the refusal naming classes and never a value;
`door — not wired` where no door resolves. A write with no session id, the tick's
`--beat` among them, is the node writer's: the door's argv carries `--node <tag>`, this node's fleet tag,
and admits it for this node's records naming no session or the session of the run this host holds; a node
with no fleet row gets no `--node` and is refused `no-session`. Its limit: a process outside the door that
holds push rights to the remote is not stopped; the git server is the floor; and a process on this host
that unsets its session id writes as the node writer, for this node's records and the hosted run's session
only, the reach `check_claim_writable`'s `mine` row grants.
- `--register` — two create-only registers on the remote, each entry ONE parentless commit written
  by compare-and-swap with an empty expected sha, so a second write of one ref is refused, never
  written beside the first. `--register decision <build> <item> <fork> <file>` writes
  `refs/gov/decisions/<build>/<key>`, the key the item and the fork each encoded and joined by `+`,
  never the decision's wording; `--register problem <subject> <item> <file>` writes
  `refs/gov/problems/<encoded subject>/<id>`, the id the first 12 hex digits (PINNED) of `git hash-object`
  over the filer's session, the item it filed from (`none` outside one), the raw subject and the
  body's bytes, each followed by a NUL, so new text on one subject lands beside and a retried filing
  is refused. The encoding writes every byte outside `[A-Za-z0-9_-]` as `%` and two upper-case hex
  digits, so a subject is one legal ref component and an empty text is refused; the encoded subject,
  or the joined key, is refused over `REF_COMPONENT_CEILING` (200 bytes, PINNED) before any commit. The
  record is `gov-decision <build>/<key>` or `gov-problem <encoded subject>/<id>`, a blank line, the
  `key: value` lines (`build`, `item`, `fork`, `session`; or `subject`, `item`, `session`), a blank
  line and the body, which is refused over 4096 bytes (PINNED) or carrying a NUL or a control byte other than
  tab and newline. It prints ONE line: `register — written <ref>` (exit 0); `register — exists
  <ref>` and then the first entry's record, read by one bounded fetch (exit 1); or
  `register — not written · <why>`, `register — refused <subject|decision key> over <n> bytes
  encoded` or `register — off` (exit 2). Dark behind `RUN_CLAIMS` like every claim; no entry is
  ever deleted or rewritten. It takes no slug.
- `--mail` — the mailbox per build, six verbs. `--mail post <slug> --to <recipient> --kind <kind>
  --subject <text> [--item <instance key>] [--pass <pass>] [--answers <id>] [--interface <file>]
  [--default <text>] [--deadline <utc>] <body file>` appends ONE message to this session's own ref,
  `refs/gov/mail/<slug>/<fleet tag>/<session>`, the slug the sender's build, so writers never
  contend: one commit per post on the
  ref's previous tip under the `gov-claim` identity, a session's first post parentless, written by
  compare-and-swap. A post with no session id, `CLAUDE_CODE_SESSION_ID` unset, empty or `absent`, is
  refused unless `GOV_MAIL_SENDER` is exactly `node`, as the node tick declares it on each process it
  starts that posts mail; the sender is then this node, the ref's last segment and the record's
  `from-session` both `absent`, so in the `ref` column of `--mail read` a last segment `absent` is
  the node's message and any other a session's, and a session id always wins (TOOL-dMendedMail-9).
  The kind is one of the loop kit's closed `[mail]` set, `confirm-request`,
  `confirmed`, `changed`, `overlap`, `takeover`, `landed`, `question`, `answer`, `ack`, `intake`,
  `withdrawn` and `superseded`, as its `loop_lib.py --mail-kinds` prints them; the recipient is one
  of four forms, `build:<slug>`, `unit:<id>`, `node:<fleet tag>` or the bare word `project`. A
  post of kind `ack` or `answer` is refused, `mail — not written · --mail post takes no --kind <kind>:
  post it with --mail <kind>, which reads the row it replies to` (exit 2), since `--mail ack` and
  `--mail answer` post those kinds after reading the row they reply to (KICK-dKeptSession-44 S28). A
  `confirmed` or `changed` post names the file of the interface it announces with `--interface`,
  and no other kind names one. A `question` or a `confirm-request` declares the answer it takes if
  nobody answers in time with `--default`; any other kind may, and records `ack` where it does not.
  Every message records as its `deadline` the hours `flow.wait-ceiling` reads at the post, through
  the driver's one policy reader, a refused read writing nothing; `--deadline <utc>`, a UTC stamp in
  whole seconds such as `2026-12-15T09:30:00Z`, records that stamp instead, the message's own deadline
  (TOOL-dWellOiledMachine-48), and a stamp of any other shape, or one `date -u` cannot read, is refused
  `mail — not written · --deadline takes a UTC stamp …` before anything else. Each refusal exits 2 before the
  remote is read. The id is `derive_message_id` called over eight fields in order: the build, the item's instance key, the
  pass, the kind, the subject, the id it answers, the recipient and the content key, each absent one
  `none`; no session and no time is a field, so a retried post carries the id of the post it retries
  and is refused as a duplicate across the build's session refs. Under an act, the act id in `GOV_ACT`,
  which the runtime kit exports to an act's process, joins as the ninth field, after the content key;
  with `GOV_ACT` unset or empty there is no ninth field. So a retry is refused only within one act, or
  outside every act, and another act posting the same words posts a new message. A `GOV_ACT` that is not
  `act-` and twelve lower-case hex digits is refused, `mail — refused · GOV_ACT <value> is no act id, …`
  on stderr and exit 2, nothing written (TOOL-dMendedMail-10). The record
  is `gov-mail <slug>/<id>`, a blank line, the keys `id`, `build`, `from-tag`, `from-session`, `to`,
  `kind`, `item`, `pass`, `subject`, `answers`, `seq`, `after`, `content-key`, `deadline` and
  `default`, a blank line and the body; neither `deadline` nor `default` is a field of the id.
  `seq` is the message's place on its session's ref, 1 for the first; `after`, on a
  session's first message, the id of the newest tip of the build's other session refs by this
  node's first sighting, so a take-over names the last message its predecessor wrote, and `none`
  otherwise; `content-key` the 12 hex digits `derive_gov_id --file` prints over the interface file,
  `none` on any other kind. The body is refused over
  4096 bytes (PINNED) or carrying a NUL or a control byte other than tab and newline, or holding a
  line the record factory would read as a field or its `~~~~` fence. It prints one outcome line:
  `mail — posted <id> · <ref>` (exit 0), followed by one `ring —` line; `mail — duplicate <id> ·
  <ref>` or `mail — lost <id> · <ref> · <why>` (exit 1); or `mail — not written · <why>`, `mail — not
  written: no session id` or `mail — off` (exit 2). The ring comes only after the message is
  written, so the mailbox is written first under every value of the `deps.messaging` policy key,
  which picks the live channels it rings with the message's two fields, its mail ref and its id, and
  nothing else: `live-and-mailbox` (the default) and `live-only` ring the live inbox, the runtime
  kit's `session_node.py ring <ref> <id>`, which posts `mail — <id> · <ref>` into each session this
  node binds to the message's `to` whose harness's `live-inbox` row reads `yes`, and print its one
  line: `ring — posted <n> · <adapter> live-inbox reads yes`, `ring — none · <adapter> live-inbox
  reads <no|unmeasured>` or `ring — none · no live session bound to <to>`; where no python or no
  runtime kit resolves, `ring — none · no live channel in this harness (stand-in dWellOiledMachine)`;
  `mailbox-only` rings nothing and prints `ring — off (deps.messaging: mailbox-only)`. A
  `deps.messaging` that does not read rings as `live-and-mailbox` under one `unattended: NOTE -`
  line on stderr, and a ring never changes the post's exit. `--mail read <who> [--open] [--ids] [--local] [--sent]` reads a build's mailbox, `<who>` the
  word `project`, read as that recipient first, so a build slugged `project` reads its own mail as
  `build:project`; a slug, read as `build:<slug>`; or one of the other recipient forms: one bounded, pruned fetch of every build's mail
  refs into this node's cache, then one TAB row per message addressed to `<who>`, a build reading
  its units' messages too: `id`, `kind`, `to`, `state`, `first-seen`, `from-build`, `subject`,
  `answers`, `ref`, `commit`, `reply`, `seq`, `after`, `content-key`, `deadline` and `default`, the
  last five `-` on a record that carries none, one id held on two refs shown once at its earliest
  sighting. A record whose `id` is not twelve lower-case hex digits, whose `kind` is none of the loop
  kit's `[mail]` set or whose `build` is not the slug its ref names, and every record on a ref whose
  build segment is no build's slug, is not read, so no reader of the rows sees it; a kind set that
  does not read prints `mail — not read · <why>` (exit 2) before any fetch. A
  dependent acts on the `confirmed` or `changed` row whose `content-key` equals the key it
  recomputes from the interface's text, the lesser id where two do, never on arrival order, so a
  lost or reordered relay costs latency and never correctness. The five states: `reply` for an `answer` or an `ack`, which never waits; `answered`
  where an `answer` names the id; `acked` where an `ack` does and no `answer`; `expired` for an
  `open` message this node first saw more than its `deadline` hours ago, by its own clock, or, where
  its `deadline` is a UTC stamp, one this node has sighted once its clock reads past the stamp, its
  `default` the answer, a message this node has not sighted never expiring; `open` otherwise;
  `reply` names the message that decided the state. `--open` prints only the open rows and `--ids`
  their ids on one line, or `none`. A failed fetch prints `mail — local copy: <why>` and reads the
  cache (exit 0); `--local` reads the cache with no fetch and prints no cause; a refused read exits
  2. `--sent` takes a build's slug alone and prints instead one row per message on that build's own
  mail refs, `refs/gov/mail/<slug>/`, whoever it was addressed to, each state read as in the build's
  own mailbox; a recipient form prints `mail — not read · --sent reads one build's own mail refs, and
  '<who>' is no build's slug` (exit 2), and `post`, `ack`, `answer` and `notice` refuse the flag.
  `--mail ack <slug> [<id> ...]` posts an `ack` from `<slug>`
  answering each `<id>` to its sender's build, with its subject and an empty body, an id named twice
  acked once, the first kept (KICK-dKeptSession-63). A list given empty exits 0 before anything is
  read. The batch then reads the mailbox once with one bounded fetch of every mail ref, and a remote
  that does not answer prints `mail — not read · <why>` and refuses the ack, exit 2, nothing built
  (KICK-dKeptSession-65); then `<slug>`'s own sent messages once from the cache that fetch filled.
  Per id, in order (KICK-dKeptSession-64): an `<id>` that is no row addressed to `<slug>` refuses the
  batch, exit 2, before anything is written; an id an `ack` sent by `<slug>` already answers,
  whatever its row's state, is skipped and named on stderr as `mail — already acked <id>`, never
  reaching the duplicate check; and a list emptied by the skip exits 0 and writes nothing. Every ack
  left is one message of one chain on the session's ref, each parented on the one
  before, its `seq` one past the one before's, and the chain lands in one ref update, so every ack is
  posted or none is, a duplicate, a refused record or a lost update leaving every row open
  (KICK-dKeptSession-62), and a landed chain appends one feed line per ack, oldest first. One id
  prints the post's lines, several one line per ack. The ack's exits: 0 every ack posted, or every
  id skipped; 1 a lost write; 2 a refusal, an unreachable remote and a duplicate of an id no ack from
  `<slug>` answers among them, the duplicate one `--mail post` exits 1 on. `--mail answer <slug> <question id> <body file>
  [--cite <path>@<sha>]...` answers a `question` addressed to `<slug>`, the answering build, the loop
  kit's item `item.entry.mailbox-answer` while no `next` dispatches it: each `--cite` splits at its
  last `@` into a non-empty path and a sha of 7 to 40 lower-case hex digits before anything is read,
  else `mail — not written · --cite takes <path>@<sha>, not <value>`; one mailbox read; an id naming
  no `question` row addressed to `<slug>` is `mail — not written · <id> is no question addressed to
  <slug>`; a question reading `answered` prints `answer — <id> · answered` (exit 1), while one reading
  `acked` or `expired` still takes one answer and then reads `answered` (TOOL-dWellOiledMachine-48); a cite `git cat-file -e <sha>:<path>` does not find is `mail — not written · the cite
  <path>@<sha> names no file this clone holds at that commit`, and an unreadable body file `mail —
  not written · the body file cannot be read: <file>`. A question whose subject opens `owner item` takes
  no body with a line that opens `owner ` or `decided `, exit 2: its owner answers it at a terminal by the
  runtime kit's `owner_items.py answer <id> <option>`, which posts the answer with its proof, and no
  reader takes one without it. Then it posts as an ack does, of kind `answer`
  to the asker's build with the question's subject, its body the file and one `cites <path>@<sha>`
  line per cite in flag order, so the post's lines and exits are the answer's. Each refusal exits 2
  writing nothing. `--cite` with no value prints `mail — not written · --cite takes a value`, the
  `post`, `read` and `ack` forms refuse it, and an `answer` with any other flag, or other than three
  words, prints its form. `--mail notice <slug> [--item <instance key>] [--local] [--ring <ref>
  <id>]` shows the build's unread mail as the `mailbox.notice` policy key says, the one reader of
  that key and of `mailbox.fetch-seconds`, each read through the driver's policy reader, a refused
  read taking its catalogue default, `every-item` and 60, under one `unattended: NOTE -` line naming
  the key. Under `off` it fetches nothing, rewrites its stamp's first line alone and prints `mail —
  notice off for <slug> (mailbox.notice: off)`. Otherwise it is one mailbox read, its one bounded
  fetch, and ONE line over the `open` rows: `mail — <n> unread for <slug> · <id> <id> …` or `mail —
  none for <slug>`, then ` · fetched`; or, where the fetch failed, its `mail — local copy: <why>`
  passed through on stderr, ` · local copy <age>s old (<why>)`, the age its stamp's, ` · local copy
  age unknown (<why>)` with no stamp; `--local` reads the cache with no fetch and ends ` · local copy
  <age>s old (--local)`; `--item` appends ` · item <instance key>`. THE STAMP is
  `<git-dir>/unattended/mail-notice.<slug>.log`, rewritten whole through a temp file renamed into place
  after every notice that fetched, and after an `off` one: its first line `{"notice": <value>,
  "fetch-seconds": <n>, "bash": <path>}`, the bash that ran the driver, then one `{"id": …, "kind": …,
  "to": …}` line per unread row; its mtime is the local copy's age, and a failed or `--local` notice
  leaves it untouched. The kit's `PostToolUse` hook `mail-notice.js` reads it at every tool call under
  `every-tool-call`, the session's build the route's `- build:` of the tree's card file
  `.claude/orientation-card.md` whose `card-owner —` line names the session, else its run lease's, and adds its `hooks.mail-notice.unread` message, the unread count, the build, the ids and the local copy's age, to the
  session's context, with no git, policy or network call; past `fetch-seconds` it creates
  `<stamp>.fetching` exclusively and, only then, starts this verb detached with the stamp's bash. A
  notice that fetched, an `off` notice and a `--local` notice remove the marker; a notice whose fetch
  failed, the local copy or a refused read, keeps it, touched at its end, so the hook starts no fetch
  until it is older than twice the interval, when it is replaced. `--ring <ref>
  <id>`, the live channel's receiver, is held before any read to a ref of
  `refs/gov/mail/<build>/<tag>/<segment>` as the post writes it and an id of twelve lower-case hex
  digits, else `mail — not read · --ring takes a mail ref and a twelve-hex-digit id` (exit 2); then
  the notice runs and reads the mailbox, never the ring. A refused read exits 2. Only `read` and
  `notice` take `--local`, only `notice` takes `--ring`, and a notice with any other flag, or other
  than one word, prints its form. `--mail landing <slug> <landed sha>` builds, and never pushes,
  the `landed` notice the lander carries in its one atomic push beside the default branch and the
  lease beat (TOOL-dWellOiledMachine-60): one message per dependent `loop_transition.py dependents`
  lists, each to `build:<dependent>`, kind `landed`, subject `landing <slug>`, `pass` the sha's
  first eight hex digits and its body the sha, the id and the keys the post's, after one bounded
  fetch of the build's mail refs, chained on this session's mail ref tip read and written to no
  ref; a message whose id is already held is not built again. It prints ONE line: `notice — <mail
  ref> <tip read or 0> <chain tip>` (exit 0), which `push-main.sh` pushes as a third refspec under
  its own `--force-with-lease`; `notice — none · <why>` (exit 0) with `RUN_CLAIMS` off, no session
  id, no dependent or every notice held; or `notice — not built · <why>` (exit 2), on which the
  lander pushes nothing. A build's transition is refused while a
  message addressed to it reads `open`, and the move disposes each answered, acknowledged or expired
  message once (the loop kit's `loop_transition.py`). Dark behind `RUN_CLAIMS`: a post, an ack or an
  answer prints `mail — off` and exits 2, a read or a notice prints it and exits 0.
- `--card-ref` — `--card-ref write <slug> --message <file>`, the build card's ref on the remote,
  written for the kickoff engine's `remote-ref` card store, which calls it bounded with the commit
  message it rendered in the file (TOOL-dPlacedRequest-33). Dark behind `RUN_CLAIMS`: while the
  switch is not `on` it prints `card-ref — off` and exits 0, reading and writing nothing, so an
  adopter that leaves it off publishes its card to the clone and the build folder only. With it on,
  the slug is held to the build-folder grammar, the clone's one remote is resolved (check 24),
  `refs/gov/builds/<slug>/card` is read by one bounded fetch into this node's cache, and one commit
  on the tip read is written by compare-and-swap, joining the change feed. It prints ONE line:
  `card-ref — builds/<slug>/card · <sha8>` (exit 0); `card-ref lost — <sha8 of the remote tip,
  re-read once>` (exit 1), on which the engine re-renders once and calls again; or `card-ref not
  written — <why>` (exit 2). Neither refusal is a numbered one. `--card-ref lookup <slug>` is the
  engine's one read of that ref, read-only: one bounded, pruned fetch from the remote the claims
  resolve, never a literal `origin`, into this node's cache `refs/gov/remote/builds/<slug>/card`,
  with `--no-write-fetch-head`, its sightings appended to the feed; it prints `card-ref — <commit>`
  and the commit's message, `card-ref — none` where the remote holds no card, `card-ref — off`, or
  `card-ref not read — <why>` (exit 2). The engine reads that cache ref and no local card ref.
- `--request` — `--request <file>`, an owner's request that is not yet a build, recorded by its
  content key: the first 12 hex digits (PINNED) of the SHA-256 over the loop kit's `request.py key`
  normalisation of the text, case, whitespace, ISO dates, emphasis and links folded, the file
  decoded strictly as UTF-8 with any byte-order mark dropped. A file that is empty once normalised
  or not UTF-8 is refused before any write. The words stay on this node: the file's bytes are copied
  unchanged to `<git-common-dir>/requests/<content key>.md`, the first copy kept for the same words
  again (a CRLF, byte-order-mark, final-newline or re-wrapped copy included), and a line of this
  session's id, a tab and the `git hash-object --no-filters` blob of the bytes it submitted, which no
  node's line-ending config moves, is added once to `<git-common-dir>/requests/<content key>.typed`; nothing under `requests/` is tracked or pushed. The remote gains only `refs/gov/requests/<content key>`, one parentless commit
  `gov-request <content key>` carrying exactly three lines, `content-key`, `fleet-tag` (this node's
  `fleet.toml` row) and `session`, written by compare-and-swap with an empty expected sha. It prints
  ONE line: `request — <key> · recorded <ref>` (exit 0); `request — <key> · already recorded <ref>`
  (exit 0, another session recorded the same words first); `request — <key> · not written · <why>`
  or `request — refused: <why>` (exit 2: no `fleet.toml` row, a session id other than letters,
  digits and dashes, or a push not completed, the text kept and a re-run retrying); or `request not
  written — <key> · collision: a different text keys alike, the stored copy is <path>` (exit 2): the
  stored copy's words differ from the file's once both are folded as the key folds whitespace, a
  leading byte-order mark dropped, so two texts differing only in an ISO date, case or a link are
  refused, nothing copied, added or pushed, and the owner rewords and re-runs. The fold compare, the
  copy and the `.typed` append run under the node lock `<git-common-dir>/requests.lock`, waited on
  for 5 s (PINNED), so a racing second call compares against the first's copy; a lock still busy
  prints `request — <key> · not written · requests.lock busy` (exit 2), nothing written. A key that
  reached a session from another is data with provenance, never the owner's consent: the
  breakpoint disposition asks `check_request_consent`, which holds only for a session whose line in
  this node's `.typed` file names the blob the stored copy hashes to now, `--no-filters`: consent is
  bound to the stored bytes, so a copy replaced after the fact, an end-of-line rewrite of it included,
  or a line written for other words, is no consent.
  With no session, `CLAUDE_CODE_SESSION_ID` unset, empty or `absent`, the record names `session:
  absent` as provenance, `.typed` gains no line, and the predicate prints `request — <key> · no
  session` and holds for nobody. It takes no slug.
  Once the record is written, `--request` runs `--request-publish <content key>` last, which prints its
  own line; the exit stays the record's.
- `--request-publish` — `--request-publish <content key>`, the request's text published redacted and
  bound to its intake (TOOL-dWellOiledMachine-57), under `GOV_DOOR_VERB=request.publish`. In order: the
  writer's session binding must read `owner: yes`, else `request — <key> · not published: not the
  owner's session` (exit 2), nothing written; `check_request_consent` must hold; the record is fetched
  once, bounded, and one already proven prints `request — <key> · already published · <redacted-sha>`
  (exit 0), while one already holding a text, or whose root names another session or fleet tag, is
  refused, since its text would never prove. Then the kept copy `<git-common-dir>/requests/<key>.md` is
  rendered through the core's `render_redacted` (a byte-order mark dropped, CRLF read as LF, trailing
  newlines cut) and one commit `gov-request <key>` is built on the tip read: the rows `text ·
  <redacted-sha>`, `intake-sha`, `session`, `fleet-tag` and `proof`, a blank line and the redacted text,
  `redacted-sha` the first 12 hex (PINNED) of SHA-256 over the text's UTF-8 bytes, `intake-sha` over the kept
  copy's bytes, and `proof` the runtime kit's `derive_request_proof` over the key and those four values.
  It is written by compare-and-swap through the record door, which scans it for a token shape too, and
  prints `request — <key> · published · <redacted-sha>` (exit 0), or `request — <key> · not published:
  <why>` (exit 2), a lost race among them, which a re-run retries. It takes no slug.
- `--request-draw` — `--request-draw <content key> --cause <cause> --item <item>`, one draw on a
  request's pre-claim budget, the laps it loops at entry before any build exists: a placement after a
  refused check or a probe round trip, and a claim retried under a fresh slug. The rows live on the
  request record `refs/gov/requests/<content key>`, one commit per row parented on the tip read, its
  message `gov-request <content key>` and the row. A key with no record is recorded first from this
  clone's kept copy `<git-common-dir>/requests/<content key>.md` as `--request` records it, under no
  session, so a draw never adds consent; with neither a record nor that copy it exits 2 naming
  `--request <file>`, and a copy keying to another key exits 2 naming both, nothing written. One bounded fetch reads the ref's first-parent messages, and the loop kit's
  `budget.py draw --request <key> --rows <file>` counts them against the base of `flow.rework-budget`,
  writing nothing: it prints `draw · <cause> · <item> · <spent>/<total>`, pushed by compare-and-swap
  with the tip read expected (exit 0), or `exhausted · <spent>/<total>` (exit 3), or refuses a cause
  outside the closed set (exit 2). A lost race prints `lost the race, re-read <n> of 3` (PINNED) and
  draws again, at most three times (PINNED); an unreachable remote, a bound that fired and a fourth
  lost race print `not drawn, contention` and draw nothing (exit 2). It takes no slug.
- `--entry-claim` — `--entry-claim <slug> --request <content key> [--pieces <n>]`, the act that makes a
  placed `new`, `patch` or `repeat` request a build (TOOL-dPlacedRequest-21). The loop kit's `claim.py`
  reads the placement's claim lines and refuses another disposition (exit 1), a slug `--new-build` would
  refuse and, on a repeat, a missing or non-positive `--pieces`, the count the owner asked for (exit 2,
  one line), before any remote read. One bounded `ls-remote --exit-code` of `refs/gov/claims/<slug>`
  follows: where it exists, one bounded fetch reads its `claimant-key`, this claimant's (`<fleet
  tag>:<session>`) resuming at the first step not witnessed with no slug pre-check, another key drawing
  `route-back` on `item.entry.claim` through `--request-draw` and exiting 5, a fresh slug owed (3 once
  the request's budget is spent). The one exception is the patch of a landing's red (DEPL-dShippedRelease-30): it has one
  slug, derived from its key and its origin and printed by `placement.py record` as `slug: <slug>`, `claim.py body` refuses any
  other (exit 2), and where the claim under another key is of that same request the verb prints `patch — already filed ·
  <slug>` and exits 0, drawing nothing: the build is the first filer's and this run drives none; with none, the memory-tree kit's `check_slug_claimed` runs as the local
  pre-check and the claim is created by compare-and-swap with an empty expected sha, its body the
  claimant key, session, content key, disposition, reason, scenarios and facts, and on a patch the origin
  slug and its newest default-branch commit. A read or create that does not answer takes
  `leases.offline`: `refuse` exit 1, any other value exit 4, no claim queued and no folder written. A
  patch or a repeat then takes its build lease (`--lease acquire build <slug>`),
  and a stale build lease is taken over (TOOL-dPlacedRequest-100): an acquire refusal ending with the stale hint runs `--lease
  take-over build <slug>` once, a take-over written printing `take-announced` and proceeding as an acquire
  does, one refused routed by its own cause as below, one not written exit 2. Otherwise: `tombstone`, `terminal`
  and `epoch-fence` print one `ask:` line and exit 1 whatever `leases` says, never retried;
  `live-holder`, `offered` and an `overlap` under `leases: refuse` add `wait-since:` to the claim by a
  parented commit and exit 4 until `flow.wait-ceiling` has passed by this node's clock, then print an
  owner item and exit 1; an overlap noted under `warn` adds `overlap:` and proceeds. It commits the
  derived plan record alone, the memory-tree kit's `--placed-build` README (`parents:` on a patch,
  `authorized-by: recipe`, `playbook:` and `pieces:` on a repeat) and its contract row, refusing an index
  holding any other staged path, then writes the build's first transition record from `none`: a `new`
  into planning and a `repeat` into designing as `item.entry.claim` `claimed`, a `patch` into designing
  as `item.plan.dedupe` `patch` under its stand-in, held under `patch.ratify` = `owner` until the owner
  disposes `item.entry.claim` `ratified` on `<FAMILY>-<slug>-1`. It takes no run-state file; exit 2
  names why nothing was written.
- `--request-consent` — `--request-consent <content key>`, the consent predicate `check_request_consent`
  as a verb, read-only, which `placement.py check` runs for a `breakpoint` placement
  (`TOOL-dPlacedRequest-5`): `request — <key> · typed here: this session's own words` (exit 0) where
  this session's line in this node's `.typed` file names the blob the kept copy hashes to now, else
  `request — <key> · relayed: data with provenance, never consent` or the `no session` line (exit 1),
  and the form (exit 2) for any other argument count. It reads no remote and writes nothing. It takes
  no slug.
- `--request-check` — `--request-check <content key>`, the owner binding's proof on a request ref
  (`TOOL-dWellOiledMachine-27` S3): `check_request_proof` after its one bounded fetch of
  `refs/gov/requests/<key>`, printing `request — <key> · proven` (exit 0), its `unproven: <reason>` line
  (exit 1), or `request — <key> · not read: <why>` (exit 2), a clone declaring other than one remote
  among them; the form (exit 2) for any other argument. The runtime kit's `intake.py ratifies` runs it
  for a mailbox intake naming a proof. It writes no ref and takes no slug.
- `--overlaps` — the overlap probe for a session that never preflights, which the orientation
  card calls: it joins the specs this branch's diff changed against the unmerged remote refs as of
  the last fetch, from the LOCAL tip of the branch builds land on, so no network. It takes no slug,
  writes nothing and always exits 0; other than one remote, or no symref, is one UNAVAILABLE line.
  Ahead of the probe it prints the design-index block, at most three lines, as the policy key
  `design.overlap` says: under `warn` and `refuse`, how many pairs of live specs in different builds
  declare one path with no `**overlaps**` acknowledgement, for the specs this branch's diff changed, the
  first two pairs named, or for every LIVE spec where it changed none; under `index-only`, one line naming
  that value. `memory/LIVE.md` lists the pairs by build. A policy or a join that does not read is one
  UNAVAILABLE line (TOOL-dIndexedDesign-2).
- `--path-tokens` — the one path-token rule, read-only: with no flag it prints each backticked span of
  the text on stdin that is one word of letters, digits, dot, underscore, slash and dash holding a `/`
  or ending in an extension, one per line; `--path-tokens --files-touched <rev> <spec> ...` prints
  instead what the overlap and dispatch reads take from those specs, each `### Files touched` path at
  `<rev>`, a CLOSED or WONTDO spec skipped. The loop kit's seed resolver calls it for an item's
  `write-set` and `question-paths` (TOOL-dPlacedRequest-8). It takes no slug, writes nothing, and exits
  0, or 2 with one `path-tokens not read` line on another flag, a missing spec, or a revision or spec
  git cannot read.
- `--beat` — `--beat <slug>`, the resume tick's heartbeat for a run `--liveness` reads `LIVE` on this
  host: it renews that run's own claim when due and prints exactly one `beat —` line, `renewed` or
  `skipped: <why>`; a renewal resting on an open `question` to the build, under `leases.renewal:
  progress` where no transition differing from the record's `witness` is found, ends `renewed <utc>
  · wait question <id>`. It writes only a claim that is absent or the run's own, and refuses nothing but a
  missing record; `RUN_CLAIMS` off is a skip naming the switch.
- `--feed` — this node's change feed, `<git-common-dir>/gov-feed.log`: one line per governance ref
  write the node made or saw, six TAB fields, `seq`, ref, kind, the commit's tree (`-` on a
  deletion), the commit (40 zeros on a deletion) and `seen-utc`. Every write through the one
  compare-and-swap writer appends once, and every claim read appends the cached commits it has not
  seen, oldest first. `--feed check [<file>]` holds the feed, or `<file>`, to what the governance
  refs this clone holds under `refs/gov/remote/` derive: exit 1 with one `missing`, `duplicate`,
  `extra`, `order` or `torn` line per finding, 0 otherwise. `--feed rebuild` writes the derived feed
  where none is present, `seq` from 1, and exits 2 naming one that is. `--feed print [--from <seq>]`
  replays every event at or after `<seq>`, in file order. It takes no slug and reads no remote;
  `UNATTENDED-STOPS.md` §7 is what the feed records. Every landing the lander makes also appends a
  `record` event per distinct key of each landed commit touching a record under `MEMORY_ROOT`: ref
  `refs/heads/<default>`, the record file's blob, `-` where it is absent after the commit, and the
  commit, each key once: one the feed already holds is left out. `--feed check` also walks from every
  such event's commit that any branch or remote-tracking branch reaches and holds the events to those
  walks' keys, as sets, naming `missing`, `extra`, `duplicate` for a key a second line holds, or
  `unread` for a `MEMORY_ROOT` that is no plain relative path or a walk git refuses; `--feed rebuild`
  then appends the record events of the remote default branch's tracking ref, and exits 2 with
  `feed: no record events were rebuilt: <why>` where none resolves.
- `--version` — prints the kit's own version and exits, touching no record. It is here because it is
  DECLARED, and a declared verb nobody documents is one nobody uses to answer the question this kit
  cannot answer for them: which build of it they are talking to. It takes no slug and no run, so it
  is the one verb safe to call before a run exists.

- `--hold` — the non-terminal stop. `--hold <slug> --code <c> --until <cond> --reason <text>`
  plus exactly one of `--reaped <id>` and `--keepalive-unreachable <node>`. Held `--until attend`, the run waits
  for the owner's attendance record, and the verb prints the owner's command and the line this session leaves
  running in the background to be woken by it. It writes `HELD`, the
  code, the release condition, the phase it was held from and the moment, and RELEASES the slug's
  lease; `--resume` is the only way out. The code comes from a SECOND closed vocabulary beside the
  halt codes, never an extension of them — a halt code ends a run and a hold code pauses one, and
  one list would let a pause be recorded as an ending. Every refusal is numbered and comes before
  any write: an already-HELD record, a dirty tree, an unpublished tip under `ANCHOR_SCOPE=published`,
  a code or condition outside its grammar, a keepalive neither reaped nor recorded unreachable,
  because a job still firing into a held run re-dispatches its units at the next tick, and a
  process the slug's driver recorded still alive once its orphans are reaped. `--code inherited-red`
  is the red attribution's to decide, never the run's: it is refused, check 83, unless the attribution
  record of the bar the `gates-run` fact names reads every red leg INHERITED or ENVIRONMENT on this tree, the
  run-state file and the paths that close staged excepted, as `--handoff --code owner-landing` is. One
  exception to the published-tip clause: under `--code platform-unavailable`, and only when the
  remote does not ANSWER, it accepts the unpublished tip and records it as `hold-unpushed`. In the
  SAME write it decides whether a DURABLE restart is owed and records `resume-owed` and
  `hold-streak`, printing the schedule name, its fire instant and the prompt for the agent to file.
  An optional `--pending-run <runId>` names the Workflow run of a review that deferred twice; it is
  recorded as `hold-run`, rewritten EMPTY by a hold without it, printed on the HELD checkpoint and
  named by a take-over's relaunch line, and a value outside 1 to 64 letters, digits, `_` and `-` is
  refused with the rest. Where `RUN_CLAIMS` is `on` it writes `held` into the run's claim once the
  record is staged, announcing on one line a claim it may not write. The contract is
  `UNATTENDED-STOPS.md`.
- `--restart-prompt` — `--restart-prompt <slug>`, the three prompt lines a HELD run's restart is launched
  with, printed for the node tick, which launches it once the fire instant has passed: the build and its
  worktree, the `--resume <slug> --scheduled <held-at>` call to make, and what to do where the driver
  refuses. Read-only and offline, so it reads the phase as RECORDED. The hold's reason is free text and
  is never in the prompt. A record that is not `HELD`, or that carries no `held-at`, prints nothing on
  stdout and one line on stderr, so the tick, which reads the lines, launches nothing.
- `--handoff` — the exit for a run whose work is sound and which an owner must land, or decide
  first. `--handoff <slug> --code owner-landing|owner-decision --reason <text>` plus exactly one of
  `--reaped <id>` and `--keepalive-unreachable <node>`. It is `--hold` with the condition fixed at
  `owner`, so every refusal a hold makes applies and no durable restart is owed, and it is the only
  producer of the two hand-off codes, which `--hold` refuses. It adds the landing recipe as a
  `handoff` row the owner is shown, and `units-at-landing` and `asks-at-landing` as `--close` writes
  them. `owner-landing` is refused over a bar that is not GREEN unless every red leg reads INHERITED
  or ENVIRONMENT;
  `owner-decision` is refused, check 91, over a record whose every decision row is picked or answered: it
  needs one still OPEN, withheld or legacy, or a pick the owner overruled. The contract is `UNATTENDED-STOPS.md` §2 and §4.
  The recipe's last command is `--settle`, through this kit's own repo-relative path. After its
  last refusal it makes `--park`'s refresh and records `refreshed-at` with its writes.
- `--settle` — writes what git proves onto a slug's live record. `--settle <slug>`. A hand-off its
  owner landed, which every deriving reader already reads `LANDED (attended)`, becomes `phase:
  LANDED` with `landed-by: attended` and `landed-derived`. So does one whose own commit is not on the
  advertised tip while its product is, by the test `UNATTENDED-STOPS.md` §12 states.
  An `ABORTED` record first committed before
  `HANDOFF_CUTOFF`, and a working record whose `--liveness` verdict is `STALE` or `UNBOUND`, gain
  `work-landed-at: <witness> <tip>` when the content predicate reads the run's own commits on the
  advertised tip and none reverted; the working one gains `abandoned` too and keeps its phase. It
  refuses, numbered and before any write, everything else, an unanswered remote and an undecidable
  predicate; a settled record is said so and not rewritten, and the re-run retries the run claim's
  status write over a claim of the record's own lease still `held` or `live`, so a first write that
  did not complete names this re-run as its remedy. It STAGES and never commits. The contract is
  `UNATTENDED-STOPS.md` §12.
- `--abort` — the sole producer of `ABORTED`. It requires a recorded reason, a HALT CODE from the
  effective vocabulary, and both agent-attested items, and no machine item: an aborted run landed
  nothing, so the machine items assert obligations it does not have, while the idle-wake is still
  orphaned and the parked decisions still unseen. The code is validated before it is recorded and the
  refusal names the legal set; it is the twelfth authored fact, and it exists because one terminal
  phase said a run stopped and never said why. From `HANDOFF_CUTOFF` an `ABORTED` record means
  DISCARD, and an abort naming a hand-off-shaped halt code, on a record first
  committed on or after it prints a notice naming `--handoff`, then aborts as asked; it never refuses.
  With both attested items met it makes `--park`'s refresh and records `refreshed-at` beside the phase.
  Where `RUN_CLAIMS` is `on` it writes `aborted` into the run's claim once the record is staged;
  a claim another session holds is announced and the abort still lands, which is how a run
  that lost its claim ends: `--abort <slug> --code claim-lost`. `budget-exhausted` ends a build whose
  spent budget's exhaustion row reads `close-incomplete`, or `park-for-owner` with the owner's
  disposition `none`, and is refused without that row or while an open unit has no defer row in force.

## The paths, in order

The unattended Skill is a ROUTER into this section: it picks the path and carries the commands a
render fills in, and this section carries each path's steps in their order, the condition that
selects each one and the section of the contract it answers to. This file is copied and never
rendered, so where the Skill shows a value only the render can give, this section names the
`.unattended.conf` key that supplies it: the scheduler calls are `KEEPALIVE_CREATE`,
`KEEPALIVE_DELETE`, the lander is `LANDER`,
the prompt token is `AUTH_PARAM`, the anchor is `ANCHOR_SCOPE`, and `unattended.sh` is the kit's
driver at the path the Skill renders. "The build method" is the memory tree's build-method guide,
and `M<n>` is a section of it. The Skill keeps four blocks a gate reads there: the directive table
with its scope rule, the two items with no override, the process-ledger rule, and the hold routing
under its Close heading.

### Before any path — the idle-wake

1. **The run's first act, before ORIENTING, not merely before preflight:** schedule the idle-wake
   with `KEEPALIVE_CREATE` at the `KEEPALIVE_INTERVAL` cadence and keep the id, because `--preflight`
   refuses without it. It sits above every path because the prompt and playbook paths orient,
   research, choose, write a build folder and push BEFORE their first verb, which is the longest
   unattended stretch a run has; a step written inside one path is a step the others do not run.
   `Resume` is the one path it does not bind: a resumed session inherits a job it did not schedule,
   so that path reaps before it schedules. A run that a kickoff's Step 5 starts has oriented already, and
   schedules it before the prompt path's step 2.
2. **What the tick runs, in order**, and only once this session's `--preflight` has written
   the run's record; before that it does nothing. A tick issued earlier meets a refusal that is
   expected and is never a signal to reap the keepalive `--preflight` is about to need: `--resume`
   refuses with check 10 when no run-state file exists, with check 26 on a re-run build whose
   previous record is terminal, or with check 58 naming another branch where this worktree's copy is
   a HELD or working record carrying a lease and this worktree is not on its run branch; under
   `in-place`, where a landed record stays LANDING until the next `--preflight` retires it, `--resume`
   prints nothing to resume and `--audit` then refuses with check 51.
   - `unattended.sh --wake <slug> --keepalive-id <your own id>`: `HEALTHY` ends the turn; `FULL`
     runs the two below.
   - FIRST, `unattended.sh --resume <slug> --keepalive-id <your own id>`. For the holder it writes
     nothing to the record, because liveness is derived from what `--liveness` reads and this tick
     moves it; where `RUN_CLAIMS` is `on` it reads the run's claim on the remote and renews it when
     due, and a claim another session holds refuses it at check 108, which you end with
     `--abort <slug> --code claim-lost`. The act refuses a session that no longer holds the slug
     before the second act runs.
   - SECOND, and only when the first neither refuses nor prints `still held`,
     `unattended.sh --audit <slug>`. After either of those outcomes this session does not drive the
     slug: acting on a `STALLED` verdict would re-dispatch units a live holder is driving, or a held
     run's units — the double drive the lease exists to stop.
   - A unit line reading `PROGRESSING`: do nothing. `STALLED`: stop the unit's task, record why with
     `--park` or a brief note, then re-dispatch that unit with a brief naming the stalled command and
     that it is skipped. Its figures are the tree's; whether a process is stuck is the
     process-monitor kit's question.
   - A registered task's `STALLED` line: read its heartbeat file first, stop the task — an `Agent` by
     its task id, a process tree through the process-monitor kit's reap, the `PROCMON_CMD` the
     project declares, because a stopped background shell can leave its detached children running —
     record why with `--park` or a `Decided:` line, run `--release-task <slug> --task <name>`, then
     re-run it bounded or leave it parked.
   - Whoever STARTS a background task registers it first with
     `--register-task <slug> --task <name> --heartbeat <absolute path>`, and releases it when it ends.
   - On `STALLED` act, and never end the turn by asking: the owner is absent, and a session bound to a
     non-terminal run has a stop-guard that refuses the stop. The probe is the run's heartbeat too:
     `--audit` is journaled like every verb but `--version` and `--plan` (protocol §2), so a stalled
     run reads as a gap in that journal rather than as silence.
3. **If the run never starts, reap it anyway.** Every path can refuse, and a job left by a run that
   never began is orphaned exactly like one left by a run that ended, with no run-state file for a
   later reader to find it through. `KEEPALIVE_DELETE` before you stop.

**What wakes a stalled run** is protocol §5's three actors, and all three read one predicate,
`unattended.sh --liveness <slug>`, the one to run by hand to see what they will see. The stop-guard
refuses a turn end while the run is non-terminal and not HELD, up to `STOP_GUARD_BLOCKS` times between two
commits of the run; the
stall-recorder writes an API-error end to the `stall` sidecar; the resume-tick resumes a run from
another process on the verdicts §5 names as acting, not `STALE` alone. The tick's registration line
is in the kit README.

### Which path — the opening fence

Before any verb, a value mixing a slug and ids, or a prompt naming both, is refused: say so, print
the two legal forms — `/unattended <slug>` and the scaffold route — reap the keepalive, and stop. A
run cannot extend a committed mandate, so a mixed value has no honest reading. A topic with no
playbook is the AUTHORING path, never the playbook-run path: preflight refuses a `playbook:` that
does not resolve at BASE, so a no-playbook start never reaches it. Making a playbook and following
one are two acts with two authorizations.

### Start a run — `slug`

0. **Read the build method WHOLE, before anything else.** Not conditionally: every directive in the
   Skill's table points at a section of it, so a run that has not read it is bound by a set that
   resolves to nothing, and `--preflight` refuses a tree where it is absent. Two rows carry a
   consequence before you waive them. **`reuse-first`**: the `reuse-probed` item reports the waiver
   and its recorded reason at `--close`, and where the project sets a reuse-evidence cutoff the memory
   gate refuses a spec whose §10 lacks EITHER the recall terms or a probe result; a waived run's spec
   §10 still NAMES the waiver, which the gate accepts as a finding. **`land-once-done`**: the
   Definition-of-Done item that observes completeness stays, and still owes an override at close
   unless every unfinished unit is carried forward (`UNATTENDED-STOPS.md` §15).
   Neither `recipe` row states its rule, deliberately: following a declared procedure to the letter
   IS the pass loop and its regrounding rule (M7), and recording what was produced IS the wrap-up
   derivation (M9).
1. **The build folder IS the authorization, at the anchor `ANCHOR_SCOPE` declares** (protocol §1,
   which states what each anchor costs; the run-state file records which one was used). On the
   **default-branch** anchor the folder was committed before your branch existed, and preflight
   REFUSES a folder you created. Under **published**, the tip the remote advertises for your OWN
   branch also counts, but only where the folder declares `authorized-by: prompt` or `recipe`; a
   `slug` folder, which is what no `authorized-by:` key means, is refused there. Under **local**, a
   folder committed anywhere in HEAD's history counts, in every mode `slug` included, with no push.
   You do not create the run-state file; preflight does.
   - **Not on the default branch? PUSH YOUR BRANCH FIRST** under `published`: an unpushed commit
     authorizes nothing, and the refusal names the branch the remote does not advertise. Under
     `local`, COMMIT and do not push: the run may start from the worktree branch, or the local
     default branch, that wrote the folder. Under any other value only the default-branch anchor
     counts, and the build has to be landed first.
   - **A build already run once is not closed to you.** A `RUN.md` in a terminal phase is RETIRED by
     preflight to `RUN.<phase>.<blob8>.md` beside it, and a fresh one starts; stdout names both paths.
     Never move, edit or delete a finished record yourself. Where you add to the folder first, a new prompt
     record say, `--open-build` commits that with its render and then preflights.
   - **READ the README — it is also the ROSTER.** Its authored Units table is the build's roster
     (M2), and its Start-here section carries the state, the classification and the next action.
2. **Only if the invocation named a directive to waive: THIS IS THE LAST OWNER TURN.** Otherwise skip
   it. Ask ONCE, one `AskUserQuestion` covering every named handle, in groups of four at most, the
   call's own limit. **DEFAULT-DENY**: a handle named but not confirmed WITH A REASON is not waived —
   the flag requests the question, the answer grants the waiver. Carry each confirmed pair into step
   3 as `--waive <handle> --reason "<text>"`, and say what the waiver costs for the two handles step 0
   names. From the next command on nobody can answer: `--waive` is accepted by `--preflight` alone,
   and only while no run-state file exists or the set matches the recorded one, so a re-preflight
   after a compaction re-issues the recorded set.
3. **Preflight**, handing over the idle-wake id and any confirmed pairs:
   `unattended.sh --preflight <slug> --keepalive-id <id> [--waive <handle> --reason "<why>"]`. Its
   refusals are its verb entry's, each names itself, and it writes nothing until all pass. It does
   NOT refuse because another build is live: it announces the concurrent runs and continues. A
   FIRST preflight, with no run-state file yet, refuses a branch that carries what opening a build does
   not write (check 114, `TOOL-aProppedDoor-1`), and prints the recovery: a fresh worktree off the tip
   that was measured. Outside the build's folder an opening writes this build's one registry row in
   `<memory root>/project/readme-contract.txt`, and the bytes that the renderers of the default branch give
   for a generated index, a parent build's README and the two hook files. Under `in-place` the measure is
   the advertised tip alone, and the local default branch where the remote gave none; under `primary` it is
   both, and an index passes by its path. The bytes come from the run-gates kit's `regen.py --expected`,
   which can take minutes; without that kit an index passes by its path and a `NOTE` says so. One line
   names the tip that was measured. One line
   before `preflight OK` states the spec-audit posture —
   `unattended: spec-audit — opted in by README spec-audit: <date>`;
   `unattended: spec-audit — opted in by project default SPEC_AUDIT_DEFAULT: <date>` when the README
   declares no key (`TOOL-aBlindedTrial-7`; the README key wins whatever it says); or
   `unattended: spec-audit — not owed (opt-in)`; or, where the policy key `review.design` read at the
   default-branch side of BASE decides (`TOOL-dDeclaredLoop-19`), `unattended: spec-audit — opted in
   by policy review.design: <value> · <date>` under `owed` or a Tier-2 spec under `owed-above-tier`,
   the date BASE's, and `unattended: spec-audit — not owed by policy review.design: <value>` under
   `off` or `owed-above-tier` with no Tier-2 spec; a policy file that does not read there is check 55.
   Where no default-branch side of BASE is observed, `unattended: spec-audit — review.design unread: no
   default-branch side of BASE was observed` comes first and the key reads `opt-in`.
   Where none of those owes it and the build's folder at BASE holds the owner's placed `spec audit`, a
   disposition record of `item.entry.place` disposed `breakpoint` that `placement.py breakpoint`
   writes (`TOOL-dPlacedRequest-5`), the line reads `unattended: spec-audit — opted in by placement,
   the owner's placed spec audit at BASE, so it is owed: <date>`, the date BASE's; it only adds.
   Each ends ` · design.coverage.semantic <value>`, which says when a Design exit owes a coverage reading: `every-exit`,
   `with-spec-audit` or `off`. Where `SPEC_CARRIES_CUTOFF` is blank or the design view does not name the build, it is
   `off` whatever the policy says, and ` · no coverage reading is owed, <why>` comes before it.
   The audit is OPT-IN per build (owner ruling of
   2026-09-20, `TOOL-aBlindedTrial-6`); the README key is read at BASE and the project default at
   the default-branch side of it, so a working-copy edit opts nothing in or out, and a value that is
   not a date is a refusal. **The opt-in is the OWNER's, never yours** (`TOOL-aWardedAudit-4`): do
   not write `spec-audit:` into a README you author, which preflight refuses under `authorized-by:
   prompt` or `recipe` (check 89), except a `prompt` README whose prompt record at BASE quotes the
   owner asking for the audit (owner, 2026-10-05). An `improve:` key is the owner's in the same way: one you author is
   ignored at the closing review and never refused. `not owed` names the owner's cue, two or more
   units or a FORKED spec: carry it to the wrap-up and decide nothing. Keep the line: the harness
   call needs it, and after a compaction `--status` carries it as `· spec-audit <date>`.
   The lines after it list the owner-only writes, read in one call out of the build's live specs, or out of
   its `DEFERRED` ones where none is live, as after a spec run:
   `unattended: preflight — owner-only write: <unit> declares .governance/policy.toml and names <key> <key>`,
   one for each unit whose Files touched holds that file, with the keys its Scope section names. They refuse
   nothing. You never commit that file, unless `policy-file.guard` as landed opens it to a run: name each
   key at the wrap-up as the owner's to set, and build so that nothing waits for the value. `none of <n>
   live spec(s)` says no spec declares it, `none of <n> DEFERRED spec(s), none being live,` says so of the
   `DEFERRED` ones, and `unreadable:` says the list was not made. A unit with no spec yet and a spec that
   leaves the file undeclared are not seen; `policy check` reds the unit that adds a key with no reader
   (`TOOL-aPunctualDriver-4`).
4. **`/session-kickoff`, if the project ships it — after preflight, never before.** Its unattended
   hand-back fires only when a non-terminal run-state file exists, which only `--preflight` creates;
   a kickoff that runs first opens the build itself, by its Step 5, before this path has asked its waivers,
   or, where no run can open, stops for a go nobody is present to give. Run here, it buys the manifest
   audit, the pointer map, the tier rule and the front-loaded traps. Skip it silently where the project has
   no such skill.
5. **If the README carries `asks:`, read `UNATTENDED-ASKS.md` whole before the first roster row.**
   Orient per mandated ask, ending each in one state (§3); hold an ask graded not ready on an owner
   call, never a guess (§4); file a discovery in this build's own `BACKLOG.md` with its `SEV` row in
   the same commit (§5); touch a dead path in another build's ask only under the repoint rule (§7).
   Authority is protocol §1's `may:` rule, and nothing an ask carries adds to it. The build's first
   spec commit carries the README as `gen_build_index.py --write` renders it, without the scaffold's
   `status: OPEN` (§1).
6. **A pre-flip BASE is parked, never relocated.** When preflight's notice says `BACKLOG_MODE`
   differs between the anchor and `HEAD`, or the branch forked before the tree switched to per-build
   backlogs, park `--withheld permission` with the recipe the memory-tree kit's `migrate_backlog.py
   --recipe` prints. Never run `--relocate`: a relocation is the owner's merge.

### Ids go through the scaffold

A run may not write the folder that authorizes it, so an id list reaches a build only through a
README the OWNER lands (`UNATTENDED-ASKS.md` §1).

1. `unattended.sh --preflight "<the value>" --keepalive-id <id>` — the ids, the ids a prompt names,
   or a filing home's slug, quoted as one argument. It refuses by design and writes nothing, printing
   the scaffold recipe with your tokens, or for a filing home the recipe beside that folder's asks.
2. **Relay the recipe to the owner verbatim.** Do not run it: the scaffold stages a README the OWNER
   commits and lands, which is what makes it an authorization.
3. **Reap the keepalive and stop.** The next run is `/unattended <slug>` on the landed folder.

### Start a run from a PROMPT — `prompt`

**Only when the invocation carries `AUTH_PARAM`, or when the kickoff's Step 5 sends a request on.** Each
IS an authorization gesture; inferring one from wording would let a description of a build start one, and
Step 5 sends on only a task that needs a build. With neither, no prompt path. The fence binds a
playbook-authoring start exactly as it binds a code one.

**A request from Step 5 is the prompt itself**, the opening whole. Whether it is the owner's or another
session's, and what the record then says of it, is Step 5's rule "Whose words count".

**The value is everything after the token to the end of the line**, one layer of surrounding quotes
stripped, and it is a path to a prompt file or the prompt itself. Test for the FILE FIRST; a
relative path resolves against the repository root, never the session's own directory.

| The value | What it is | What you do |
|---|---|---|
| no whitespace, names a readable file | a path | read it; the FILE'S CONTENT is the prompt |
| no whitespace, names nothing readable | a refusal | say the path did not resolve, and stop |
| has whitespace, names nothing readable | the prompt itself | take it verbatim |
| has whitespace AND names a readable file | a refusal | say the value is ambiguous, and stop |

The file test runs first because a quoted path containing a space arrives as one argument with
whitespace in it; reading that as a prompt would silently make a file the whole scope of the build.

- **A prompt that NAMES IDS is not this path**: take the scaffold route with those ids and write
  nothing, since a run that wrote its own ask mandate would be authorizing itself.
- **This path needs `ANCHOR_SCOPE` to be `published` or `local`.** Under `default-branch` no folder
  you author can resolve, so say so and stop, writing no build folder nothing can authorize.
- **`authorized-by: prompt` in step 3 is not bookkeeping.** Omitted, the folder reads as `slug`, which
  this anchor refuses, and the refusal arrives AFTER the push with no owner turn left.

The steps are ORDERED: everything before the push is provably older than the commit that authorizes
the run, which makes "the owner was asked at the start" a property of the commit graph.

1. **Orient from the prose**, in the kickoff engine's manner, its steps 0 to 4; where a kickoff's Step 5
   led here, that kickoff was this step: decide each brief item's disposition, as below, and start at
   step 2. Derive every field you can from the prose, the memory tree and the code, and do not ask yet. **RUN the orientation
   probes here, before step 3 writes the roster** — the engine's step 4 names which; a seam or prior
   record found after the roster is pushed costs a commit and a push to re-decide. **Decide every
   brief item's disposition here too**, from those probes, for step 3 to write; it is part of the
   authorization, so a later change of mind is a parked entry, never an edit.
2. **Decide whether to ask, ONCE.** The field set is the kickoff checker's,
   `bash <check-script> --task-skeleton`. ACCEPTANCE and GATES are disqualifying; any other gap is
   askable once. **The only owner turn there is**: one `AskUserQuestion`, every gap in it, four
   options at most per call. If ACCEPTANCE or GATES is still missing after it, stop without writing
   anything: no run started, so `--abort` and `--park` refuse with no run-state file, and protocol
   §13 exit 5 does not reach here. **The call is MANDATORY when step 3's `## Drawn from the session`
   holds a quote**: it then carries the brief and asks the owner to accept it, edit it or cancel the
   run, beside any gap question. A cancel writes nothing; an edit is folded into the brief before
   the commit, with no second confirmation. A brief quoting nothing keeps the rule above: ask only
   for gaps.
   **Then, before step 3, start clean**, against the tip check 114 measures an opening by: `<tip>` is
   `<remote>/<default>` under an in-place `LANDER_MODE`, after a `git fetch <remote>`, since a commit the local
   default branch alone holds is a stranger there, and the local default branch, fast-forwarded first, under
   any other value. When the session's tree is dirty, or its branch carries a commit `<tip>` does not, create a
   worktree on a new branch cut from `<tip>`, and do step 3 onward from it, by absolute path or `git -C`:
   `git worktree add --no-track -b <new-branch> <worktree-root>/<slug> <tip>`, where `<worktree-root>` is
   this node's root in the charter's node registry, or the charter's worktree bootstrap script where
   it names one. The session's own tree, and any edit in it, is never touched; the resume tick and
   the lander find the run in its new tree. A clean tree whose branch carries nothing starts in place.
3. **Write the build folder**, `builds/<slug>/README.md` under the memory root, with the front-matter
   keys `slug`, `opened`, `ids`, `authorized-by: prompt` and `status: OPEN`, and the generated-region
   marker pair `gen:build-index` with its close, or preflight refuses at step 5 that *the build
   README's generated markers are malformed*. **Type no `node`, `roster` or `streams`**: the index
   generator derives them and refuses them typed. It wants `status: OPEN` only while no spec carries a
   status header; from the first one on, `gen_build_index.py --write` takes that line out and refuses
   any other value. **Write no `spec-audit:` key yourself**: a run may not opt itself into the audit,
   and check 89 refuses the key. Where the owner's prompt asks for the audit, step 4's verb writes it
   from the record.
   **The prompt goes to a RECORD, never into the README**: under `builds/<slug>/prompts/`, carrying
   its `**Serves:**` line and, where the value was a path, the path it came from — the bytes travel,
   because the authorization may not point at a file editable after the run starts. Not the README:
   its heading canon is closed and its slots carry byte ceilings; its marker matcher reads column 1
   blind to fencing, so a prompt quoting the marker plants a second one; and a malformed record reds
   the memory gate here, where you can still fix it. The README states the build in its own words
   and points at the record; clarifications ride the record. The roster may be provisional.
   **The record stands on its own**, because a resumed session or a later reader holds no
   conversation: `## The prompt` verbatim, then three sections in this order, each non-empty.
   `## The brief` holds the `###` sub-heads `bash <check-script> --brief-skeleton` prints under it,
   in that order and each non-empty, `### Items` as numbered `1.` lines. Each item is one line ending in the disposition step 1 decided:
   `[planned <unit-id> ...]` (step 1 decides all four) `[stale <evidence>]` `[duplicate <n>]` `[parked <reason>]`.
   Every `planned` id is a roster unit, every roster unit is planned by some item, and a `duplicate`
   names a `planned` item, or preflight refuses at check 115. `--close` then wants each `planned`
   item's units CLOSED, a superseded one's successor in its place, unless a `--park` item opens
   `brief item <n>:`, and a `parked` item always parked so. `## Drawn from the session` quotes, verbatim, every passage
   the brief relied on, each followed by `— owner, <turn or time>` or `— agent, …`, since a brief may
   rest on your own earlier proposal; it is the single line `none` when the brief relied on nothing
   outside the prompt. `## Owner confirmation` holds step 2's question as `Asked: <verbatim>` and the
   reply as `Answer: <verbatim>`; with `none` above it reads
   `not asked — the brief draws on nothing outside the prompt`. From `PROMPT_BRIEF_CUTOFF`,
   the first preflight refuses a record that breaks this shape and a build with no such record.
   A `spec-audit:` ask counts only inside `## The prompt`, never in a section the run wrote.
   **Before writing the build folder, place the prompt**: record it with `--request <file>`, place it
   under the content key that prints with the loop kit's `placement.py place` and `check`, and write
   the passed block under a `## Placement` section of the record, its `request: <content key>` line
   first. From `PROMPT_BRIEF_CUTOFF` the first preflight refuses at check 119 a record with no such
   section, a disposition that opens no build (anything but `new`, `patch` and `repeat`) and a block
   `check` refuses, so a prompt that continues or amends a live build is routed there instead.
4. **Commit, then PUSH THE BRANCH**: `unattended.sh --open-build <slug> --keepalive-id <id>` does both, in
   that order, over the folder you wrote. Where the owner's own words ask to attend, `/build` opens it held,
   with `--open-build <slug> --attended`. It adds the README's registry row, renders the index and commits
   all three; under `published` it pushes the branch, without which `the remote advertises no tip for the
   branch this run is on, so nothing published authorizes it`, and under `local` no push is owed.
5. **Preflight** is that verb's last act, as on the slug path; it records the mode from the commit. A
   refusal here leaves the commit standing and names it: repair what the check names, then run the same
   command again. Only a run with a directive to waive takes steps 4 and 5 by hand, since `--waive` is
   `--preflight`'s alone.
6. **The kickoff hand-back**, at the slug path's step 4 and for its reason. A kickoff that led here in this
   same tree is not run again: make and commit the manifest repair its Step 2b noted. In a worktree that
   step 2 cut, the kickoff runs there now, inside the live run, and makes that repair itself.

**After any later roster change, commit AND, under `published`, PUSH before the next authorization read**: a roster
grown and committed but not pushed blocks `--close` on `authorization-reachable`, which has no
override. `researched` and `solution-tested` are scoped `all`, and M12 decides when a build owes them.

### Start a PLAYBOOK run — `recipe`

A playbook exists and the owner wants N pieces from it; the run FOLLOWS it to the letter. `recipe`
turns on the playbook resolution at BASE, the two piece-scoped Definition-of-Done items and the two
`recipe`-scoped directives. **The mode is for DECLARED CONTENT** — pieces landing where the playbook's
`outputs` globs say — and an ordinary code build takes the slug or the prompt path; the refusal that
was to enforce this was withdrawn unbuilt, so it is prose you keep, on both entry points.

0. **Read the build method WHOLE, and the playbook whole**, then the playbook again per piece: it is
   segmented for that. Writing the build folder yourself needs `published` or `local`, for the
   prompt path's reason, and under `local` the commit is enough; where the owner landed the folder
   first, any anchor works and step 4's push is skipped.
1. **Orient from the playbook**: what one piece IS, where pieces land, which checks run over one and
   which over all N. What it leaves open is usually the COUNT, and which location when its `outputs`
   globs admit more than one.
2. **Decide whether to ask, ONCE**, as on the prompt path; from step 4 on nobody can answer. The field
   set is narrower, so the ordinary case is no question at all.
3. **Write the build folder** with the keys and the marker pair of the prompt path's step 3, but
   `authorized-by: recipe` in place of `prompt`; plus `playbook: <repo-relative path>`, resolved at the
   pinned BASE and not at HEAD, since a playbook this run wrote is not one anything older can vouch
   for; and `pieces: <n>`,
   the count the close is measured against, where absent, non-numeric or zero is a refusal.
4. **Commit, then PUSH THE BRANCH**, in that order, where you authored the folder: `--open-build` does both
   and goes on into step 5.
5. **Preflight.** It resolves the playbook at BASE and refuses one declaring no output globs, no piece
   grain or no declaration block — fix those in the playbook and land it, never in the working tree.
6. **The kickoff hand-back**, at the slug path's step 4.

**Record each piece as it is made**, with `--record-piece` per piece and `--record-set` once over all
N: the two piece-scoped items read the records, never the transcript. A piece record is hash-joined
to its piece, so editing a piece after recording makes the record STALE. The set's identity is the
ordered list of this run's piece hashes, DERIVED, since a caller naming its own set could name one it
did not produce. **Never edit the playbook you follow**: propose with `--propose`, joined to the step
that provoked it, and the amendment is a separate authoring run.

### Author a PLAYBOOK — `prompt`

A run that MAKES a playbook takes the PROMPT path, never `recipe`: it has no playbook to name, and
its diff lands outside any declared output glob. Research the subject and the code the pieces relate
to, decide what one piece IS, then write the playbook from the memory tree's `PLAYBOOK-TEMPLATE.md`,
whose canon is closed; the build method's M12 binds the research and the test. Validate with the
kit's `check-playbook.sh`, which grades every tracked file carrying a declaration block, so a
playbook that does not validate cannot land.

**The playbook must be older than the BASE of the run that follows it.** Whenever the following
run's build folder was committed before that run, preflight refuses a playbook the run committed
itself, under either anchor, with *a recipe-mode build README names a playbook that does not resolve
at the pinned BASE*. The one unprotected state is a run authoring BOTH its build folder and its
playbook under `published`: nothing refuses it, so **land the playbook in its own earlier run, then
start the run that follows it.**

**Amendment rides this path.** Proposals accumulate on the run-state files of the runs that found
them; an owner-instructed run reads them, edits the playbook and lands it. CHECK, not a gate: cite
the proposals acted on, and say which were declined and why.

### Produce pieces ATTENDED — not a run

An owner is in the loop: no authorization, run-state file, phase, idle-wake or Definition of Done.
The merge bar still sees what was PRODUCED: the per-piece and set records are tracked files the
playbook leg reads without knowing who wrote them. That leg CLASSIFIES and reports the pieces; what
BLOCKS on its counts is `--close`, which this path never calls. The set record is graded here too: the
`playbook set check` leg reds one that is superseded, failed or an orphan, so record the set again
after any piece is recorded again. Both writers take a records ROOT instead
of a slug — `--record-piece - --records-root <root> ... --run <label>` and `--record-set -
--records-root <root> ... --run <label>` — the root being the playbook's own `records` declaration.
Leave `--set` out and the driver derives the set, that run's piece hashes sorted in the C locale and
comma-joined. `--set <hash,hash>` is a CLAIM instead: take the hashes from the piece records just
written, not from memory; they are trimmed and sorted the same way before the write, so their order
is free, and the set check reds a list naming other hashes. The code-build CHECK binds here with no machine half at
all, and the kickoff engine's exit list has no entry for this path, deliberately.

### While it runs

- **No merge bar and no self-test suite inside a pass**, yours or a dispatched agent's (M6). A pass
  verifies with the direct check its spec names; a unit needing a suite verdict returns the need.
  The bar runs ONCE at `VERIFYING`, after the last unit is terminal: `--close` runs the plain bar for
  `gates-green`, and kit work owes the flagged form the Close steps spell. Where a pass touched files a leg
  guards and you judge a bar necessary, the plain bar with no flag is the scoped form, at the main
  loop. gate-guard.js refuses a `GATE_FULL=`/`GATE_SELFTESTS=` prefix, a self-test runner or any
  `*.test.sh` on the run branch until the record reaches `VERIFYING`, sidechain agents included. The
  move into `VERIFYING` announces, under every `LANDER_MODE`, when the run's range touches a path
  `SELFTESTS_OWED_PATHS` declares; the driver sets `GATE_SELFTESTS` nowhere.
- **The process ledger** is the Skill's rule: the driver records every command it starts and reaps
  only those, once their driver is gone, and `--status` prints `orphans <n>` while any wait.
- **Keep the phase honest**, and give every phase claim a WITNESS — a sha, a tag, a run id. A claim
  with no witness is skipped by the oracle that would judge it. Move it as each pass ends with
  `--phase <slug> <PHASE> --witness <sha>`; the members are named for the build method's pass kinds.
- **Pick every fork, and record it** with `--park <slug> --item "<question>" --reason "<options
  seen, and why this one>" --pick "<resolution>"`, the only route a gate reads. Only an act of the
  protocol's "What still waits for the owner" is withheld, with `--withheld <class>` in place of the
  pick. Re-running with the same question, reason and tail is a no-op; it is refused on a finished
  record, where `--abort` is the verb.
- **A STRICTLY BENEFICIAL discovery is ADOPTED, never left as a question** (protocol §11): one that
  makes an observable this repo already MEASURES strictly better, makes nothing it measures worse,
  and survives M3's vetoes joins this build now through `--rescope --act add`. One failing the first
  two clauses, or tripping a veto, is an ask filed in this build, and the run goes on. A BLOCKER
  between you and your own landing is a discovery.
  Scope that lands on the default branch during the build, an ask or a ruling, is no discovery: it
  joins a later build. A repair of a unit this build has just built is a fix pass of that unit, not
  a new one (M4).
- **A playbook you FOLLOW is not one you may edit**: `--propose <slug> --item "<amendment>" --step
  "<step>" --reason "<what provoked it>"`. Nothing blocks on a proposal, `--status` counts them
  apart, and one amendment against two steps is two rows.
- **Record what each build pass was handed**: write the brief as a tracked file under the build's
  `prompts/`, then `--brief <slug> --unit <unit-id> --path <file>`. A `history` kind; an unchanged
  re-brief is a no-op and `--status` grades the LATEST row per unit.
- **Record a verdict where a check ran over content**: `--record-piece` per piece and `--record-set`
  once over the set, with `--verdict PASS`, `FAIL`, or `NA` for a leg whose declared coverage mode
  is dark. The verdict is validated for SPELLING alone — nothing compares the word to an outcome.
- **When building uncovers what speccing could not, AMEND — do not stall** (M2, M3):
  `--rescope <slug> --act retire|supersede|add|defer --item <unit-id> [--successor <unit-id>]
  --reason "<what building uncovered>"`; `defer` is the close's carry-forward act, below. The
  README's GOAL statement may not be amended and a governance carrier's stated constraints are out
  of reach. An id in the units region never LEAVES it: retiring is a status flip to `WONTDO` with a
  successor or reason, because the authorization compares BASE against HEAD as a subset. `retire`,
  `supersede` and `defer` are surfaced-class rows your `parked-decisions-surfaced` attestation must
  cover; `add` stays history.
- **Before a spec is rewritten or a unit dispatched, COMPARE the remaining specs with one commit** (M2).
  One read-only role agent, `gov-researcher` where the roles kit is installed, reads every unit that is
  neither CLOSED nor WONTDO against one sha. It makes each criterion's observation there, or probes the
  landed function that took its place, and tests the `Red when:`. The main loop makes the observations
  that need a gate or a leg's command, at the same sha. The return is one research record, committed
  with `Pass: none`. One comparison takes the whole remaining set. A later one reads again only the units
  that were corrected, or whose named paths moved, since the last compared sha; with none of either, the
  earlier record stands. Each unit gets one sort, and a unit that fits neither of the first two is a real
  build:
  - **nothing left** — every criterion is observed and every scope item is there, at most under another
    name. Close it, as the next bullet says.
  - **small edit** — a criterion is false as written, or a scope item was settled another way. Correct
    the spec first, with a rev bump, then compare that unit again.
  - **real build** — a behaviour or an arm the spec asks for is absent, or any product path must change.
    Dispatch it.
- **Close a unit with nothing left in a records commit of its own.** It is no pass. It is legal only
  where every unit its spec consumes from is CLOSED, the unit has no open dispatch, and no path its spec
  names has moved since that sha; where one has, compare the unit again. The commit holds the acceptance
  ledger, whose head names the observer and the sha, one deviation record per changed name, the spec's
  CLOSED header and the rendered indexes. Where it holds a deviation record, the same commit FOLDS it: the
  spec's header moves one rev, and its revision log gains a line naming the record. Run
  `build_records.py fold` ONCE over all the commit's records: it takes only `spec-revised` ones, the spec's
  text already moved and the `Risk` editorial or additive. Where it declines any, it folds none, and the
  spec writer folds ALL in one rev bump and one revision-log line. An unfolded `spec-to-code` record reds the
  `routed commits name a specced unit` leg at the closing bar and the push, in a build opened on or after
  `DEVIATION_BUILDS_CUTOFF`, and no check names an unfolded `spec-revised` one. The commit holds no path
  outside the record surface: the build's folder, the shared records and the generated indexes. Its
  subject names that unit and no other, and it carries NO `Pass:` trailer: `Pass: <unit-id>` is refused
  without an open dispatch, and `Pass: none` makes `next:` offer the closed unit again. No check reads
  the observer, the sha or the producers.
- **Before dispatching a pass, DECLARE its write set** (M6): `--dispatch <slug> --pass <unit-id>
  --writes <path> <path>`. `--writes` takes every path up to the next flag: a whitespace-joined
  value splits into its paths, and the flag may repeat. It refuses two passes claiming one file other than a generated output
  and a pass claiming a shared mutable record; a generated index alone is fine and only the index
  WITH its generator is refused. A `--writes` naming the run's own run-state file is removed from
  the declaration with a note, because every pass commit carries that file, and a path containing it
  is still refused. Whether a file is a contract the sibling reads is a judgement no verb makes. A
  path the pass finds it needs while building takes no second declaration: `--check-commit` decides
  it. Declaring again BEFORE the commit still reserves a path against a sibling: every row at one
  anchor stands and the pass may write their union, which `--dispatch` prints as `dispatch effective`.
  A narrower row is accepted and frees nothing, and a row at a LATER anchor is a new pass, graded on
  its own. **End the pass commit's message with a `Pass: <unit-id>` trailer**,
  and a commit naming a unit but no pass with `Pass: none`,
  except the records commit that closes a unit with nothing left. Where the `commit-msg` hook runs
  `--check-commit`, a pass commit staging an undeclared path another open pass holds is refused, naming
  the holder, and any other undeclared path goes through with a line naming it. Two passes in trees of
  their own that hold each other's paths would both wait: defer one with `--rescope --act defer`, which
  frees its paths, merge the other, then set the first one's spec back to INPROGRESS and dispatch it again.
- **Drive the build as ONE program** (M6 `passes-harnessed`, protocol §12): the build harness runs
  SPEC, then — only where the build or its project declares the audit — AUDIT and DISPOSAL, and hands
  back the ordered roster on a terminal `--review` verdict, or at SPEC completion when the audit is
  off. Pass `specAudit: <date>` when the preflight line read `opted in by README spec-audit: <date>`
  or `opted in by project default SPEC_AUDIT_DEFAULT: <date>`, or any other `opted in by` line, and omit
  it on `not owed (opt-in)`; pass `coverageSemantic`, the value that same line ends on after
  `design.coverage.semantic`, so the coverage lens runs where the next Design exit owes its reading;
  the fan-out hook compares the value with the run's pinned `spec-audit` fact and refuses any other.
  A caller passes `disposal`, the value of the `spec-disposal:` line `--plan <slug> --paths` prints,
  and omits the arg on `absent`. That line is the one answer `SPEC_FOLD_CUTOFF`, the run's first-commit
  date and `review.spec-audit.disposal` give together: `by-nature`, `promote-all`, `absent`, or
  `refused - <why>`, with the run dated today where no run-state file exists and the key at its kit
  default where no policy kit resolves. Under
  `by-nature` every `units[]` entry also carries its `planState` and `rev` from
  `--plan <slug> --paths`, because a disposal naming a unit with no `planState` is refused and its
  hand-out carries no roster, and a fold into a unit no audit read compares against that `rev`.
  The harness writes a spec only for a unit that is DUE: each of its parents is terminal or in flight. A
  unit's parents are the ids its scope row names, passed as `units[].parents`, else every unit of a lower
  order. Pass `inFlight`, the ids after `in flight:` on the `start:` line, and `deferred`, the ids whose
  status column in that `--plan` reads DEFERRED: a deferred unit does not hold back a unit whose parents
  come from `order`, and one that names it in `parents` stays held. The hand-out's `later` names
  each unit held back and what it waits for. Call the harness again, fresh, once a unit is dispatched or
  terminal and nothing is being built in the run's own tree. Under a declared audit that call also passes
  as `round` the next round no call of this build has used, and as `auditIds` the due units that get their
  specs in it. Where no spec audit is declared, pass
  `commitSpecs: false` too: the harness then leaves the specs it orders to the next records commit, and
  its `nextAction` says so. It refuses that value beside `specAudit`.
  The unit harness then builds ONE unit per call from its brief and its spec. The units the `start:` line
  names build at once, at most two, each pass on a branch of its own: `--dispatch` and `--brief` for
  each unit, one records commit, then one harness call per unit carrying that commit as `passBase`
  and `writes`, and `pass-tree.sh --merge` for each committed pass when it returns, or `--remove` for an
  uncommitted one, as that tool's header states. The second may start while the first runs. A unit named
  alone with none in flight may be built in the run's own tree, and then nothing starts beside it, since
  the merge needs that tree clean. A pass does not declare the build's own README, even where its spec
  names it. A supervised build passes over the `start:` line and launches the one unit `next:` names.
  Every call is made by
  `scriptPath`, never by `name`: the fan-out guard's read-window narrowing is conditional on
  `scriptPath`. **Every harness call also carries `roles`**: the JSON the roles kit's
  `handoff.py harness-args <harness>` prints, `<harness>` being `unattended-build`, `unattended-unit`
  or, for the closing review M8 composes, `tier2-review`. **It also carries `efforts`**: the JSON
  `handoff.py stage-efforts <workflow> --model <id>` prints for the workflow that call runs —
  `spec-write` for the build harness, `build` for the unit harness, `closing-review` for the closing
  review. The policy key `review.design.effort`, where set, is the level of the spec audit's three stages there,
  below a `roles.effort.<workflow>.<stage>` key alone, and the build harness forwards it to the audit
  (`TOOL-dIndexedDesign-3`). **The build and review harness calls also carry `retries`** beside `efforts`: the integer
  `policy.py get roles.retries` prints, how often a stage that only reads and returns nothing is spawned
  again; the build harness forwards it to the audit. A stage that writes is spawned once. `<id>` is the model in use: the session's own model id, exactly as the session's
  environment states it, read again at each call. A direct role spawn's `Agent` call carries `effort`
  too, its role's value in the JSON `handoff.py role-efforts --model <id>` prints; the roles kit's
  README states the limits. **A unit harness call whose `roles` names a `builder` also carries
  `facts`**: the JSON list `handoff.py facts --build <slug> --unit <unit-id> --input prompt=<briefPath>
  --input spec=<specPath>` prints, cut immediately before that call, after its `--dispatch`, which the
  hand-out's `dispatch.cutFacts` names. The child hands the brief and the spec as that content, and
  refuses a typed call without `facts` or with a list cut from another brief or spec. **A typed call
  also carries `divergence`**: the value `policy.py get build.divergence` prints, read once before the
  first unit dispatch, which the hand-out's `dispatch.readDivergence` names; the child refuses a typed
  call without it, and an untyped call with it. With no
  `.claude/roles.json` the roles kit is not installed: pass no `roles` and no `efforts`, and each
  harness logs its per-stage fallback. A session started
  before the rendered agent types existed cannot spawn them: it passes none too, and once the spawn
  guard has landed it holds and a fresh session takes over. Read the build method WHOLE before the
  first call. The child runs no gate, suite or
  bar, verifies with the one check that exercises its change, and bounds every command, skipping and
  naming a non-code command that does not return in its bound. The call carries `scratch: <your
  session scratchpad, absolute>` and refuses without it; the child refuses too, without the key or
  with a `ground` that does not name it. **Every call also carries `base: <the run's pinned base
  fact>`**, audit on or off: it pins the spec audit's checklist and the spec commit's checklist at
  the base the run was authorized at, and the harness refuses a declared `specAudit` without it.
  - **A review the platform killed DEFERS**: on `exit: 'deferred-platform'` nothing was recorded or
    built. Every returned agent's result is on disk where the audit ran its judges untyped, under
    `workerType: 'none'`; under `roles` none is, and the hand-back's `next` says the re-run
    dispatches every judge again. Re-run the harness ONCE with identical args;
    on a second `deferred-platform`, hold — `--code platform-limit --until "after <reset UTC>"` when
    the Workflow result names a usage or session limit, `--code platform-unavailable --until "probe
    api"` otherwise — each with `--pending-run <runId>`.
  - **Between dispatches re-read `--plan <slug> --paths`**, start what its `start:` line names, and branch
    on every shape: `start: <id> <id> · in flight: none` starts both; `start: <id> · in flight: <id>` starts
    the first beside the second; `start: none` with none in flight means `next:` says what is owed;
    `start: none · unreadable: <why>` goes on one unit at a time by `next:`, which can name a unit already in
    flight. `held: <id> (<why>)` is told, not acted on. In flight means dispatched with no pass commit on the
    run's branch yet, so wait only for a unit with a running call in this session. For any other unit in
    flight, look at its pass branch first: where it holds a commit, bring it back with `pass-tree.sh --merge`,
    then start its pass legs in the background with `pass-legs.sh --base <its fork point> --at <that commit>`,
    since no return carries them; where it holds none, take it away with `--remove`; where there is no
    branch, because the pass was built in the run's own tree or never started, read that tree and settle what
    it left. Once it is taken away or settled, then dispatch the unit again or defer it with
    `--rescope --act defer`. For every pass commit already on the run's branch, one built in the run's own
    tree included, where this session cannot show a verdict, because its check was never started or left
    none, start its pass legs with
    `pass-legs.sh --base <the commit the pass started from> --at <the pass commit>`, before any unit that
    consumes from it or shares a declared file with it. Then
    `next: <id> (READY - build it)` dispatches; `(MISSING - spec it first)`, `(THIN)` and `(FORKED)`
    do NOT. `(MISSING - spec it first)` on a unit of `later` that is not due yet waits: go on with what
    `start:` names. `(UNDECIDED - plan a unit that closes it, or dispose it)` is oriented, never dispatched
    (`UNATTENDED-ASKS.md` §3); `next: none - every tracked spec is terminal` ends the loop;
    `next: none - no tracked spec grades as a unit` does NOT — halt and read the NOT A UNIT rows, the
    verb still exits 0. A child returning `diverged: true` stopped before its code on the spec
    section its `why` names: have that spec revised by the spec-writer role through a rendered
    handoff, as the `/build` Skill's stage 5 does, then dispatch the unit again.
    A child return carrying `nextAction` is started first, in the background, and not waited for: the next
    dispatch, and the merge back of a pass worktree, go on beside it. A unit that consumes from the unit
    under check, or declares a file that unit declared, waits for the verdict, and a red is fixed before it
    starts. That wait is an instruction and no refusal, because a check killed half way must never wedge a
    run. While a pass is being built in the run's own tree, a red is fixed after that pass returns. Start a
    check that returned no verdict again; every one has returned before `--close`.
    A child returning `exit: 'deferred-platform'` returned nothing, its builder dead or limited: dispatch
    it again ONCE with identical args, and on a second `deferred-platform` hold as a deferred review
    holds above.
    A child return carrying `fold` is acted on as it says, in the next records commit, or before `--close`
    where no dispatch follows: launching the spec writer is the act, and waiting on it is not, except
    before `--close`, where the commit carrying the fold lands first.
    A child returning `committed:false` with a `why` that opens `WONTDO:` found that its unit should be
    dropped: set that spec's status to WONTDO with the reason and its tail pointer in the next records
    commit, record it with `--rescope --act retire`, go on to the next unit, and do not dispatch this one
    again. The spec-writer role writes the tail where the write guard admits only a status edit. The route
    is closed to a unit promoted from a review finding, added for a closing-review BLOCKER or reopened for
    a fix pass: its return is any other `committed:false`, and its spec keeps its status.
    Any other `committed:false` stops the loop. Nothing refuses the next dispatch for you: the one refusal of an early stop is `build-complete` at `--close`, and its
    escapes are a unit carried forward against an open ask or a recorded `--override build-complete`.
- **A unit takes two commits**, fix passes aside. The PASS commit, `Pass: <unit-id>`, holds the code, the
  docs, the unit's own deviation, widen and acceptance records, and the kickoff stamp. One RECORDS commit
  between two passes, `Pass: none`, holds the last unit's fold and CLOSED status, its late records and agent
  ledger lines, then the next unit's spec, INPROGRESS status, dispatch row, brief row and prompt files, and
  the rendered indexes. Its subject is `records(<unit>): folded and closed; <next unit> dispatched`. Stage
  its changes before the next `--plan` and `--dispatch`, which read tracked files. Commit it before the next
  pass starts and before the next `pass-tree.sh --merge`, while no pass is being built in the run's own
  tree. Cut a direct spawn's framed prompt after this commit, never before it: the commit re-renders the
  spec's record table, and the spawn guard then refuses the older frame. Five cases stand beside it:
  - a pass in a worktree of its own also gets the merge commit `pass-tree.sh --merge` makes;
  - where a spec audit is declared, the build harness commits the specs itself, because the audit reads
    them at `HEAD`;
  - two units started together share one records commit, and each is folded and closed in the next one;
  - the last unit's fold and status ride the build's closing records commit, which lands before `--close`;
  - a unit with nothing left to build takes one records commit with no `Pass:` trailer, and no pass commit.
- **The builder checks the bug classes its spec names before its pass commit**, from its work order's `### bug-classes`
  block, and fixes a class already violated in that commit.
- **Check yourself** with `--status <slug>`, the units with `--audit <slug>` and what is left with
  `--plan <slug>`, which joins the README's roster against the tracked specs so a planned unit nobody
  specced reads MISSING. Out-of-session readers share `--liveness <slug>`. `--version` prints which
  build of the kit you are talking to. Where `RUN_CLAIMS` is `on`, `--claims` lists the claims on the
  remote, which is where a second node driving a slug shows up, and the resume tick renews a `LIVE`
  run's own claim with `--beat <slug>`, one `beat —` line.

### Review rounds, and the loop that ends itself

Record EVERY round: `--review <slug> --subject <id-or-slug> --verdict <verdict> --blockers <N>`,
with `--round-highs <H> --round-minors <M>` where the round's highs and minors are known.
`--subject` is the spec for a spec audit and the BUILD SLUG for the closing diff review; the verdict
is `CLEAN`, `CLEAN WITH FIXES` or `BLOCKED`; `--blockers` is THIS round's confirmed count. Act on the
state it answers (the rule is M4 and M8; the verb entry above states the recording):

- **CONVERGING** — strictly smaller than the round before. Fold and go again: on a SPEC subject the
  fold fixes what that round confirmed and only the exit promotes; on the closing diff review
  one fix pass repairs everything below a BLOCKER before the round is recorded, each BLOCKER is
  built as a unit of its own, and the next round reads both (M8).
- **CONVERGED** — zero blockers. On the closing diff review its highs, mediums and lows are already
  repaired or filed. On a spec subject they are still disposed, by severity before
  `SPEC_FOLD_CUTOFF` and by nature past it, as **BOUNDED** states. The round records `--highs` and
  `--minors` on every subject, and `--disposition promote` whenever anything stood, a spec subject
  past the cutoff recording the disposition its `--folded` and `--promoted` derive instead.
- **NON-CONVERGENT** — the count did not shrink, and the loop STOPS. On the closing diff review each
  BLOCKER still standing becomes a UNIT whose mechanism closes it, specced, built and closed. On a
  spec subject before `SPEC_FOLD_CUTOFF` every CONFIRMED finding is DISPOSED BY SEVERITY: a BLOCKER
  or HIGH becomes such a UNIT, audited as a SPEC; a MEDIUM or LOW is PROMOTED too, batched. A
  promoted finding is never parked, waived, RETIRED or re-reviewed — a promoted unit
  flipped to `WONTDO` would satisfy both the promotion count and `build-complete` — and never
  DEFERRED to be carried forward, except once by a spec run: `build-complete` carries a unit the
  run added only from a spec run whose `--rescope --act add` row stands, and the build run after it
  must build it. Record `--highs`, `--minors` and `--disposition promote`; `fold` is refused at this
  exit. A spec subject past `SPEC_FOLD_CUTOFF` takes **BOUNDED**'s disposal instead.
- **BOUNDED** — the subject's bound reached: the spec bound on a spec subject, the closing bound on the build slug.
  Before `SPEC_FOLD_CUTOFF`, disposed exactly as `NON-CONVERGENT`, recorded with both counts and
  `promote`. Past it the build harness's DISPOSAL stage disposes by nature: a LOCAL finding, a BLOCKER
  too, folds into each spec it touches, a NEW MECHANISM finding is PROMOTED, and a repair's sibling
  edit rewrites an UNBUILT sibling's spec, while a CLOSED one stays frozen. Each folded or edited spec
  takes a rev bump and a revision-log line, and the round records `--folded` and `--promoted`. A
  promotion here is not audited by the round that produced it: after `--rescope --act add` and the
  new spec, re-invoke the harness at round N+1 — a post-disposal re-invoke passes `auditIds`, under a
  declared `disposal` the ids `--chain-verdict` names, and no `subjectRound`, a fold re-invoke copies
  the `subjectRound` the CONVERGING return handed back, and `auditIds` and `subjects` are never
  passed together. Skip it and `specs-audited` refuses at `--close` where an audit is declared.
- **CEILING** — a round one past `review.max-rounds`: a defect in the predicate. Promote, land anyway, and
  record it in the build README. A chain's `review.spec-audit.chain-ceiling` is another bound, which
  HOLDs a chain of subjects for the owner and is a `--chain-verdict` word, never this state.

**The closing diff review's exit promotes its BLOCKERS alone, and COUNTS what stands** (owner,
2026-12-22). Below a BLOCKER, one fix pass repairs the round's findings before the round is
recorded: a pass of the unit most of them land in, two only across disjoint write sets by M6. Set
that unit back to INPROGRESS and dispatch it with a brief naming each finding. One that needs a
mechanism no unit's Scope names is filed as an ask in the build's `BACKLOG.md`, with its severity.
Record every round with what it CONFIRMED: `--round-highs` its `highs`, `--round-minors` its
`confirmed - blockers - highs`. The terminal round carries `--highs 0 --minors 0`, and
`--disposition promote` where a BLOCKER stands, each then a unit added with `--rescope --act add`.
Where a round with no BLOCKER is refused as a flat, bounded or ceiling exit that requires
`--disposition promote`, record it again without `--round-highs`, and under a `review.follow-up` of
`while-finding` without `--round-minors` too: it reads CONVERGED, and the review report keeps the
count. On a spec subject before `SPEC_FOLD_CUTOFF` the rule of 2026-10-05 stands: a unit per BLOCKER
and HIGH, the rest batched into ONE, TWO only across disjoint write sets. There `<H>` is that exit round's `highs`, and `<M>` its `confirmed - blockers - highs` plus every
UNVERIFIED finding the disposal promoted, with no summing. Strictly smaller, never merely
different: 2, 1, 2 changes forever. A subject whose loop ended takes no further round.

**The count is blockers plus the round's highs, and each subject has a target** (TOOL-dDeclaredLoop-32).
Every state above reads `blockers + round-highs` where it says blockers, and `CONVERGED` is the
subject's TARGET count at zero: `blockers` under `review.design.rounds` `one`, `fixed-count` and
`until-no-blocker` and under `review.follow-up` `never`; `highs`, blockers plus round-highs, under
`until-no-high` and `after-high`; `all`, every confirmed finding, under `until-clean` and
`while-finding`. A spec subject's loop never ends on a flat count; it ends at its target or its bound.
The build slug's ends `NON-CONVERGENT` too once its earlier rounds are past `flow.route-backs`. Its
promoting exit goes ` · to units` while the rework budget remains and ` · to asks` once it is spent, an
ask per BLOCKER and HIGH and one for the minors, filed in the build's `BACKLOG.md`; a spec subject's
always goes ` · to units`. The build harness passes the round flags on every round it records and
reads its `specTarget` arg, the `spec-target=` word `show` prints, default `blockers`, so a spec
target of `highs` or `all` is never predicted converged at zero blockers. A fix pass ends the same
way through `--fix-pass`, its count the unit's reds.

**A spec subject past `SPEC_FOLD_CUTOFF` COUNTS its disposal.** Its terminal round also carries
`--folded <F> --promoted <P>`, and the build harness, given `disposal`, records the exit after the
disposal at every exit, so the row counts what the disposal did. Recorded by hand, `<H>` and `<M>`
derive as above, `<M>` adding every UNVERIFIED finding the disposal folded or promoted, and `<F>` and
`<P>` count findings, never units, and sum to at least `blockers + <H> + <M>`. `--disposition` is what
the two derive: `promote` when `<P>` is above 0, `fold` when `<P>` is 0 and `<F>` above 0, and no flag
when both are 0. The chain's next subject is the route for anything confirmed afterwards.

### Resume

Read the run-state file before anything else (`UNATTENDED-STOPS.md` §8 and §9 are the contract).

1. **`--status <slug>` first, because who you are decides the rest.** Your scheduler lists the
   record's `keepalive` job: you HOLD the lease — `--resume <slug> --keepalive-id <that id>`, reap
   nothing. You are the session the `session` fact names and the job is gone: schedule a new one and
   resume with its id. Otherwise you are TAKING OVER: reap the recorded job, read the result back,
   schedule a new one, then `--resume <slug> --keepalive-id <new id>`. If that resume REFUSES or
   prints `still held`, reap only the job you just scheduled, confirm from the listing it is gone and
   stop, removing nothing else. A check-58 refusal naming the run's branch means this worktree is not
   the run's: reap only your new job and resume from the worktree it names. Replace your OWN job only
   through `--resume <slug> --keepalive-id <new> --replaces <old>`.
2. **Woken by a durable scheduled task: `--scheduled <held-at>`**, the value its prompt carries. A
   refusal is the answer: reap the keepalive you scheduled, confirm it, leave the named task alone,
   stop.
3. **On the take-over branch, REAP the recorded id BEFORE you schedule a replacement.** The
   intuition that the job died with its process is MEASURED FALSE: both jobs of a run asserted dead
   were still firing in `KEEPALIVE_CREATE`'s own listing. Issue `KEEPALIVE_DELETE` against the
   recorded id, read the result back, and say what it returned. Then schedule the new one with the
   stall-probe prompt. Order: read, reap, schedule, resume, kick off, work.
4. **On the take-over branch, PUSH the record before any other work**: a schedule on another node
   compares the remote's tip with its own HEAD, and an unpushed take-over is the window in which two
   nodes drive one slug. Re-preflighting is never the remedy: it refuses a dirty tree and re-pins.
5. **A hold's restart is the node tick's**, which launches it once its fire instant has passed; there is nothing to delete.
6. **Then `/session-kickoff`, if the project ships it**, after a `--resume` that neither refused nor
   printed `still held`, before the first pass: a resumed session has no card, or a replay-written
   one, and its first commit would otherwise be a durable act nobody oriented.
7. **Then settle each unit in flight, before any dispatch**: the ones the `start:` line of
   `--plan <slug> --paths` names after `in flight:`. In flight means dispatched with no pass commit on the
   run's branch yet, and only a unit with a running call in this session is waited for, so after a session
   death none is. Look at the unit's pass branch first, in `git worktree list`: where it holds a commit,
   bring it back with `pass-tree.sh --merge`, since dispatching again would rebuild finished work, then start
   its pass legs in the background with `pass-legs.sh --base <its fork point> --at <that commit>`, since no
   return carries them. Where it holds none, take it away with `--remove`. Where there is no branch, because
   the pass was built in the run's own tree or never started, read that tree and settle what it left. Once
   it is taken away or settled, then dispatch the unit again or defer it with `--rescope --act defer`.
   **Then give every pass commit already on the run's branch its check**, one built in the run's own tree
   included: where this session cannot show a verdict, because its check was never started or left none,
   start its pass legs with `pass-legs.sh --base <the commit the pass started from> --at <the pass commit>`,
   before any unit that consumes from it or shares a declared file with it.
8. **Then read what main changed under this build's folder.** A `--resume` that goes on to work fetches the
   default branch once and prints `main changed <n> path(s) under <folder>`, each path with the commit that
   changed it, and nothing where the branch already holds main's content. Read each path's diff, by the
   command the last line prints, before the next pass. Then merge main where the branch can take all of it,
   and run `--authorization <slug>` after the merge; where it cannot, amend the spec the diff changes. A path
   is named at every such resume until the branch holds main's content or main is merged. A merge that changes
   the README's `asks:` line makes every later resume refuse at check 73. At phase `LANDING` merge nothing by
   hand: the lander's reconcile brings main in. A `was not fetched` line says the list is as of the last
   fetch, and an `is unknown` line says why there is none.

### Close

1. **Move into `VERIFYING` first, under every `LANDER_MODE`, and commit the record the move stages**:
   `--phase <slug> VERIFYING --witness <sha>`. The move ANNOUNCES the owed flagged bar when the range
   from the pinned BASE touches a path `SELFTESTS_OWED_PATHS` declares; a resume or take-over finding
   the record at `VERIFYING` prints it again.
2. **Under `primary`, `--close <slug>` follows that commit.** Under `in-place`, `LANDER --prepare
   --slug <slug>` comes first, because the close's bar grades what HEAD carries; make NO second move
   after the prepare, since a move stages the record and that close refuses a non-empty porcelain.
   Between them run `--authorization <slug>`, which is not one: it stages and writes nothing, and
   grades the one non-overridable item the prepared merge can break before the close spends its bar.
   A refusal there ends the landing; take one of the two exits it prints. That close refuses BY NUMBER, with no `--override`, when HEAD carries no prepared merge or the tree
   is not clean including untracked files; it refuses a commit belonging to another build, then
   COMMITS its own record on top of the graded merge. Under `primary` the verb stages the record and
   names the commit you owe. A resume after the prepare reads a range holding what the merge brought
   in, so it may announce one flagged bar more than owed, never one fewer.
3. **When the `VERIFYING` notice named a surface, warn the owner the flagged bar is owed**, and only on
   the owner's typed opt-in export the pair `GATE_FULL=1 GATE_SELFTESTS=1` into that one `--close`,
   under either mode; without it close with the plain bar and name the bar OWED in the wrap-up, never as coverage.
   Its bar inherits both, and gate-guard.js admits the prefix from
   `VERIFYING` on. Under `in-place` the close adds `GATE_FULL=1` to its own bar; under `primary` it
   does not, and `GATE_SELFTESTS=1` alone leaves every guarded self-test leg the branch did not touch
   skipped. A notice saying the range cannot be read is not a no: read the range yourself. A held leg
   a red fix names is the same debt, listed at `VERIFYING` with the `--pay-leg` command that pays it:
   that granted suite run pays it before the close, and unpaid the close lands it OWED, writing one picked `decision` row that names the
   red-fix record and the leg, so no hand-off follows. A RED leg, or an OWED leg the plain bar runs,
   still blocks.
4. **The bar is BOUNDED** by the `gate-backstop` fact `--preflight` pinned from `GATE_PROFILE_CMD`,
   or `GATE_BOUND` without a profile. A bar killed after it acquired the repository leaves
   `gates-green` unmet saying it never RETURNED, which is not a FAILED leg.
5. **The close BLOCKS on any unmet Definition-of-Done item.** Two are yours to attest: the reap,
   which `--landed` READS BACK against the listing the stop-guard records, so attest it honestly, and
   the parked decisions, which have no observer and are not a machine verdict. On
   `authorization-reachable` or `pieces-complete` the answer is never an override: `--abort` is the
   honest exit, and the refusal names the rule and the exit. **Write each attestation with the
   verb**, never by editing the record: `--attest <slug> --item keepalive-reaped` once
   `KEEPALIVE_DELETE` reaped the idle-wake, and `--item parked-decisions-surfaced`, optionally
   `--value "yes, <n> surfaced"`, a count `--close` checks against the record's surfaced lines,
   `history` rows and this close's own overrides excluded. The wrap-up lists every `pick — ` line
   `--status` prints, one per decision the run took, so the owner can overrule any. On a landing node the close then files one
   HIGH ask per loosening or breaking deviation record of the build, its `deviations:` lines naming
   each; it never refuses for them, and the staged asks ride the close's records commit.
6. **A bar exiting 3, TREE MOVED, is re-run once by the item**; a second is unmet and yours to find.
7. **An INHERITED red is not yours to override.** Under `land`, the kit default, an inherited-only
   red is met at any age, an ENVIRONMENT leg counting as inherited and getting no ask, and a leg older than the age bound has its ask filed BLOCKER; under a
   declared `park` the item prints the inherited-red hold, and the Skill's hold routing applies.
   `--override gates-green` and `--abort --code gate-red-out-of-scope` are refused unless every red
   leg reads INHERITED or ENVIRONMENT at HEAD. You may instead ABSORB the red on
   `UNATTENDED-STOPS.md` §13's four conditions, in a commit of its own.
8. **An override names its item and a reason, one pair per unmet item**:
   `--close <slug> --override <item> --reason "<why>"`, repeated. A `--override` without its own
   `--reason` is refused before anything is written; the override surfaces in the wrap-up as a
   parked entry.
9. **A unit you cannot finish is carried forward, not overridden.** At the close a park is never an
   abort: take the exit `UNATTENDED-STOPS.md` §15's close-decision table names, for a partial build
   the carry-forward term. A unit of the roster the run started with, waiting on an open ask this
   build filed, gets spec status `DEFERRED` with `closes` or `advances` naming that ask, and
   `--rescope <slug> --act defer --item <unit-id> --reason "<why it waits>"`. `build-complete` then
   meets and prints one `carried forward` line per unit. A unit the run added is carried too, ONCE,
   when this is a spec run — its pinned `base:` holds an open ask of the build and an authored unit
   with no spec — and its `--rescope <slug> --act add` row stands beside the defer row; its line
   reads `added by this spec run and carried once`, and the build run after it must build it. It
   stays unmet, naming the unit and the condition, when a unit was added and this is no spec run, a
   unit an earlier landed run added is deferred again, its ask is not open, or a CLOSED unit declares
   `consumes-from` onto it: then build or retire the half it needs, or defer its consumer with it,
   recorded with `--park --pick`, never an override.
   **A spec run defers EVERY unit, before it asks whether its parents let it land.** Defer each as
   above, render the build index and commit, ahead of the last `--prepare` under `in-place`. Then walk,
   where the tool root holds the loop kit, `--deploy run <slug> --to-land`, and only then
   close and land. Its `parents` item takes the build README's units region at HEAD as it stands when asked,
   and a region whose every row reads `DEFERRED` lands past a parent that is not built. Walked ahead of
   that commit, with a parent unlanded, it answers `awaiting`, exit 3, and says how many rows are not
   `DEFERRED` yet; a landing tried there is held with nothing pushed. Commit the flip and walk again.

### Record the run

Binds only where the tool root holds the runlog kit; test for it first, and where absent skip
every step and say so in the wrap-up. `runlog.py record <slug> --write` writes ONE closed-schema
record into the build folder and prints its two follow-ups: re-render the build index, and commit
under a subject naming the slug and no unit id. A run that served no spec-defined unit gets the
no-record line, which is the answer. Three placements, each riding the commit that carries the
run-state file the verb just staged: **after `--abort`**, which renders, re-indexes and stages it
itself; **after `--close` on every run that lands**, riding the close's records commit under
`primary` and committed by the verb under `in-place`; and **under `primary`, after `--landed`**, in
the LANDED record commit, yours, re-rendering the SAME file. **Never between the lander's push and
`--landed`**: a commit there moves HEAD off the lander marker and `--landed` refuses at check 34. A
render that refuses blocks nothing; say so in the wrap-up.

### Land

**The order, where the tool root holds the loop kit and `RUN_CLAIMS` is `on`:** the last `--prepare` and its bar,
`--deploy run <slug> --to-land`, `--close <slug>`, `--deploy land <slug>`, `--landed <slug>`,
`--deploy run <slug>`. `--deploy land` queues the build and then runs the lander, so the landing takes its turn;
`LANDER --land` typed by hand still lands and gives the build no place in the queue. Under `primary` there is no
prepared merge to compare or to land, so the first walk is left out, its `mandate` and `parents` are asked one by
one, and the landing is the lander's own, below. The lease stays live to the end of the last walk.

Under `primary`, run `LANDER --slug <slug>` from the primary tree; under `in-place`, `--deploy land <slug>`
from this worktree, or `LANDER --land --slug <slug>` where no loop kit resolves or `RUN_CLAIMS` is off, then
`--landed`, which there OBSERVES and writes nothing — commit nothing after the push. The exits below are the
lander's own: `--deploy land` prints its lines and exits by the outcome, 3 to run it again, 4 for a refusal. The slug fences the push on the build's lease (`--lease fence` above): the
lander exits 1 pushing nothing on a `lease refused` line or a fence read it cannot parse, `fenced`
when the lease was taken after the read, so end the run `--abort <slug> --code claim-lost`, and
`unfenced` when the remote refuses `--atomic`. A lease moved by this holder's own write at the same
epoch, the tick's `--beat` during the bar among them, is `refenced` by `--lease fence --after`: the
lander retries within its attempt bound without re-preparing, on a fence read from the new tip; a
re-fence read that does not answer is `unreachable`, exit 1 with no abort remedy: retry the landing
once the remote answers. Never with a hook-bypass flag: the lander reconciles the remote BEFORE the gate, and the
gate greps the run-state file for the flag. Reconcile from the remote's own default branch onto the
run branch: on a `--prepare` conflict, `git merge <remote>/<default-branch>`, resolve, commit and
prepare again. After ANY merge of the remote's default branch into the run branch, mid-build
included, run `--authorization <slug>` before the next pass and before `--prepare` again: the merge
can bring in a check the README pinned at BASE cannot satisfy, and nothing else reads that item until
the close, before its bar. When the lander cannot COMPLETE the landing — remote unreachable, race retries
exhausted, a close refused because the lander could not observe — push the branch, then `--hold
<slug> --code platform-unavailable --until "after <now + 30 minutes>" --reason "<the lander's last
line>" --reaped <keepalive id>`, the same hold when the branch push ALSO fails because the remote
answers nothing. A RED bar at the push is this run's own: fix it and prepare again; it holds under
that code only when the red is the declared bound firing.

### Mark it landed

Run `--landed <slug>` AFTER the lander returns (`UNATTENDED-STOPS.md` §12; its verb entry above). It
takes the remote's tip whenever your work is on it, and otherwise falls back to the LOCAL default
branch, asserting your BRANCH TIP is its ancestor; read `unpushed-at-landing` before you believe
`landed-anchor`. Under `in-place` it only observes. Its last line, `next: --deploy run <slug> <sha>`, is the walk that closes the
build and its lease. **Under `primary` run it from the run worktree,
after the lander, with NO commit between the push and this verb**: where a lander marker is declared
it reads CONTAINMENT, so the `--no-ff` merge stamps from your own branch and a marker left by an
earlier landing does not. Then commit the record it writes
and land that commit too — that commit is where the run record re-renders. `--close` alone moves a
run into `LANDING`. On a reap refusal: reap the job, end the turn so the stop-guard records the
listing again, and re-run; a newest line from before the close means end the turn ONCE. A session the
record does not name is refused first and told to `--resume <slug> --keepalive-id <id>`. No stop
ever recorded for the leased session means the hook is unwired, which `adopt-unattended.sh --check`
reports.

### Hold — it cannot continue YET

Use `--hold`, not `--abort`, when what stopped the run is not the run's to fix and not permanent: a
usage limit, an overloaded API, a degraded host, an owner action, a red you inherited and may not
absorb. Commit everything and push the branch first; reap the keepalive and name it with
`--reaped <id>`, or `--keepalive-unreachable <node>` from another node. Codes and conditions are
`UNATTENDED-STOPS.md`'s. A hold on a review that deferred twice adds `--pending-run <runId>`, and the
take-over prints the relaunch to run before anything else. The node tick launches the restart the hold records, once, at its fire instant; file nothing.

### Hand it off — done, but you may not land it

Every fork outside the protocol's "What still waits for the owner" is yours to pick, and is no hand-off.
`--handoff <slug> --code owner-landing|owner-decision --reason "<why an owner has to take it from
here>" --reaped <the keepalive id you just deleted>`. Use it, not `--abort`, when the work is sound
and the one step left is the owner's: the landing itself, from a node that may not land or onto an
order only the owner sets, or an act that list withholds and the landing needs. `ABORTED` means
DISCARD, and a run whose work then lands anyway leaves a record that contradicts git for good.
`owner-landing` means nothing to decide, and is refused unless the last bar the record names reads
GREEN on this tree or every red leg reads INHERITED or ENVIRONMENT: an OWN red is yours to fix. `owner-decision`
means an open decision stands first, the withheld act the landing needs or a `policy` row holding the
whole build, and it is refused over a record holding none open; a unit an open row holds is deferred
and the rest landed instead. A hand-off is a hold with the condition fixed at `owner`, so everything
`--hold` asks applies — commit, push the branch, reap and name the keepalive — but no durable restart
is owed and nothing is filed. It writes the landing recipe as a `handoff` row and prints it; that line is what the owner runs, so
put nothing in the reason it already says. Commit the staged record, push the branch, then stop.

The recipe ends with `--settle <slug>`, and you run it yourself when you find a landed hand-off
still recorded HELD: every reader already reads it `LANDED (attended)`, and this writes it. It
stages and never commits, so the settle commit rides the next landing from that tree; the same verb
records where an older `ABORTED` run's work landed, marks a run whose lease died after its work
landed `abandoned`, and refuses anything git does not prove.

### Abort — it cannot finish

`--abort <slug> --code <halt-code> --reason "<what stopped it, and what you refused to decide>"`.
Both are required: the reason is prose for the owner, the code is what the status line, the resume
path and the gate leg join on. No catch-all member exists: take the closest code, put the specifics
in the reason, and say so. A build whose rework budget is spent ends through `--exhausted <slug>`
first, and its `close-incomplete` ending through `--code budget-exhausted`, once every open unit is
filed with `--rescope --act defer`. Both attestations come first. An abort neither merges nor pushes, and the
verb stages the run record beside the ABORTED record, so commit them together.

### Reap

Delete the idle-wake with `KEEPALIVE_DELETE` before you finish, and attest `keepalive-reaped`.
Nothing else can: an unreaped job is orphaned in a store no later run can see.
[/memory/guides/UNATTENDED-VERBS.md]
