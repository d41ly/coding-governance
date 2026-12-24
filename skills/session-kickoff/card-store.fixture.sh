#!/usr/bin/env bash
# card-store.fixture.sh — the build card over a scratch repository (TOOL-dPlacedRequest-2 S12): its
# publish at READY, its three stores, its follow at a stage move, its snapshot record, its lookup on
# another clone and the replay's resume lines, each case one observation of the kickoff engine beside
# this file.
#
#   bash card-store.fixture.sh --plant <case>    # one case: exit 0 when its observation holds, 1 when not
#   bash card-store.fixture.sh --list            # the cases, one per line
#
# Each case builds, in the system temp directory, a bare remote and a repository pushed to it, holding
# the build `tFix` (one spec, one brief), the memory-tree, loop and unattended kits copied from the tree
# this file sits in at the paths the engine's own resolver finds them, a `.unattended.conf` with
# RUN_CLAIMS on, so the driver writes the card's ref (TOOL-dPlacedRequest-33), a stub policy kit answering the case's
# planted values from a file outside the repository, a stub playbook kit whose `pockets` verb
# prints one fact, and the copied loop kit's `position.py` replaced by a stub answering from a second
# planted file, CARD_STUB_POSITION, so no case runs the real engine (KICK-dKeptSession-13 S9): `<slug>
# --boundary <pointer>` the planted `key`, `answer` and `forked` units, `<slug> --json` the planted
# `json` and `rc`, each after the planted `delay`, and `<slug> --mail-interrupts [--local]` the planted
# `mail` line after the planted `mail-delay`, its arguments appended to `$CARD_STUB_POSITION.log`
# (KICK-dKeptSession-10 S1); and its `budget.py` replaced by a stub answering `state
# --build <slug>` with the planted `budget` from that same file, `open 0/4` where none is planted, so no case
# runs the real module either (KICK-dKeptSession-26 S4); and the runlog kit's `runlog.py`, at the path the
# engine's resolver finds it, as a stub answering `context <path>` with the planted `fill` from that same file
# after the planted `fill-delay`, `none` where no fill is planted, so no case parses a transcript
# (KICK-dKeptSession-14 S7). The `mail-` cases put each mail message straight into the bare remote by
# `update-ref` under the `gov-claim` identity, never a post, since the stub playbook kit holds no fleet
# reader for the driver's fleet tag (KICK-dKeptSession-5 S13). The stub policy kit appends each key it is asked to `$CARD_STUB_POLICY.log`, so
# a case can see a key never read. The engine writes the session card `t1`, appends a READY body with a `## route`
# naming `tFix`, and the case runs its verbs and prints one `card-store: <case> · <what> · held|MISSED`
# line per observation. The scratch tree is removed at exit. The card-import fixture's verdict
# (KICK-dKeptSession-12) is planted in its file, or recorded by `--card --fixture-run` over a stub
# fixture named by CARD_FIXTURE; those cases and every `context-` case export one `AI_AGENT`, or unset
# it where the case says so, and the cases that record one or replay a recorded pass put a stub `claude`
# first on PATH, whose version the verdict records (KICK-dKeptSession-37) and its reader compares
# (KICK-dKeptSession-38), so no outcome reads the version of the session or the node running the suite.
# The `incident` case alone runs the hooks kit's scratch-guard.js as this tree holds it, over the card the
# engine wrote: TOOL-aTetheredBrood-51's sequence with one route append (KICK-aKeptRoute-3).
# Exit 2 is a usage error, or a fixture that could not be built.
# WHAT THIS DOES NOT CHECK: a remote other than a local bare one; a lost compare-and-swap, which needs
# two writers between one read and its push; the engine's other cells, which their own arms cover; the
# real card-compaction.fixture.sh, which starts harness sessions and is never run here; under `incident`,
# the spawn guard, a second session, the build index generator, the policy kit's own file and a role index.
set -u
case "$0" in */*) HERE=${0%/*} ;; *) HERE=. ;; esac
HERE=$(CDPATH= cd -- "$HERE" && pwd) || exit 2
CHECK="$HERE/manifest-check.sh"
PLANTS="render publish publish-off publish-unwritten publish-late publish-hung store-remote store-local store-folder store-empty follow-rerender follow-per-step
follow-fixed snapshot-terminal snapshot-every lookup lookup-offline lookup-upstream lookup-hung replay context-idle context-always-resume
context-always-fresh context-fixture-red context-transcript-absent partial-continue partial-restart
partial-ask terminal-route close-follow-twice follow-offline-publish follow-offline-publish-online
follow-foreign-after-cached follow-foreign-after-offline fixture-stale fixture-run fixture-run-cli worktree-named replay-order
fixture-cli-path-differs fixture-cli-unknown fixture-cli-short pointers-render pointers-boundary pointers-bound pointers-at-transitions pointers-cap pointers-replay
budget-open budget-spent budget-unfrozen budget-omitted budget-no-kit
position-act position-awaiting position-disagrees position-skips lead-compact lead-resume
fill-fresh-past fill-under fill-compact fill-replay fill-slow
mail-open mail-none mail-off mail-boundary mail-notice-boundary
tail-replay tail-lookup tail-pointers tail-race tail-lock rebind-door incident"
REF=refs/gov/builds/tFix/card
SPEC=memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-1.md
BRIEF=memory/builds/tFix/prompts/2026-01-01-prompt-TOOL-tFix-1-brief.md

case "${1:-}" in
  --list) printf '%s\n' $PLANTS; exit 0 ;;
  --plant) PLANT=${2:-} ;;
  *) echo "usage: card-store.fixture.sh --plant <case> | --list"; exit 2 ;;
esac
case " ${PLANTS//$'\n'/ } " in *" $PLANT "*) ;; *) echo "card-store: no case '$PLANT'; --list names them"; exit 2 ;; esac

# >>> refuse_wrong_shell — canonical copy: refuse-wrong-shell.sh in gov's lib dir (byte-identical; gated)
wrong_shell_at() {   # <abs path> <wsl 0|1>; returns 0 when the path is a Windows checkout under WSL
  [ "$2" = 1 ] || return 1
  case "$1" in /mnt/[a-z]/*) return 0 ;; esac
  return 1
}
refuse_wrong_shell() {
  _rws_wsl=0
  { [ -n "${WSL_DISTRO_NAME:-}" ] || [ -e /proc/sys/fs/binfmt_misc/WSLInterop ]; } && _rws_wsl=1
  _rws_p=${BASH_SOURCE[0]:-$0}
  case "$_rws_p" in /*) ;; *) _rws_p=$PWD/$_rws_p ;; esac
  wrong_shell_at "$_rws_p" "$_rws_wsl" || return 0
  echo "refuse_wrong_shell: WSL's bash is running $_rws_p from a Windows checkout under /mnt/;" >&2
  echo "refuse_wrong_shell: run it with Git's bash (C:/Program Files/Git/bin/bash.exe)." >&2
  return 1
}
# <<< refuse_wrong_shell
refuse_wrong_shell || exit 2

# The engine's own resolvers, read out of it, so no kit's path is spelled here.
eval "$(sed -n '/^# >>> resolve_python /,/^# <<< resolve_python$/p' "$CHECK")"
eval "$(awk '/^resolve_kit_dir\(\) \{$/,/^}$/' "$CHECK")"
eval "$(awk '/^resolve_kit_file\(\) \{$/,/^}$/' "$CHECK")"
GOVROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null) || { echo "card-store: $HERE is in no repository"; exit 2; }
PY=$(resolve_python 2>/dev/null) || { echo "card-store: no Python resolves on this node"; exit 2; }
# The runtime kit's binding writer, the session card's store (TOOL-dWellOiledMachine-38), read by read_card_copy.
SB=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file runtime session_binding.py)
[ -n "$SB" ] || { echo "card-store: no runtime kit session_binding.py resolves beside $HERE"; exit 2; }

S=$(mktemp -d "${TMPDIR:-/tmp}/cardstore.XXXXXX") || { echo "card-store: no scratch directory under ${TMPDIR:-/tmp}"; exit 2; }
trap 'rm -rf "$S"' EXIT
# Hermetic: no global or system git config reaches a case, so a node's hooks path, line-ending
# conversion or signing cannot move what it observes; the repository's own config is set below.
: > "$S/gitconfig"; export GIT_CONFIG_GLOBAL="$S/gitconfig" GIT_CONFIG_NOSYSTEM=1
R="$S/repo"; O="$S/origin.git"; OUT="$S/out"
# The fixture repository's one remote, named apart from any real one: kit code names no remote by literal
# (check-remote-literals.sh), and the driver reads a repository of one remote through the ladder's only-remote rung.
FX_REMOTE=upstream
export CARD_STUB_POLICY="$S/policy.txt" CARD_STUB_POSITION="$S/position.txt"
MISSED=0
# Two item keys in the engine's instance shape, `<item tag>@<pass>#<inputs>`.
K1=item.build.base@TOOL-tFix-1#aaaa0001; K2=item.build.base@TOOL-tFix-1#aaaa0002

# print_card_held <what> <0 held | else missed>
print_card_held() {
  if [ "$2" = 0 ]; then printf 'card-store: %s · %s · held\n' "$PLANT" "$1"
  else printf 'card-store: %s · %s · MISSED\n' "$PLANT" "$1"; sed 's/^/    /' "$OUT"; MISSED=1; fi
}
# set_card_policy <key> <value, a set comma-joined, empty for the empty set>
set_card_policy() {
  local t; t=$(mktemp "$CARD_STUB_POLICY.XXXXXXXX") || exit 2
  grep -v "^$1=" "$CARD_STUB_POLICY" > "$t" 2>/dev/null; mv -f "$t" "$CARD_STUB_POLICY"
  printf '%s=%s\n' "$1" "$2" >> "$CARD_STUB_POLICY"
}
# set_card_position <key|answer|forked|json|rc|delay|mail|mail-delay|budget|budget-delay> <value> — the stub
# position engine's planted answer, `mail` and `mail-delay` its `--mail-interrupts` line and sleep
# (KICK-dKeptSession-10), `budget` and `budget-delay` the stub budget's line and sleep (KICK-aKeptRoute-1).
set_card_position() {
  local t; t=$(mktemp "$CARD_STUB_POSITION.XXXXXXXX") || exit 2
  grep -v "^$1=" "$CARD_STUB_POSITION" > "$t" 2>/dev/null; mv -f "$t" "$CARD_STUB_POSITION"
  printf '%s=%s\n' "$1" "$2" >> "$CARD_STUB_POSITION"
}
# run_card_engine <tree> <engine args…> — stdin closed, stdout and stderr to $OUT; the engine's exit.
run_card_engine() {
  local t=$1; shift
  (cd "$t" && bash "$CHECK" "$@" </dev/null) > "$OUT" 2>&1
}
# read_ref_card <git dir or tree> — the card a card ref's tip carries, every message line after the
# fifth, less the blank line `%B` closes with.
read_ref_card() {
  git -C "$1" log -1 --format=%B "$REF" -- 2>/dev/null | tr -d '\r' \
    | awk 'NR > 5 { l[++n] = $0 } END { while (n > 0 && l[n] == "") n--; for (i = 1; i <= n; i++) print l[i] }'
}
# measure_card_records <tree> — the build's card records.
measure_card_records() { ls "$1/memory/builds/tFix/build/" 2>/dev/null | grep -c -- '-card-[0-9]*\.md$'; }
# set_card_verdict <verdict> <blob8> <cli> — the card-import fixture's recorded verdict, planted in the
# writer's grammar where the engine's reader finds it.
set_card_verdict() {
  local at; printf -v at '%(%Y-%m-%dT%H:%M:%S%z)T' -1
  mkdir -p "$R/.git/orientation" \
    && printf 'card-fixture — %s · fixture %s · cli %s · %s\n' "$1" "$2" "$3" "$at" > "$R/.git/orientation/card-fixture.verdict"
}
# render_path_entry <dir> — that directory as one PATH entry, in the POSIX spelling: a drive-letter one's colon splits
# PATH, and the node's own command answers instead of the stub.
render_path_entry() { if command -v cygpath >/dev/null 2>&1; then cygpath -u "$1"; else printf '%s\n' "$1"; fi; }
# write_claude_stub <script body> — a stub `claude` at $S/clibin, that dir first on PATH, whose version
# the fixture's verdict records (KICK-dKeptSession-37 S2).
write_claude_stub() {
  local d="$S/clibin"
  { mkdir -p "$d" && printf '#!/usr/bin/env bash\n%s\n' "$1" > "$d/claude" && chmod +x "$d/claude"; } \
    || { echo "card-store: no stub claude could be written under $d"; exit 2; }
  d=$(render_path_entry "$d")
  case ":$PATH:" in *":$d:"*) ;; *) export PATH="$d:$PATH" ;; esac
}

# The scratch repository: its build, the copied kits and the two stubs, committed and pushed.
write_card_fixture() {
  local f rel
  git init -q --bare "$O" && git init -q "$R" || return 1
  git -C "$R" config user.email fixture@test && git -C "$R" config user.name fixture \
    && git -C "$R" config commit.gpgsign false && git -C "$R" config core.autocrlf false \
    && mkdir -p "$S/hooks" && git -C "$R" config core.hooksPath "$S/hooks" || return 1
  for f in "memory-tree corpus_ids.py" "loop loop_transition.py" "unattended unattended.sh" "runtime session_binding.py"; do
    f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file $f); [ -n "$f" ] || return 1
    rel=${f#"$GOVROOT"/}; rel=${rel%/*}
    mkdir -p "$R/$rel" && cp -R "$GOVROOT/$rel/." "$R/$rel/" || return 1
  done
  # The stub position engine over the copied one: nothing a plant runs imports a name from it.
  f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file loop position.py); [ -n "$f" ] || return 1
  f="$R/${f#"$GOVROOT"/}"; [ -f "$f" ] || return 1
  printf '%s\n' 'import os, sys, time' \
    'sys.stdout.reconfigure(encoding="utf-8")' \
    'vals = dict(l.rstrip("\n").partition("=")[::2] for l in open(os.environ["CARD_STUB_POSITION"], encoding="utf-8") if "=" in l)' \
    'time.sleep(float(vals.get("delay") or 0))' \
    'if len(sys.argv) == 4 and sys.argv[2] == "--boundary":' \
    '    p, key, answer = sys.argv[3], vals.get("key") or "none", vals.get("answer") or "act"' \
    '    if answer in ("stale-remote", "invalid-input"):' \
    '        print("boundary — none crossed · item %s · %s" % (p, answer))' \
    '    elif key == p:' \
    '        print("boundary — none crossed · item %s" % p)' \
    '    else:' \
    '        print("boundary — %s → %s" % (p, key))' \
    '    print("forked — %s" % (" · ".join(u for u in (vals.get("forked") or "").split(",") if u) or "none"))' \
    '    sys.exit(2 if answer == "invalid-input" else 0)' \
    'if len(sys.argv) == 3 and sys.argv[2] == "--json":' \
    '    print(vals.get("json") or "{}")' \
    '    sys.exit(int(vals.get("rc") or 0))' \
    'if len(sys.argv) in (3, 4) and sys.argv[2] == "--mail-interrupts" and sys.argv[3:] in ([], ["--local"]):' \
    '    open(os.environ["CARD_STUB_POSITION"] + ".log", "a", encoding="utf-8").write(" ".join(sys.argv[1:]) + "\n")' \
    '    time.sleep(float(vals.get("mail-delay") or 0))' \
    '    if vals.get("mail"):' \
    '        print(vals["mail"])' \
    '    sys.exit(0)' \
    'sys.exit("stub position: <slug> --boundary <pointer>, <slug> --json or <slug> --mail-interrupts [--local], and was asked %s" % sys.argv[1:])' > "$f"
  # The stub rework budget over the copied one (KICK-dKeptSession-26 S4): no card path imports a name from it.
  f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file loop budget.py); [ -n "$f" ] || return 1
  f="$R/${f#"$GOVROOT"/}"; [ -f "$f" ] || return 1
  # A planted `budget-delay` logs `budget` to `$CARD_STUB_POSITION.log` and then sleeps that long, so a
  # case can land a second writer inside the pointer derivation (KICK-aKeptRoute-1 S7); none planted logs nothing.
  printf '%s\n' 'import os, sys, time' \
    'sys.stdout.reconfigure(encoding="utf-8")' \
    'vals = dict(l.rstrip("\n").partition("=")[::2] for l in open(os.environ["CARD_STUB_POSITION"], encoding="utf-8") if "=" in l)' \
    'if sys.argv[1:3] == ["state", "--build"] and len(sys.argv) == 4:' \
    '    if vals.get("budget-delay"):' \
    '        open(os.environ["CARD_STUB_POSITION"] + ".log", "a", encoding="utf-8").write("budget\n")' \
    '        time.sleep(float(vals["budget-delay"]))' \
    '    print(vals.get("budget") or "open 0/4")' \
    '    sys.exit(0)' \
    'sys.exit("stub budget: state --build <slug>, and was asked %s" % sys.argv[1:])' > "$f"
  : > "$CARD_STUB_POSITION"
  # The stub runlog kit (KICK-dKeptSession-14 S7): the fixture copies no runlog kit, so the stub stands at the
  # path the resolver answers over this kit's own tree.
  f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file runlog runlog.py); [ -n "$f" ] || return 1
  rel=${f#"$GOVROOT"/}; mkdir -p "$R/${rel%/*}"
  printf '%s\n' 'import os, sys, time' \
    'sys.stdout.reconfigure(encoding="utf-8")' \
    'vals = dict(l.rstrip("\n").partition("=")[::2] for l in open(os.environ["CARD_STUB_POSITION"], encoding="utf-8") if "=" in l)' \
    'if len(sys.argv) != 3 or sys.argv[1] != "context":' \
    '    sys.exit("stub runlog: context <transcript>, and was asked %s" % sys.argv[1:])' \
    'time.sleep(float(vals.get("fill-delay") or 0))' \
    'print(vals.get("fill") or "none")' > "$R/$rel"
  f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file policy policy.py); [ -n "$f" ] || return 1
  rel=${f#"$GOVROOT"/}; mkdir -p "$R/${rel%/*}"
  printf '%s\n' 'import os, sys' \
    'vals = dict(l.rstrip("\n").partition("=")[::2] for l in open(os.environ["CARD_STUB_POLICY"], encoding="utf-8") if "=" in l)' \
    'if len(sys.argv) == 3 and sys.argv[1] == "get":' \
    '    open(os.environ["CARD_STUB_POLICY"] + ".log", "a", encoding="utf-8").write(sys.argv[2] + "\n")' \
    'if len(sys.argv) != 3 or sys.argv[1] != "get" or sys.argv[2] not in vals:' \
    '    sys.exit("stub policy: get <a planted key>, and was asked %s" % sys.argv[1:])' \
    'if vals[sys.argv[2]] == "":' \
    '    sys.exit("policy: refused · %s is the empty set, and its row says empty = never" % sys.argv[2])' \
    'print("\n".join(vals[sys.argv[2]].split(",")))' > "$R/$rel"
  f=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file playbook instruction_units.py); [ -n "$f" ] || return 1
  rel=${f#"$GOVROOT"/}; mkdir -p "$R/${rel%/*}"
  printf '%s\n' 'import sys' 'if sys.argv[1:2] == ["pockets"]:' '    print("## pockets\n- the fixture fact")' > "$R/$rel"
  printf '%s\n' 'MEMORY_ROOT=memory' 'FAMILIES="tooling:TOOL"' 'DISCIPLINES="tooling"' > "$R/.memory-tree.conf"
  printf 'RUN_CLAIMS="on"\n' > "$R/.unattended.conf"
  printf '__pycache__/\n' > "$R/.gitignore"
  mkdir -p "$R/memory/builds/tFix/spec" "$R/memory/builds/tFix/prompts" "$R/memory/builds/tFix/build"
  printf '# TOOL-tFix-1 — the fixture unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · node a · Tier-1\n' > "$R/$SPEC"
  printf '**Serves:** research TOOL-tFix-1\n\n# Brief — tFix: the fixture build\n' > "$R/$BRIEF"
  : > "$CARD_STUB_POLICY"
  set_card_policy card.store remote-ref,build-folder,local-clone
  set_card_policy card.follows re-render-at-transition
  set_card_policy card.snapshot terminal-only
  set_card_policy card.pointers every-item
  set_card_policy resume.context fresh-when-idle
  set_card_policy resume.partial continue-item
  set_card_policy context.on-full fresh-at-boundary
  set_card_policy context.threshold 60%
  git -C "$R" add -A && ! git -C "$R" diff --cached --quiet && git -C "$R" commit -q -m "fixture: the build tFix" \
    && git -C "$R" branch -M main && git -C "$R" remote add "$FX_REMOTE" "$O" \
    && git -C "$R" push -q "$FX_REMOTE" main 2>/dev/null || return 1
  run_card_engine "$R" --card --write --session t1
}

# write_card_body <file> <ready 0|1> — the kickoff body: its task, the route naming tFix and its READY line.
write_card_body() {
  {
    if [ "$2" = 1 ]; then printf '## task\n'; bash "$CHECK" --task-skeleton | sed 's/…/the fixture'"'"'s value/'; fi
    printf '## route\n- build: tFix\n- unit: TOOL-tFix-1 · spec %s\n- brief: %s\n' "$SPEC" "$BRIEF"
    [ "$2" = 0 ] || printf 'READY — tFix · node a · main · base %s · Tier-1 · gates none\n' "$(git -C "$R" rev-parse --short=12 HEAD)"
  } > "$1"
}
# write_card_records — AC1's build: two records under the retired `journal` token, read as `log`, a day apart, one spec-audit record and a second
# spec, TOOL-tFix-2, the unit the stub engine grades FORKED, committed; and the memory root's LIVE.md, which
# the session card's `live —` cell names absent, so `--card --check` finds that path tracked.
write_card_records() {
  printf '# LIVE\n' > "$R/memory/LIVE.md"
  printf '**Serves:** journal TOOL-tFix-1\n\n# the older journal\n' > "$R/memory/builds/tFix/build/2026-01-01-build-TOOL-tFix-1-agent-ledger.md"
  printf '**Serves:** journal TOOL-tFix-1\n\n# the newer journal\n' > "$R/memory/builds/tFix/build/2026-01-02-build-TOOL-tFix-1-agent-ledger.md"
  mkdir -p "$R/memory/builds/tFix/reviews"
  printf '## Verdict: CLEAN\n\n**Serves:** spec-audit TOOL-tFix-1@rev-1\n' > "$R/memory/builds/tFix/reviews/2026-01-01-review-TOOL-tFix-1-spec-audit.md"
  printf '# TOOL-tFix-2 — the forked unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · node a · Tier-1\n' > "$R/memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-2.md"
  git -C "$R" add -A memory && ! git -C "$R" diff --cached --quiet && git -C "$R" commit -q -m "fixture: tFix's records and its forked unit"
}
# read_card_section <card file> — its `## pointers` section, the heading to the line before the next `## ` or READY line.
read_card_section() {
  tr -d '\r' < "$1" | awk '/^## pointers$/ { p = 1; print; next } p && (/^## / || /^(- )?READY — /) { p = 0 } p'
}
# read_card_budget <card file> — the line of its `## pointers` section directly after the `item —` line.
read_card_budget() {
  read_card_section "$1" | awk 'i { print; exit } /^item — / { i = 1 }'
}
# write_card_mail <ref> <build> <id> <to> <kind> <answers> — one mail commit over the empty tree, as
# `KICK-dKeptSession-5`'s post recorded it, with no deadline, set on the bare remote's <ref> by `update-ref`
# (KICK-dKeptSession-5 S13).
write_card_mail() {
  local t c m
  printf -v m 'gov-mail %s/%s\n\nid: %s\nbuild: %s\nfrom-tag: z\nfrom-session: s-other\nto: %s\nkind: %s\nitem: none\npass: none\nsubject: the fixture'"'"'s question\nanswers: %s\n\nthe fixture'"'"'s message' \
    "$2" "$3" "$3" "$2" "$4" "$5" "$6"
  t=$(git --git-dir="$O" mktree </dev/null) \
    && c=$(GIT_AUTHOR_NAME=gov-claim GIT_AUTHOR_EMAIL=gov-claim@invalid GIT_COMMITTER_NAME=gov-claim GIT_COMMITTER_EMAIL=gov-claim@invalid \
         git --git-dir="$O" commit-tree "$t" -m "$m") && git --git-dir="$O" update-ref "$1" "$c" \
    || { echo "card-store: the mail message $3 could not be set on $1"; exit 2; }
}
# The append at READY, which publishes the build card.
run_card_append() {
  write_card_body "$S/body" 1
  (cd "$R" && bash "$CHECK" --card --append --session t1 < "$S/body") > "$OUT" 2>&1
}
# ---- the session-authored tail (KICK-aKeptRoute-1 S7) ---------------------------------------------
# read_card_tail <card file> — everything after its `recent —` run, the engine's own split.
read_card_tail() {
  tr -d '\r' < "$1" | awk '!t { if (/^recent —/) g = 1; else if (g && !/^[0-9a-f]{7,40} /) t = 1 } t'
}
# read_card_authored <card file> — that tail less its two derived parts, the `## pointers` section and
# each `injected — breach` line: `## task`, `## route`, every other body section and the READY line.
read_card_authored() {
  read_card_tail "$1" | awk '/^## pointers$/ { p = 1; next } p && (/^## / || /^(- )?READY — /) { p = 0 } !p && !/^injected — breach/'
}
# run_card_route <unit>… — a route-only append to session t1 naming those units of tFix; the engine's exit.
run_card_route() {
  local u
  { printf '## route\n- build: tFix\n'
    for u in "$@"; do printf -- '- unit: %s · spec memory/builds/tFix/spec/2026-01-01-spec-%s.md\n' "$u" "$u"; done
    printf -- '- brief: %s\n' "$BRIEF"; } > "$S/route"
  (cd "$R" && bash "$CHECK" --card --append --session t1 < "$S/route") > "$OUT" 2>&1
}
# measure_card_units <card file> — the `- unit:` lines of its authored tail.
measure_card_units() { read_card_authored "$1" | grep -c '^- unit: '; }
# read_card_copy <tree> <sid> — the path of a fresh copy of that session's stored card, the card view its session binding
# holds after the `<!-- card -->` line, read by the runtime kit's `session_binding.py read <sid> --card` in that
# tree (TOOL-dWellOiledMachine-38 S6); the copy is empty where no card is stored. Read anew at every call.
read_card_copy() {
  local f="$S/view.${1##*/}.$2"
  (cd "$1" && "$PY" "$SB" read "$2" --card) > "$f" 2>/dev/null || : > "$f"
  printf '%s\n' "$f"
}
# write_card_view <tree> <sid> — that session's stored card replaced by stdin through `put-card`, as the engine's door
# stores it, every byte of the binding above its marker kept.
write_card_view() { (cd "$1" && "$PY" "$SB" put-card "$2"); }
# write_card_kept — the state every `tail-` case starts from: the READY append, which publishes a route of
# one unit, the records and the second spec, then a route-only append naming both units, so the session's
# card routes two units and the published card one. The authored tail is kept in $S/kept. A fixture that
# did not reach that state exits 2: a case over a card with nothing to lose would hold by observing nothing.
write_card_kept() {
  run_card_append && write_card_records && run_card_route TOOL-tFix-1 TOOL-tFix-2 && read_card_authored "$(read_card_copy "$R" t1)" > "$S/kept" \
    && [ "$(measure_card_units "$(read_card_copy "$R" t1)")" = 2 ] && grep -qx '## task' "$S/kept" && tail -n 1 "$S/kept" | grep -q '^READY — tFix' \
    && [ "$(read_ref_card "$O" | grep -c '^- unit: ')" = 1 ] \
    || { echo "card-store: session t1's card could not be brought to a route of two units over a published route of one"; sed 's/^/    /' "$OUT"; exit 2; }
}
# check_card_kept — 0 when session t1's authored tail equals $S/kept byte for byte, and the tree's card
# file, less its envelope's two lines and its owner line, equals the stored card.
check_card_kept() {
  read_card_authored "$(read_card_copy "$R" t1)" > "$S/kept.now"
  tr -d '\r' < "$R/.claude/orientation-card.md" 2>/dev/null | sed '1,2d;$d' > "$S/kept.file"
  [ -s "$S/kept" ] && cmp -s "$S/kept" "$S/kept.now" && tr -d '\r' < "$(read_card_copy "$R" t1)" | cmp -s - "$S/kept.file"
}
# run_card_replay [source] [transcript] — the replay as the hook runs it, its payload piped on stdin with no
# --session, naming the given `source` and `transcript_path`, never through run_card_engine, which closes
# stdin (KICK-dKeptSession-15 S6, KICK-dKeptSession-14 S7).
run_card_replay() {
  local payload tx=""
  [ -z "${2:-}" ] || printf -v tx ',"transcript_path":"%s"' "$2"
  if [ -n "${1:-}" ]; then printf -v payload '{"session_id":"t1","cwd":"%s","source":"%s"%s}' "$R" "$1" "$tx"
  else printf -v payload '{"session_id":"t1","cwd":"%s"%s}' "$R" "$tx"; fi
  (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
}
# run_card_hook <tool> <a Bash command, or a Write's or an Edit's target> — one PreToolUse payload of the
# main loop's session t1, piped to the hooks kit's scratch-guard.js as this tree holds it ($HOOK), its
# `cwd` and CLAUDE_PROJECT_DIR both the scratch toplevel as git spells it; the hook's stderr to $OUT, and
# the hook's exit (KICK-aKeptRoute-3 S2). The payload's shape is actions-free.fixture.sh's run_fixture_call.
run_card_hook() {
  local payload
  payload=$(node -e '
    const [tool, arg, cwd] = process.argv.slice(1)
    const d = { hook_event_name: "PreToolUse", tool_name: tool, session_id: "t1", cwd }
    d.tool_input = tool === "Bash" ? { command: arg } : tool === "Edit" ? { file_path: arg, old_string: "a", new_string: "b" } : { file_path: arg, content: "b" }
    process.stdout.write(JSON.stringify(d))' "$1" "$2" "$RT") || return 2
  printf '%s' "$payload" | (cd "$R" && env -u GOV_SETTINGS_JSON CLAUDE_PROJECT_DIR="$RT" node "$HOOK" 2>&1 >/dev/null) > "$OUT"
}
# set_card_answer <answer> <next item, empty for null> [rc] — the stub engine's `--json` answer, in the
# engine's own spelling, a frontier row naming another item ahead of `next`, so a match not anchored on
# `next` reads that row's item instead.
set_card_answer() {
  local nx=null j
  [ -z "$2" ] || nx="{\"item\": \"$2\", \"unit\": \"TOOL-tFix-1\", \"actor\": \"agent\", \"key\": \"$2@TOOL-tFix-1#aaaa0003\"}"
  printf -v j '{"slug": "tFix", "state": "building", "units": [{"id": "TOOL-tFix-1", "step": "building", "state": "INPROGRESS"}], "frontier": [{"item": "item.design.unit-spec", "unit": "TOOL-tFix-2", "actor": "agent", "key": "item.design.unit-spec@TOOL-tFix-2#aaaa0004"}], "next": %s, "answer": "%s", "reason": ""}' "$nx" "$1"
  set_card_position json "$j"; set_card_position rc "${3:-0}"
}

write_card_fixture || { echo "card-store: the fixture could not be built under $S"; sed 's/^/    /' "$OUT" 2>/dev/null; exit 2; }
# The installed card-import fixture's blob, as the engine hashes it from the tree it runs in, and that
# tree's toplevel as git spells it, the bytes of the `tree —` cell.
FX_BLOB=$(git -C "$R" hash-object -- "$HERE/card-compaction.fixture.sh" 2>/dev/null)
RT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$R" rev-parse --show-toplevel)

case "$PLANT" in
  render)
    run_card_append; read_ref_card "$O" > "$S/card"
    print_card_held "AC1 the first line names the build at step unrecorded" "$(head -n 1 "$S/card" | grep -q '^card — tFix · step unrecorded · '; echo $?)"
    print_card_held "AC1 the card carries ## pockets and ## route" "$(grep -qx '## pockets' "$S/card" && grep -qx '## route' "$S/card"; echo $?)"
    print_card_held "AC1 its READY line is last" "$(tail -n 1 "$S/card" | grep -q '^READY — tFix'; echo $?)" ;;
  publish)
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    print_card_held "AC2 the bare remote holds $REF" "$([ -n "$c1" ]; echo $?)"
    print_card_held "AC2 the cache's first line names that commit" "$(head -n 1 "$R/.git/orientation/tFix.md" | grep -qx "# card-ref $c1"; echo $?)"
    run_card_engine "$R" --card --publish --build tFix --session t1; c2=$(git -C "$O" rev-parse --verify -q "$REF")
    print_card_held "AC2 a second publish's commit has the first as its parent" "$([ -n "$c2" ] && [ "$c2" != "$c1" ] && [ "$(git -C "$O" rev-parse "$c2^")" = "$c1" ]; echo $?)" ;;
  publish-off)
    # TOOL-dPlacedRequest-33 AC1, AC2: the switch is the driver's, so the conf alone moves it.
    set_card_policy card.snapshot every-transition
    printf 'RUN_CLAIMS="off"\n' > "$R/.unattended.conf"
    run_card_append
    print_card_held "AC1 RUN_CLAIMS off: the append names the remote-ref store unwritten" "$(grep -qx 'card — remote-ref not written: RUN_CLAIMS is off' "$OUT"; echo $?)"
    print_card_held "AC1 the clone cache and the build-folder snapshot are written" "$(grep -qx '# card-ref local' "$R/.git/orientation/tFix.md" && [ "$(measure_card_records "$R")" = 1 ]; echo $?)"
    print_card_held "AC1 the bare remote holds no refs/gov/builds ref" "$([ -z "$(git -C "$O" for-each-ref refs/gov/builds)" ]; echo $?)"
    printf 'RUN_CLAIMS="on"\n' > "$R/.unattended.conf"
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    print_card_held "AC2 RUN_CLAIMS on: the bare remote holds $REF" "$([ -n "$c1" ]; echo $?)"
    print_card_held "AC2 gov-feed.log holds its line" "$(tr -d '\r' < "$R/.git/gov-feed.log" 2>/dev/null | awk -F'\t' -v r="$REF" -v c="$c1" '$2 == r && $5 == c { f = 1 } END { exit !f }'; echo $?)"
    print_card_held "AC2 the cache ref names the same commit" "$([ "$(git -C "$R" rev-parse --verify -q "refs/gov/remote/${REF#refs/gov/}")" = "$c1" ]; echo $?)" ;;
  publish-unwritten)
    # TOOL-dPlacedRequest-33 S2's other unwritten answers: no conf, no driver, and a driver refusal relayed.
    mv "$R/.unattended.conf" "$S/conf.kept"
    run_card_append
    print_card_held "S2 no .unattended.conf: the remote-ref store is named unwritten" "$(grep -qx 'card — remote-ref not written: no .unattended.conf in this tree' "$OUT"; echo $?)"
    mv "$S/conf.kept" "$R/.unattended.conf"
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file unattended unattended.sh); [ -n "$f" ] || { echo "card-store: no driver resolves in $R"; exit 2; }
    mv "$f" "$S/driver.kept"
    run_card_append
    print_card_held "S2 no driver: the remote-ref store is named unwritten" "$(grep -qx 'card — remote-ref not written: no unattended driver resolves in this tree' "$OUT"; echo $?)"
    mv "$S/driver.kept" "$f"
    git -C "$R" remote add second "$O"
    run_card_append
    print_card_held "S2 the driver's refusal is relayed: two remotes, check 24" "$(grep -qx 'card — remote-ref not written: the clone does not declare exactly one remote, check 24' "$OUT"; echo $?)"
    print_card_held "S2 none of the three wrote a ref, and the cache reads local" "$([ -z "$(git -C "$O" for-each-ref refs/gov/builds)" ] && grep -qx '# card-ref local' "$R/.git/orientation/tFix.md"; echo $?)" ;;
  publish-late)
    # TOOL-dPlacedRequest-43 AC17: a stub driver whose lookup answers `none` and whose write lands the
    # card ref on the bare remote, then sleeps past CARD_PUBLISH_BOUND=2; the append names the store
    # `unknown`, since the write landed, never `not written`. Staged against the `not written` kill line.
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file unattended unattended.sh); [ -n "$f" ] || { echo "card-store: no driver resolves in $R"; exit 2; }
    printf '%s\n' 'case "${1:-} ${2:-}" in' \
      '  "--card-ref lookup") echo "card-ref — none"; exit 0 ;;' \
      '  "--card-ref write") c=$(git commit-tree "$(git mktree </dev/null)" -m "gov-card tFix") && git push -q '"$FX_REMOTE"' "$c:'"$REF"'" 2>/dev/null; exec sleep 60 ;;' \
      'esac' 'echo "claims: off"' > "$f"
    CARD_PUBLISH_BOUND=2 run_card_append
    print_card_held "AC17 a killed publish whose write landed names the store unknown" "$(grep -qx 'card — remote-ref unknown: no answer within 2s' "$OUT"; echo $?)"
    print_card_held "AC17 ...never not written" "$(! grep -q '^card — remote-ref not written' "$OUT"; echo $?)"
    print_card_held "AC17 the bare remote holds the ref the write landed" "$(git -C "$O" rev-parse --verify -q "$REF" >/dev/null; echo $?)" ;;
  publish-hung)
    # TOOL-dPlacedRequest-33 AC3: a driver that never answers `--card-ref`, its `--claims` answering off.
    # The clock is the append's excess over a control append whose stub driver answers at once, so the
    # engine's own render time, seconds on a slow node, is not charged to the bound.
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file unattended unattended.sh); [ -n "$f" ] || { echo "card-store: no driver resolves in $R"; exit 2; }
    printf '%s\n' 'case "${1:-}" in --card-ref) echo "card-ref — off"; exit 0 ;; esac' 'echo "claims: off"' > "$f"
    t0=$EPOCHSECONDS; CARD_FETCH_BOUND=4 run_card_append; t1=$EPOCHSECONDS
    printf '%s\n' 'case "${1:-}" in --card-ref) exec sleep 60 ;; esac' 'echo "claims: off"' > "$f"
    t2=$EPOCHSECONDS; CARD_FETCH_BOUND=4 run_card_append; t3=$EPOCHSECONDS
    print_card_held "AC3 the append names no answer within the bound" "$(grep -qx 'card — remote-ref not written: no answer within 4s' "$OUT"; echo $?)"
    print_card_held "AC3 the append took $((t3 - t2 - t1 + t0))s over the control, within the bound plus 3s" "$([ $((t3 - t2 - t1 + t0)) -le 7 ]; echo $?)"
    print_card_held "AC3 the session card is written" "$(grep -q '^READY — tFix' "$(read_card_copy "$R" t1)"; echo $?)" ;;
  store-remote|store-local|store-folder|store-empty)
    case "$PLANT" in
      store-remote) set_card_policy card.store remote-ref ;; store-local) set_card_policy card.store local-clone ;;
      store-folder) set_card_policy card.store build-folder ;; store-empty) set_card_policy card.store "" ;;
    esac
    set_card_policy card.snapshot every-transition
    run_card_append
    ref=$(git -C "$O" rev-parse --verify -q "$REF" >/dev/null; echo $?); cache=$([ -f "$R/.git/orientation/tFix.md" ]; echo $?)
    folder=$([ "$(measure_card_records "$R")" -gt 0 ]; echo $?)
    case "$PLANT" in
      store-remote) want="0 1 1" ;; store-local) want="1 0 1" ;; store-folder) want="1 1 0" ;; store-empty) want="1 1 1" ;;
    esac
    print_card_held "AC3 written: remote-ref $([ "$ref" = 0 ] && echo yes || echo no) · local-clone $([ "$cache" = 0 ] && echo yes || echo no) · build-folder $([ "$folder" = 0 ] && echo yes || echo no)" "$([ "$ref $cache $folder" = "$want" ]; echo $?)"
    if [ "$PLANT" = store-empty ]; then
      print_card_held "AC3 the empty set is refused, named" "$(grep -q '^card — skipped: card.store refused' "$OUT"; echo $?)"
      print_card_held "AC3 the session card alone is written" "$(grep -q '^READY — tFix' "$(read_card_copy "$R" t1)"; echo $?)"
    fi ;;
  follow-rerender|follow-per-step|follow-fixed)
    case "$PLANT" in
      follow-per-step) set_card_policy card.follows card-per-step ;; follow-fixed) set_card_policy card.follows fixed-at-start ;;
    esac
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    run_card_engine "$R" --card --follow --build tFix --to designing; read_ref_card "$O" > "$S/card"
    case "$PLANT" in
      follow-rerender) print_card_held "AC4 re-render-at-transition: step designing, the tail kept" "$(head -n 1 "$S/card" | grep -q '^card — tFix · step designing ·' && grep -qx '## route' "$S/card"; echo $?)" ;;
      follow-per-step) print_card_held "AC4 card-per-step: step designing, READY — none yet, no route" "$(head -n 1 "$S/card" | grep -q '^card — tFix · step designing ·' && grep -qx 'READY — none yet' "$S/card" && ! grep -qx '## route' "$S/card"; echo $?)" ;;
      follow-fixed) print_card_held "AC4 fixed-at-start: the ref is unchanged" "$([ "$(git -C "$O" rev-parse --verify -q "$REF")" = "$c1" ] && grep -q 'fixed-at-start: nothing written' "$OUT"; echo $?)" ;;
    esac
    run_card_engine "$R" --card --follow --build tFix --to landed --terminal
    print_card_held "AC4 a terminal follow publishes step landed, marked terminal" "$(read_ref_card "$O" | head -n 1 | grep -q '^card — tFix · step landed ·' && git -C "$O" log -1 --format=%B "$REF" | sed -n 3p | grep -qx 'step: landed · terminal'; echo $?)" ;;
  snapshot-terminal|snapshot-every)
    run_card_append
    [ "$PLANT" = snapshot-terminal ] || set_card_policy card.snapshot every-transition
    run_card_engine "$R" --card --follow --build tFix --to designing
    run_card_engine "$R" --card --follow --build tFix --to landed --terminal
    n=$(measure_card_records "$R"); want=1; [ "$PLANT" = snapshot-terminal ] || want=2
    print_card_held "AC5 the build folder holds $n card record(s), $want owed" "$([ "$n" = "$want" ]; echo $?)"
    br=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file memory-tree build_records.py); bad=0
    for f in "$R"/memory/builds/tFix/build/*-card-*.md; do
      [ -f "$f" ] || continue
      (cd "$R" && "$PY" "$br" read "memory/builds/tFix/build/${f##*/}") > "$OUT" 2>&1 || bad=1
    done
    print_card_held "AC5 build_records.py read grades each record clean" "$bad"
    print_card_held "AC5 each record is committed alone" "$(git -C "$R" log -1 --format=%s | grep -q '^card snapshot(tFix): landed$' && [ -z "$(git -C "$R" status --porcelain -- memory)" ]; echo $?)"
    if [ "$PLANT" = snapshot-terminal ]; then
      gi=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file memory-tree gen_build_index.py)
      (cd "$R" && "$PY" "$gi" --print-bindings) > "$OUT" 2>&1
      rec=$(cd "$R" && ls memory/builds/tFix/build/*-card-1.md 2>/dev/null)
      print_card_held "AC12 --print-bindings prints an S row for $rec of kind card and the anchor TOOL-tFix-1, and no A row" \
        "$(tr -d '\r' < "$OUT" | grep -q "^S	$rec	card	.*TOOL-tFix-1" && ! tr -d '\r' < "$OUT" | grep -q "^A	$rec"; echo $?)"
    fi ;;
  lookup|lookup-offline)
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    # The lookup is the driver's (TOOL-dPlacedRequest-34 S12), so the clone checks out main, its kits and
    # its `.unattended.conf` with it: the bare remote's HEAD names no branch the fixture pushed.
    git clone -q -b main "$O" "$S/clone2" 2>/dev/null && git -C "$S/clone2" config core.hooksPath "$S/hooks"
    mkdir -p "$S/clone2/.git/orientation" && printf '# card-ref 0000000000000000000000000000000000000000\ncard — tFix · step stale · published - · by t0\n' > "$S/clone2/.git/orientation/tFix.md"
    run_card_engine "$S/clone2" --card --lookup --build tFix --session t2
    print_card_held "AC6 a stale cache is not trusted: re-derived" "$(grep -q '^card — tFix · re-derived · ref ' "$OUT"; echo $?)"
    print_card_held "AC6 t2.md holds the session's header and the build card's tail" "$(head -n 1 "$(read_card_copy "$S/clone2" t2)" | grep -q '^orientation — t2 ' && grep -qx '## route' "$(read_card_copy "$S/clone2" t2)"; echo $?)"
    print_card_held "AC6 the cache is rewritten to the ref" "$(head -n 1 "$S/clone2/.git/orientation/tFix.md" | grep -qx "# card-ref $c1"; echo $?)"
    if [ "$PLANT" = lookup-offline ]; then
      mv "$O" "$O.gone"
      CARD_FETCH_BOUND=10 run_card_engine "$S/clone2" --card --lookup --build tFix --session t2
      print_card_held "AC6 the remote unreachable: evidence, read the cache" "$(grep -q '^card — tFix · evidence · ref  · read the cache' "$OUT"; echo $?)"
    fi ;;
  lookup-upstream)
    # TOOL-dPlacedRequest-34 AC9: the lookup fetches from the remote the driver resolves, never `origin`.
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    git clone -q -b main "$O" "$S/clone2" 2>/dev/null && git -C "$S/clone2" config core.hooksPath "$S/hooks" \
      && git -C "$S/clone2" remote rename origin upstream
    run_card_engine "$S/clone2" --card --lookup --build tFix --session t2
    print_card_held "AC9 a clone whose one remote is upstream reads the card: re-derived at ${c1:0:8}" "$(grep -q "^card — tFix · re-derived · ref ${c1:0:8} " "$OUT"; echo $?)" ;;
  lookup-hung)
    # TOOL-dPlacedRequest-34 AC11: a driver that never answers the lookup; the clock is the excess over a
    # control lookup whose stub answers at once, as publish-hung measures, and the cache answers.
    run_card_append
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file unattended unattended.sh); [ -n "$f" ] || { echo "card-store: no driver resolves in $R"; exit 2; }
    printf '%s\n' 'case "${1:-}" in --card-ref) echo "card-ref — none"; exit 0 ;; esac' 'echo "claims: off"' > "$f"
    t0=$EPOCHSECONDS; CARD_FETCH_BOUND=4 run_card_engine "$R" --card --lookup --build tFix --session t2; t1=$EPOCHSECONDS
    printf '%s\n' 'case "${1:-}" in --card-ref) exec sleep 60 ;; esac' 'echo "claims: off"' > "$f"
    t2=$EPOCHSECONDS; CARD_FETCH_BOUND=4 run_card_engine "$R" --card --lookup --build tFix --session t2; t3=$EPOCHSECONDS
    print_card_held "AC11 a silent driver reads the next store: evidence" "$(grep -q '^card — tFix · evidence · ' "$OUT"; echo $?)"
    print_card_held "AC11 the lookup took $((t3 - t2 - t1 + t0))s over the control, within the bound plus 3s" "$([ $((t3 - t2 - t1 + t0)) -le 7 ]; echo $?)" ;;
  replay)
    # TOOL-dPlacedRequest-34 AC12: the replay's lookup is the driver's, which writes no FETCH_HEAD.
    run_card_append
    : > "$R/.git/FETCH_HEAD"; touch -d '2001-01-01 00:00:00' "$R/.git/FETCH_HEAD"; m0=$(stat -c %Y "$R/.git/FETCH_HEAD")
    printf -v payload '{"session_id":"t1","cwd":"%s"}' "$R"
    (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
    print_card_held "AC12 the replay re-keyed the routed build's card" "$(grep -q '^card — tFix · ' "$OUT"; echo $?)"
    print_card_held "AC12 FETCH_HEAD's mtime is unchanged" "$([ "$(stat -c %Y "$R/.git/FETCH_HEAD")" = "$m0" ]; echo $?)"
    # TOOL-dWellOiledMachine-38 S5, the legacy arm: a session whose binding holds no card replays the retired
    # per-session card, read as an upgrade step; the binding's own card view is every other case's.
    printf 'orientation — tL · written 2026-01-01T00:00:00+0000 · by manifest-check.sh --card --write\nREADY — none yet\n' > "$R/.git/orientation/tL.md"
    printf -v payload '{"session_id":"tL","cwd":"%s"}' "$R"
    (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
    print_card_held "WOM38 AC6 the replay reads the legacy card where no binding holds one" \
      "$(grep -q '^orientation — tL · written 2026-01-01T00:00:00+0000 ' "$OUT"; echo $?)" ;;
  fixture-run)
    # KICK-dKeptSession-12 AC4: the verb over a stub fixture exiting 0, 1 and 2, each into its own
    # scratch dir; every file under the scratch tree but those dirs and the case's output is listed
    # before and after, so a write outside <dir> other than the verdict is seen. The verdict records PATH's
    # `claude` (KICK-dKeptSession-37 S2), so a stub answering 9.9.2 stands first on PATH.
    export AI_AGENT=claude-code_9-9-2_agent
    write_claude_stub 'echo "9.9.2 (Claude Code)"'
    v="$R/.git/orientation/card-fixture.verdict"; mkdir -p "$S/snap"
    printf 'exit 0\n' > "$S/stub0.sh"
    printf '%s\n' 'echo "card-compaction: FAILED limb B — the stub names its limb"' 'exit 1' > "$S/stub1.sh"
    printf 'exit 2\n' > "$S/stub2.sh"
    find "$S" -path "$S/snap" -prune -o -path "$S/fx*" -prune -o -path "$OUT" -prune -o -type f -printf '%p %s %T@\n' | sort > "$S/snap/before"
    for x in 0 1 2; do
      CARD_FIXTURE="$S/stub$x.sh" run_card_engine "$R" --card --fixture-run "$S/fx$x"; rc=$?
      case "$x" in 0) want='pass' ;; 1) want='red B' ;; 2) want='absent' ;; esac
      b8=$(git -C "$R" hash-object -- "$S/stub$x.sh" | cut -c1-8)
      print_card_held "AC4 a stub exiting $x records $want, and the verb prints that line and exits 0" \
        "$([ "$rc" = 0 ] && grep -qx "card-fixture — $want · fixture $b8 · cli 9\.9\.2 · [0-9T:+-]*" "$v" && [ "$(tr -d '\r' < "$OUT")" = "$(tr -d '\r' < "$v")" ]; echo $?)"
    done
    find "$S" -path "$S/snap" -prune -o -path "$S/fx*" -prune -o -path "$OUT" -prune -o -type f -printf '%p %s %T@\n' | sort > "$S/snap/after"
    moved=$(diff "$S/snap/before" "$S/snap/after" | sed -n 's/^[<>] \(.*\) [0-9]* [0-9.]*$/\1/p' | sort -u)
    print_card_held "AC4 nothing outside the scratch dirs was written but the verdict (moved: ${moved:-none})" "$([ "$moved" = "$v" ]; echo $?)"
    rm -f "$v"
    CARD_FIXTURE="$S/stub9.sh" run_card_engine "$R" --card --fixture-run "$S/fx9"; rc=$?
    print_card_held "AC4 with CARD_FIXTURE naming no file the verb exits 2 and writes no verdict" "$([ "$rc" = 2 ] && [ ! -e "$v" ]; echo $?)" ;;
  fixture-run-cli)
    # KICK-dKeptSession-37 AC2, AC3: the verdict records the version of the `claude` first on PATH, the
    # binary the fixture launches, never the one AI_AGENT names; a stub printing no version records
    # `unknown`, and a card written beside it keeps the `cli —` cell's skipped: reason.
    export AI_AGENT=claude-code_9-9-2_agent
    v="$R/.git/orientation/card-fixture.verdict"
    printf 'exit 0\n' > "$S/stub0.sh"
    write_claude_stub 'echo "9.9.1 (Claude Code)"'
    CARD_FIXTURE="$S/stub0.sh" run_card_engine "$R" --card --fixture-run "$S/fx0"; rc=$?
    print_card_held "AC2 the verdict records PATH's claude 9.9.1, not AI_AGENT's 9.9.2" \
      "$([ "$rc" = 0 ] && grep -q '^card-fixture — pass · fixture [0-9a-f]\{8\} · cli 9\.9\.1 · ' "$v"; echo $?)"
    write_claude_stub 'exit 1'
    CARD_FIXTURE="$S/stub0.sh" run_card_engine "$R" --card --fixture-run "$S/fx1"; rc=$?
    print_card_held "AC3 a PATH claude printing nothing records cli unknown" \
      "$([ "$rc" = 0 ] && grep -q '^card-fixture — pass · fixture [0-9a-f]\{8\} · cli unknown · ' "$v"; echo $?)"
    run_card_engine "$R" --card --write --session t1
    print_card_held "AC3 the card's cli — cell keeps its reason" \
      "$(grep -m1 '^cli — ' "$(read_card_copy "$R" t1)" | tr -d '\r' | grep -qx 'cli — skipped: claude --version printed no version'; echo $?)" ;;
  context-*|partial-*|terminal-route|fixture-stale|fixture-cli-*|worktree-named|replay-order)
    case "$PLANT" in context-*|fixture-stale|fixture-cli-path-differs|worktree-named|replay-order) export AI_AGENT=claude-code_9-9-2_agent ;; fixture-cli-unknown) unset AI_AGENT ;; fixture-cli-short) export AI_AGENT=claude-code_9-9-0_agent ;; esac
    # The verdict's reader compares a recorded pass with PATH's `claude` too (KICK-dKeptSession-38 S1),
    # so every case replaying one past its blob test answers from a stub, never the node's own binary.
    case "$PLANT" in context-always-resume|fixture-stale|fixture-cli-*) write_claude_stub 'echo "9.9.2 (Claude Code)"' ;; esac
    if [ "$PLANT" = worktree-named ]; then
      # The build card published from a linked worktree, so its `tree —` cell names that tree, and the
      # replay below runs in the primary.
      git -C "$R" worktree add -q "$S/wt" -b wt 2>/dev/null || { echo "card-store: no worktree could be added under $S"; exit 2; }
      WT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$S/wt" rev-parse --show-toplevel)
      write_card_body "$S/body" 1
      (cd "$S/wt" && bash "$CHECK" --card --append --session t1 < "$S/body") > "$OUT" 2>&1
    else
      run_card_append
    fi
    case "$PLANT" in
      context-always-resume|context-fixture-red|fixture-stale|fixture-cli-*) set_card_policy resume.context always-resume ;;
      context-always-fresh) set_card_policy resume.context always-fresh ;;
      partial-restart) set_card_policy resume.partial restart-item ;; partial-ask) set_card_policy resume.partial ask-owner ;;
    esac
    tx="$S/transcript.jsonl"; : > "$tx"; touch -d "@$(( EPOCHSECONDS - 1800 ))" "$tx"
    printf -v payload '{"session_id":"t1","transcript_path":"%s","cwd":"%s"}' "$tx" "$R"
    case "$PLANT" in
      context-always-resume) set_card_verdict pass "${FX_BLOB:0:8}" 9.9.2 ;;
      context-fixture-red)
        printf '@.claude/orientation-card.md\n' > "$R/CLAUDE.md"
        set_card_verdict 'red A' "${FX_BLOB:0:8}" 9.9.2 ;;
      fixture-stale) set_card_verdict pass 00000000 9.9.2 ;;
      fixture-cli-path-differs) set_card_verdict pass "${FX_BLOB:0:8}" 9.9.2; write_claude_stub 'echo "9.9.1 (Claude Code)"' ;;
      fixture-cli-unknown) set_card_verdict pass "${FX_BLOB:0:8}" unknown ;;
      fixture-cli-short) set_card_verdict pass "${FX_BLOB:0:8}" 9.9; write_claude_stub 'echo "9.9.0 (Claude Code)"' ;;
      context-transcript-absent) printf -v payload '{"session_id":"t1","cwd":"%s"}' "$R" ;;
      partial-*) : > "$R/one.txt"; : > "$R/two.txt" ;;
    esac
    if [ "$PLANT" = terminal-route ]; then
      run_card_engine "$R" --card --follow --build tFix --to landed --terminal
      cp "$(read_card_copy "$R" t1)" "$S/before"
      write_card_body "$S/route" 0
      (cd "$R" && bash "$CHECK" --card --append --session t1 < "$S/route") > "$OUT" 2>&1; rc=$?
      print_card_held "AC9 a route to a terminal build exits 1 printing route R7 REFUSED" "$([ "$rc" = 1 ] && grep -q 'route R7 REFUSED' "$OUT"; echo $?)"
      print_card_held "AC9 the card is unchanged" "$(cmp -s "$S/before" "$(read_card_copy "$R" t1)"; echo $?)"
    fi
    (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
    case "$PLANT" in
      context-idle) print_card_held "AC7 fresh-when-idle, idle 1800s: fresh, in the publisher's tree" "$([[ $(grep '^resume — ' "$OUT" | tr -d '\r') == "resume — fresh recommended: idle 1"*"s past 300s · in $RT (resume.context: fresh-when-idle)" ]]; echo $?)" ;;
      context-always-resume) print_card_held "AC2 always-resume, a pass recorded for this fixture and cli: resume, no override" "$(grep -qx 'resume — resume recommended (resume.context: always-resume)' "$OUT"; echo $?)" ;;
      context-always-fresh) print_card_held "AC7 always-fresh: fresh, in the publisher's tree" "$(grep -qxF "resume — fresh recommended · in $RT (resume.context: always-fresh)" "$OUT"; echo $?)" ;;
      context-fixture-red)
        want='(resume.context: always-resume read as fresh-when-idle · card-import fixture red: red A)'
        print_card_held "AC1 always-resume, a red verdict recorded and the import line present: fresh, the override named" "$(grep -F "$want" "$OUT" | grep -q '^resume — fresh recommended: idle '; echo $?)" ;;
      fixture-stale)
        print_card_held "AC3 a pass recorded for another fixture blob overrides" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: recorded for fixture 00000000, now ${FX_BLOB:0:8})"; echo $?)"
        set_card_verdict pass "${FX_BLOB:0:8}" 1.0.0
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "AC3 a pass recorded under another cli overrides, named against PATH's" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: recorded under cli 1.0.0, PATH now 9.9.2)"; echo $?)" ;;
      fixture-cli-path-differs)
        # KICK-dKeptSession-38 AC1, AC2: a pass recorded at 9.9.2 replayed under each side differing in
        # turn, then under all three equal.
        print_card_held "AC1 the session's 9.9.2 equal, PATH's 9.9.1 not: fresh, the PATH reason named" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: recorded under cli 9.9.2, PATH now 9.9.1)"; echo $?)"
        write_claude_stub 'echo "9.9.2 (Claude Code)"'; export AI_AGENT=claude-code_9-9-3_agent
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "AC2 PATH's 9.9.2 equal, the session's 9.9.3 not: fresh, the session reason named" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: fixture ran cli 9.9.2, this session runs 9.9.3)"; echo $?)"
        export AI_AGENT=claude-code_9-9-2_agent
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "AC2 all three 9.9.2: resume, no override" "$(grep -qx 'resume — resume recommended (resume.context: always-resume)' "$OUT"; echo $?)" ;;
      fixture-cli-unknown)
        # KICK-dKeptSession-38 AC3 and S2's other two sides: an unknown version is red, never an equality.
        print_card_held "AC3 a recorded cli unknown, AI_AGENT unset: fresh, unknown named for the record" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: cli version unknown · recorded)"; echo $?)"
        set_card_verdict pass "${FX_BLOB:0:8}" 9.9.2; write_claude_stub 'exit 1'; export AI_AGENT=claude-code_9-9-2_agent
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "S2 a PATH claude printing no version: fresh, unknown named for PATH" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: cli version unknown · PATH)"; echo $?)"
        write_claude_stub 'echo "9.9.2 (Claude Code)"'; unset AI_AGENT
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "S2 AI_AGENT naming no version: fresh, unknown named for the session" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF "card-import fixture red: cli version unknown · session)"; echo $?)" ;;
      fixture-cli-short)
        # KICK-dKeptSession-56 AC19, S37: a pass recorded under cli 9.9 replayed with PATH and the session at
        # 9.9.0, one version field by field, so no override; a string compare would red it as recorded under
        # cli 9.9, PATH now 9.9.0.
        print_card_held "AC19 a pass recorded under cli 9.9, PATH and the session at 9.9.0: resume, no override" "$(grep -qx 'resume — resume recommended (resume.context: always-resume)' "$OUT"; echo $?)" ;;
      worktree-named)
        print_card_held "AC5 a fresh recommendation names the worktree the stored tree cell names" "$([[ $(grep '^resume — ' "$OUT" | tr -d '\r') == "resume — fresh recommended: idle 1"*"s past 300s · in $WT (resume.context: fresh-when-idle)" ]] && [ "$WT" != "$RT" ]; echo $?)"
        git -C "$R" worktree remove --force "$S/wt" 2>/dev/null
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "AC5 that tree no longer listed: a new worktree of tFix" "$(grep '^resume — fresh recommended: idle ' "$OUT" | grep -qF ' · in a new worktree of tFix (resume.context: fresh-when-idle)'; echo $?)" ;;
      replay-order)
        at=$(tr -d '\r' < "$OUT" | awk '/^READY — tFix/ && !r { r = NR } /^card — tFix · / && !c { c = NR } /^route — / && !o { o = NR }
          /^resume — / && !e { e = NR } /^partial — / && !p { p = NR } /^now — / && !n { n = NR } END { print r + 0, c + 0, o + 0, e + 0, p + 0, n + 0 }')
        read -r l1 l2 l3 l4 l5 l6 <<<"$at"
        print_card_held "AC6 READY, card, route, resume, partial and now at lines $at, increasing" "$([ "$l1" -gt 0 ] && [ "$l1" -lt "$l2" ] && [ "$l2" -lt "$l3" ] && [ "$l3" -lt "$l4" ] && [ "$l4" -lt "$l5" ] && [ "$l5" -lt "$l6" ]; echo $?)" ;;
      context-transcript-absent)
        print_card_held "AC7 no transcript_path: fresh, transcript absent, in the publisher's tree" "$(grep -qxF "resume — fresh recommended: transcript absent · in $RT (resume.context: fresh-when-idle)" "$OUT"; echo $?)"
        printf -v payload '{"session_id":"t1","transcript_path":"%s","cwd":"%s"}' "$S/deleted.jsonl" "$R"
        (cd "$R" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
        print_card_held "AC7 a transcript_path naming a deleted file: the same" "$(grep -qxF "resume — fresh recommended: transcript absent · in $RT (resume.context: fresh-when-idle)" "$OUT"; echo $?)" ;;
      partial-*)
        v=${PLANT#partial-}; case "$v" in continue) v=continue-item ;; restart) v=restart-item ;; ask) v=ask-owner ;; esac
        print_card_held "AC8 the partial line counts 2 paths and names $v" "$(grep -q "^partial — 2 uncommitted path(s) · resume.partial: $v · " "$OUT"; echo $?)"
        [ "$v" != restart-item ] || print_card_held "AC8 the kickoff's RESUME.md states the restart act (TOOL-dPlacedRequest-34 S36)" "$(grep -q 'partial/<slug>/<sid8>' "$HERE/RESUME.md"; echo $?)" ;;
      terminal-route) print_card_held "AC9 a replay over the card routed there re-checks R7" "$(grep -qx 'route — re-checked · R7' "$OUT"; echo $?)" ;;
    esac ;;
  close-follow-twice)
    run_card_append
    run_card_engine "$R" --card --follow --build tFix --to withdrawn --terminal
    run_card_engine "$R" --card --follow --build tFix --to withdrawn --terminal
    print_card_held "AC13 the second follow keeps the snapshot, named" "$(grep -qx 'card — snapshot kept: withdrawn already recorded' "$OUT"; echo $?)"
    rec=$(ls "$R"/memory/builds/tFix/build/*-card-*.md 2>/dev/null)
    print_card_held "AC13 one card record, its Step withdrawn" "$([ "$(measure_card_records "$R")" = 1 ] && grep -qx -- '- \*\*Step:\*\* withdrawn' "$rec"; echo $?)" ;;
  follow-offline-publish|follow-offline-publish-online|follow-foreign-after-cached|follow-foreign-after-offline)
    # TOOL-dPlacedRequest-99 S4: a follow's stored tail is the FRESHER card of the selected stores. The
    # two offline plants publish online, look the card up, then publish again from a later base with the
    # remote gone, so the cache alone holds the newer card under `# card-ref local`; the follow, offline
    # or with the remote answering again, carries that card's tail and says `tail from cache` (S6). The
    # two foreign plants plant a second writer's publish on the ref, stamped later than the cache, after
    # this node cached its own published sha or after an offline local write; the follow carries the
    # foreign tail, and the lookup that `resolve_build_card` runs after it re-keys the same card. Staged
    # against the ref-first order, each offline plant misses with the older tail; against a rule taking
    # the cache whenever its `# card-ref` is `local` or differs from the ref, each foreign plant misses.
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF"); cache="$R/.git/orientation/tFix.md"
    old=$(read_ref_card "$O" | tail -n 1)
    case "$PLANT" in
      follow-offline-publish|follow-offline-publish-online)
        run_card_engine "$R" --card --lookup --build tFix --session t1 ;;
      follow-foreign-after-cached)
        print_card_held "S4 the publish cached its own sha" "$(head -n 1 "$cache" | tr -d '\r' | grep -qx "# card-ref $c1"; echo $?)" ;;
    esac
    if [ "$PLANT" != follow-foreign-after-cached ]; then
      sleep 1; git -C "$R" commit -q --allow-empty -m "fixture: a later base"
      mv "$O" "$O.gone"; CARD_FETCH_BOUND=10 run_card_append
      want=$(tail -n 1 "$cache" | tr -d '\r')
      print_card_held "S4 the offline publish wrote the cache alone, # card-ref local, a READY line other than the ref's" \
        "$(head -n 1 "$cache" | tr -d '\r' | grep -qx '# card-ref local' && [ -n "$want" ] && [ "$want" != "$old" ]; echo $?)"
      [ "$PLANT" = follow-offline-publish ] || mv "$O.gone" "$O"
    fi
    case "$PLANT" in
      follow-foreign-*)
        sleep 1; printf -v at '%(%Y-%m-%dT%H:%M:%S%z)T' -1
        git -C "$O" log -1 --format=%B "$REF" -- | tr -d '\r' \
          | sed -e '4s/^session: .*/session: tF/' -e "6s/ · published [^ ]* · by .*/ · published $at · by tF/" \
                -e '/^READY — tFix/s/ · base [0-9a-f]* · / · base f0f0f0f0f0f0 · /' > "$S/foreign.msg"
        f1=$(git -C "$O" -c user.name=foreign -c user.email=foreign@test commit-tree "$REF^{tree}" -p "$REF" -F "$S/foreign.msg") \
          && git -C "$O" update-ref "$REF" "$f1" "$c1"
        print_card_held "S4 a second writer's publish stands on the ref, stamped $at" "$([ "$(git -C "$O" rev-parse --verify -q "$REF")" = "$f1" ]; echo $?)"
        want=$(grep '^READY — tFix' "$S/foreign.msg") ;;
    esac
    CARD_FETCH_BOUND=10 run_card_engine "$R" --card --follow --build tFix --to designing; cp "$OUT" "$S/follow.out"
    [ -d "$O" ] || mv "$O.gone" "$O"
    if [ "$PLANT" = follow-offline-publish ]; then
      tail -n +2 "$cache" | tr -d '\r' > "$S/card"
      print_card_held "S6 the follow's local-clone line says tail from cache" "$(grep -q '^card — tFix · step designing · local-clone .* · tail from cache$' "$S/follow.out"; echo $?)"
    else
      read_ref_card "$O" > "$S/card"
    fi
    print_card_held "S4 the follow's card is at step designing and carries the newer publish's tail" \
      "$(head -n 1 "$S/card" | grep -q '^card — tFix · step designing ·' && [ "$(tail -n 1 "$S/card")" = "$want" ]; echo $?)"
    case "$PLANT" in
      follow-foreign-*)
        # KICK-aKeptRoute-1 S4, S7: session t1 holds a real READY line, so the lookup keeps its authored tail
        # and takes the published card's `## pointers` section alone. Staged against a lookup writing the
        # foreign tail, whose READY line names another base, the row reds.
        read_card_authored "$(read_card_copy "$R" t1)" > "$S/kept"
        run_card_engine "$R" --card --lookup --build tFix --session t1
        print_card_held "S4 the lookup, run after the follow, keeps t1's authored tail and takes that card's ## pointers section" \
          "$(grep -q '^card — tFix · ' "$OUT" && check_card_kept && [ -n "$(read_card_section "$S/card")" ] \
            && [ "$(read_card_section "$(read_card_copy "$R" t1)")" = "$(read_card_section "$S/card")" ]; echo $?)" ;;
    esac ;;
  pointers-render)
    # KICK-dKeptSession-13 AC1, AC11: `--card --pointers` over two `journal` records, one spec-audit record
    # and a FORKED unit, the stub answering K1. Staged against an older record of a kind winning, the
    # resolved spec listed, or the section after the READY line, a row reds; AC11's second row is the
    # failing case, a section missing a POINTER_LINES line passing the check.
    write_card_records; set_card_position key "$K1"; set_card_position forked TOOL-tFix-2
    run_card_append
    run_card_engine "$R" --card --pointers --build tFix --session t1
    read_ref_card "$O" > "$S/card"; read_card_section "$S/card" > "$S/sec"; h8=$(git -C "$R" rev-parse --short=8 HEAD)
    print_card_held "AC1 records — names the newer journal as its kind log and the review, never the older journal" \
      "$(grep -q '^records — .*log memory/builds/tFix/build/2026-01-02-build-TOOL-tFix-1-agent-ledger\.md' "$S/sec" \
        && grep -q '^records — .*spec-audit memory/builds/tFix/reviews/2026-01-01-review-TOOL-tFix-1-spec-audit\.md' "$S/sec" \
        && ! grep -q '2026-01-01-build-TOOL-tFix-1-agent-ledger' "$S/sec"; echo $?)"
    print_card_held "AC1 forks — names the FORKED spec's §8 alone" "$(grep -qx 'forks — memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-2\.md §8' "$S/sec"; echo $?)"
    print_card_held "AC1 item — names the stub's key at HEAD $h8" "$(grep -qxF "item — $K1 · at $h8" "$S/sec"; echo $?)"
    print_card_held "AC1 the section sits above the READY line, which is still last" \
      "$(tr -d '\r' < "$S/card" | awk '/^## pointers$/ { p = NR } /^READY — / { r = NR } END { exit !(p && r > p && r == NR) }'; echo $?)"
    run_card_engine "$R" --card --check --session t1; rc=$?
    print_card_held "AC11 --card --check passes the session card as written" "$([ "$rc" = 0 ] && read_card_section "$(read_card_copy "$R" t1)" | grep -q '^forks — '; echo $?)"
    grep -v '^forks — ' "$(read_card_copy "$R" t1)" > "$S/t1.cut" && write_card_view "$R" t1 < "$S/t1.cut"
    run_card_engine "$R" --card --check --session t1; rc=$?
    print_card_held "AC11 with its forks — line cut the check exits 1 naming forks —" "$([ "$rc" = 1 ] && grep -q "no 'forks —' line" "$OUT"; echo $?)" ;;
  pointers-boundary)
    # KICK-dKeptSession-13 AC2: the session card brought to K1, then the stub at K2. Staged against a
    # crossing that leaves the ref's `item —` unchanged, the first row reds; against a run with no
    # crossing that publishes, the second.
    run_card_append; set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC2 a card with no section crosses none → K1" "$(grep -qxF "boundary — none → $K1" "$OUT"; echo $?)"
    set_card_position key "$K2"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC2 K1 → K2 prints the crossing and the ref's card reads item — K2" \
      "$(grep -qxF "boundary — $K1 → $K2" "$OUT" && read_ref_card "$O" | grep -q "^item — $K2 · at "; echo $?)"
    c1=$(git -C "$O" rev-parse --verify -q "$REF"); git -C "$R" commit -q --allow-empty -m "fixture: another commit"; h8=$(git -C "$R" rev-parse --short=8 HEAD)
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC2 the stub still at K2 after a commit: nothing published, the session card's at reads $h8" \
      "$(grep -qxF "boundary — none crossed · item $K2" "$OUT" && [ "$(git -C "$O" rev-parse --verify -q "$REF")" = "$c1" ] \
        && read_card_section "$(read_card_copy "$R" t1)" | grep -qxF "item — $K2 · at $h8"; echo $?)"
    run_card_engine "$R" --card --boundary --build tFix --session t1 --out "$S/boundary.out"
    print_card_held "AC2 with --out the stdout is empty and the file holds the lines" "$([ ! -s "$OUT" ] && grep -qxF "boundary — none crossed · item $K2" "$S/boundary.out"; echo $?)"
    run_card_engine "$R" --card --boundary --build tFix --session t1 --out "$S/nowhere/boundary.out"; rc=$?
    print_card_held "AC2 an --out whose directory does not exist is refused, exit 2" "$([ "$rc" = 2 ] && [ ! -e "$S/nowhere" ]; echo $?)" ;;
  pointers-bound)
    # KICK-dReboundCard-4 AC1, AC2: the item boundary reads its own bound. A stub sleeping 3 s, PINNED by
    # this plant, answers under CARD_POSITION_BOUND=1 with CARD_BOUNDARY_BOUND=10; under CARD_BOUNDARY_BOUND=1
    # the verb skips, naming the variable and the driver's --plan. Staged against run_item_boundary's
    # timeout reading CARD_POSITION_BOUND, the first row reds.
    run_card_append; set_card_position key "$K1"; set_card_position delay 3
    CARD_POSITION_BOUND=1 CARD_BOUNDARY_BOUND=10 run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC1 under CARD_POSITION_BOUND=1 and CARD_BOUNDARY_BOUND=10 a 3 s read crosses none → K1" \
      "$(grep -qxF "boundary — none → $K1" "$OUT"; echo $?)"
    CARD_BOUNDARY_BOUND=1 run_card_engine "$R" --card --boundary --build tFix --session t1
    set_card_position delay 0
    print_card_held "AC2 under CARD_BOUNDARY_BOUND=1 the skip names the bound's value and variable and the driver's --plan" \
      "$(tr -d '\r' < "$OUT" | grep -qxF "boundary — skipped: the position read did not answer within 1s (CARD_BOUNDARY_BOUND); it runs the unattended driver's --plan"; echo $?)" ;;
  pointers-at-transitions)
    # KICK-dKeptSession-13 AC3: under at-transitions a crossing publishes nothing and the follow re-renders.
    set_card_policy card.pointers at-transitions
    run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF"); set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC3 the crossing leaves the ref unchanged and rewrites the session card's item — line" \
      "$(grep -qxF "boundary — none → $K1" "$OUT" && [ "$(git -C "$O" rev-parse --verify -q "$REF")" = "$c1" ] \
        && read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $K1 · at "; echo $?)"
    # KICK-dKeptSession-44 S10, AC8: the tree's card file, which KICK-dKeptSession-8's arm reads, is
    # re-rendered at the same crossing, so under at-transitions it holds the new item too. Staged against a
    # crossing that skips write_card_file, the row reds on the stale item.
    print_card_held "AC8 the crossing re-renders the tree card file to item — $K1" \
      "$(read_card_section "$R/.claude/orientation-card.md" | grep -q "^item — $K1 · at "; echo $?)"
    run_card_engine "$R" --card --follow --build tFix --to designing
    print_card_held "AC3 the follow re-renders the section with the stub's key" \
      "$(read_ref_card "$O" | head -n 1 | grep -q '^card — tFix · step designing ·' && read_ref_card "$O" | grep -q "^item — $K1 · at "; echo $?)" ;;
  pointers-cap)
    # KICK-dKeptSession-13 AC6: a cap the card fits under without its section and not with it, the
    # `## pockets` section's room taken out, since the render drops it before it refuses the card.
    set_card_position key "$K1"; run_card_append; c1=$(git -C "$O" rev-parse --verify -q "$REF")
    read_ref_card "$O" > "$S/card"
    b=$(wc -c < "$S/card"); sb=$(read_card_section "$S/card" | wc -c)
    pb=$(tr -d '\r' < "$S/card" | awk '/^## pockets$/ { p = 1 } /^recent —/ { p = 0 } p' | wc -c)
    CARD_CAP_BYTES=$((b - pb - sb / 2)) run_card_engine "$R" --card --pointers --build tFix --session t1
    print_card_held "AC6 under CARD_CAP_BYTES=$((b - pb - sb / 2)) the publish names the pointers not written" "$(grep -q '^card — pointers not written: [0-9]* bytes over the cap$' "$OUT"; echo $?)"
    print_card_held "AC6 the ref is unchanged" "$([ "$(git -C "$O" rev-parse --verify -q "$REF")" = "$c1" ]; echo $?)"
    # KICK-dKeptSession-44 S22, AC20: the base kinds' records and one record of every typed kind the
    # memory-tree kit declares, read from its tree_lib; under the default cap the pointers publish, and the
    # records — line names base kinds alone. Staged against a reader keeping typed kinds, the row reds.
    tl=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file memory-tree tree_lib.py)
    write_card_records
    mapfile -t typed < <("$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import tree_lib; print("\n".join(tree_lib.TYPED_RECORD_KINDS))' "${tl%/*}" | tr -d '\r')
    base=$("$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import tree_lib as t
print("|".join(k for k in t.RECORD_KIND_TOKENS if k not in t.TYPED_RECORD_KINDS))' "${tl%/*}" | tr -d '\r')
    for k in "${typed[@]}"; do
      printf '**Serves:** %s TOOL-tFix-1\n\n# a %s record\n' "$k" "$k" > "$R/memory/builds/tFix/build/2026-01-03-build-TOOL-tFix-1-$k-1.md"
    done
    git -C "$R" add -A memory && ! git -C "$R" diff --cached --quiet && git -C "$R" commit -q -m "fixture: a record of every typed kind"
    run_card_engine "$R" --card --pointers --build tFix --session t1
    read_ref_card "$O" > "$S/card"
    read_card_section "$S/card" | sed -n 's/^records — //p' | sed 's/ · /\n/g' | awk '{ print $1 }' > "$S/kinds"
    print_card_held "AC20 beside a record of each of the ${#typed[@]} typed kinds the pointers publish, the records — line naming base kinds alone" \
      "$([ "${#typed[@]}" -gt 0 ] && ! grep -q 'pointers not written' "$OUT" && [ -s "$S/kinds" ] \
        && [ -n "$base" ] && ! grep -qvxE "$base" "$S/kinds"; echo $?)" ;;
  pointers-replay)
    # KICK-dKeptSession-13 AC7: a compacted session's replay in a second clone, after a publish carrying
    # K1, prints the section the lookup re-keyed from the build card.
    set_card_position key "$K1"; run_card_append
    git clone -q -b main "$O" "$S/clone2" 2>/dev/null && git -C "$S/clone2" config core.hooksPath "$S/hooks"
    run_card_engine "$S/clone2" --card --lookup --build tFix --session t2
    C2=$(unset GIT_DIR GIT_WORK_TREE; git -C "$S/clone2" rev-parse --show-toplevel)
    printf -v payload '{"session_id":"t2","cwd":"%s"}' "$C2"
    (cd "$S/clone2" && printf '%s' "$payload" | bash "$CHECK" --card --replay) > "$OUT" 2>&1
    print_card_held "AC7 the replay prints the ## pointers section the lookup re-keyed" \
      "$(read_card_section "$OUT" | grep -q "^item — $K1 · at " && read_card_section "$OUT" | grep -q '^records — '; echo $?)" ;;
  budget-open)
    # KICK-dKeptSession-26 AC1, AC4: the stub loop kit answering open 3/10 at the append, then two
    # `--card --boundary` runs, the stub moved to K2 and open 4/10 between them, so the second crosses and
    # publishes under every-item. Staged against a line placed outside the section or after another line,
    # the first row reds; against a boundary re-rendering the section with the earlier figure, the second.
    set_card_position key "$K1"; set_card_position budget "open 3/10"; run_card_append
    read_ref_card "$O" > "$S/card"
    print_card_held "AC1 the published card's line directly after item — reads budget — open 3/10" \
      "$([ "$(read_card_budget "$S/card")" = 'budget — open 3/10' ]; echo $?)"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    set_card_position key "$K2"; set_card_position budget "open 4/10"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    read_ref_card "$O" > "$S/card"
    print_card_held "AC4 the second boundary crosses to K2 and the ref's card reads budget — open 4/10 after item — K2" \
      "$(grep -qxF "boundary — $K1 → $K2" "$OUT" && read_card_section "$S/card" | grep -q "^item — $K2 · at " \
        && [ "$(read_card_budget "$S/card")" = 'budget — open 4/10' ]; echo $?)" ;;
  budget-spent|budget-unfrozen)
    # KICK-dKeptSession-26 AC1: the other two answers, printed as the stub prints them.
    case "$PLANT" in budget-spent) want='budget — spent' ;; *) want='budget — unfrozen 1/4' ;; esac
    set_card_position key "$K1"; set_card_position budget "${want#budget — }"; run_card_append
    read_ref_card "$O" > "$S/card"
    print_card_held "AC1 the published card's line directly after item — reads $want" \
      "$([ "$(read_card_budget "$S/card")" = "$want" ]; echo $?)" ;;
  budget-omitted)
    # KICK-dKeptSession-26 AC2: the session card as written passes `--card --check`; with its `budget —`
    # line cut, the failing case, the check exits 1 naming `budget —`.
    write_card_records; set_card_position key "$K1"; run_card_append
    run_card_engine "$R" --card --pointers --build tFix --session t1
    run_card_engine "$R" --card --check --session t1; rc=$?
    print_card_held "AC2 --card --check passes the session card as written, its line after item — reading budget — open 0/4" \
      "$([ "$rc" = 0 ] && [ "$(read_card_budget "$(read_card_copy "$R" t1)")" = 'budget — open 0/4' ]; echo $?)"
    grep -v '^budget — ' "$(read_card_copy "$R" t1)" > "$S/t1.cut" && write_card_view "$R" t1 < "$S/t1.cut"
    run_card_engine "$R" --card --check --session t1; rc=$?
    print_card_held "AC2 with its budget — line cut the check exits 1 naming budget —" "$([ "$rc" = 1 ] && grep -q "no 'budget —' line" "$OUT"; echo $?)" ;;
  budget-no-kit)
    # KICK-dKeptSession-26 AC3: the copied loop kit's budget.py taken out of the repository, so
    # `resolve_kit_file` answers nothing; the line is a skip, and a skip is a line the check passes.
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file loop budget.py); [ -n "$f" ] || { echo "card-store: no budget.py resolves in $R"; exit 2; }
    git -C "$R" rm -q -- "${f#"$R"/}" && git -C "$R" commit -q -m "fixture: no budget.py" || { echo "card-store: $f could not be taken out"; exit 2; }
    print_card_held "AC3 no budget.py resolves in the repository" "$([ -z "$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file loop budget.py)" ]; echo $?)"
    write_card_records; set_card_position key "$K1"; run_card_append
    run_card_engine "$R" --card --pointers --build tFix --session t1
    read_ref_card "$O" > "$S/card"
    print_card_held "AC3 the published card's line directly after item — reads budget — skipped: no loop kit" \
      "$([ "$(read_card_budget "$S/card")" = 'budget — skipped: no loop kit' ]; echo $?)"
    run_card_engine "$R" --card --check --session t1; rc=$?
    print_card_held "AC3 --card --check passes the session card carrying the skip" \
      "$([ "$rc" = 0 ] && read_card_section "$(read_card_copy "$R" t1)" | grep -qx 'budget — skipped: no loop kit'; echo $?)" ;;
  position-act)
    # KICK-dKeptSession-15 AC1: the stub engine answering act at item.build.unit-pass, a frontier row
    # naming item.design.unit-spec ahead of it, so a match not anchored on `next` misses.
    run_card_append; set_card_answer act item.build.unit-pass; run_card_replay
    print_card_held "AC1 act at item.build.unit-pass prints position — act · next item.build.unit-pass" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — act · next item.build.unit-pass'; echo $?)" ;;
  position-awaiting)
    # KICK-dKeptSession-15 AC1: a non-act answer names no item, its JSON's next filled or not; an
    # invalid-input JSON exiting 2 reads as the answer it prints.
    run_card_append; set_card_answer awaiting item.build.unit-pass; run_card_replay
    print_card_held "AC1 awaiting, its JSON naming a next item, prints position — awaiting · next none" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — awaiting · next none'; echo $?)"
    set_card_answer invalid-input "" 2; run_card_replay
    print_card_held "AC1 invalid-input, exit 2, prints position — invalid-input · next none" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — invalid-input · next none'; echo $?)" ;;
  position-disagrees)
    # KICK-dKeptSession-15 AC2, S4: the card's stored item — pointer at item.design.unit-spec, the stub
    # engine answering item.build.unit-pass; the line takes the engine's and the pointer stays as written.
    set_card_position key item.design.unit-spec@TOOL-tFix-1#aaaa0001; run_card_append
    set_card_answer act item.build.unit-pass; run_card_replay
    print_card_held "AC2 the replayed card's item — pointer names item.design.unit-spec" \
      "$(read_card_section "$OUT" | grep -q '^item — item\.design\.unit-spec@TOOL-tFix-1#aaaa0001 · at '; echo $?)"
    print_card_held "AC2 the position line names the engine's item.build.unit-pass" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — act · next item.build.unit-pass'; echo $?)" ;;
  position-skips)
    # KICK-dKeptSession-15 AC3: the session card as the fixture wrote it routes no build; then routed, the
    # copied loop kit's position.py moved aside, then the stub sleeping past a lowered bound, timed against
    # a control replay whose stub answers at once, as lookup-hung measures, CARD_NEXT_BOUND lowered too since
    # the replay's `next —` verb imports the same stub; then a usage line exiting 2.
    run_card_replay
    print_card_held "AC3 an unrouted card prints position — skipped: the card routes no build, and the card" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — skipped: the card routes no build' && grep -q '^orientation — t1 · ' "$OUT" && grep -q '^READY — none yet' "$OUT"; echo $?)"
    run_card_append; set_card_answer act item.build.unit-pass
    f=$(ROOT="$R" MC_DIR="$HERE" resolve_kit_file loop position.py); [ -n "$f" ] || { echo "card-store: no position.py resolves in $R"; exit 2; }
    t=$(mktemp "$S/position.XXXXXXXX") && cp -p "$f" "$t" && rm -f "$f" || { echo "card-store: $f could not be moved aside"; exit 2; }
    run_card_replay
    print_card_held "AC3 no position.py resolving prints position — skipped: no loop kit, and the card" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — skipped: no loop kit' && grep -q '^READY — tFix' "$OUT"; echo $?)"
    cp -p "$t" "$f" || { echo "card-store: $f could not be restored"; exit 2; }
    t0=$EPOCHSECONDS; run_card_replay; t1=$EPOCHSECONDS
    set_card_position delay 30
    t2=$EPOCHSECONDS; CARD_POSITION_BOUND=2 CARD_NEXT_BOUND=2 run_card_replay; t3=$EPOCHSECONDS
    set_card_position delay 0
    print_card_held "AC3 a stub past CARD_POSITION_BOUND=2 prints did not answer within 2s, and the card" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — skipped: position.py did not answer within 2s' && grep -q '^READY — tFix' "$OUT"; echo $?)"
    print_card_held "AC3 the slow replay took $((t3 - t2 - t1 + t0))s over the control, within the bound plus 5s" "$([ $((t3 - t2 - t1 + t0)) -le 7 ]; echo $?)"
    set_card_position json "usage: position.py [-h] [--json | --next-line] [slug]"; set_card_position rc 2; run_card_replay
    print_card_held "AC3 a usage line exiting 2 prints the unreadable skip, never invalid-input" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'position — skipped: position.py printed no answer this replay reads' && ! grep -q '^position — invalid-input' "$OUT"; echo $?)" ;;
  lead-compact|lead-resume)
    # KICK-dKeptSession-15 AC4, AC5: the payload's source compact, then resume, the position answered by
    # the stub; after a compaction the notice follows the position line, in I10's slot before now —.
    run_card_append; set_card_answer act item.build.unit-pass; run_card_replay "${PLANT#lead-}"
    lead="lead — the compaction summary is a lead, never a source: check it against the position above and the card's pointers"
    if [ "$PLANT" = lead-compact ]; then
      print_card_held "AC4 source compact: the lead — notice directly follows the position line" \
        "$(tr -d '\r' < "$OUT" | grep -A1 -x 'position — act · next item.build.unit-pass' | tail -n 1 | grep -qxF "$lead"; echo $?)"
      at=$(tr -d '\r' < "$OUT" | awk '/^partial — / && !p { p = NR } /^position — / && !o { o = NR } /^lead — / && !l { l = NR }
        /^now — / && !n { n = NR } END { print p + 0, o + 0, l + 0, n + 0 }')
      read -r l1 l2 l3 l4 <<<"$at"
      print_card_held "AC5 partial, position, lead and now at lines $at, increasing" "$([ "$l1" -gt 0 ] && [ "$l1" -lt "$l2" ] && [ "$l2" -lt "$l3" ] && [ "$l3" -lt "$l4" ]; echo $?)"
    else
      print_card_held "AC4 source resume: the position line prints and no lead — line does" \
        "$(tr -d '\r' < "$OUT" | grep -qx 'position — act · next item.build.unit-pass' && ! grep -q '^lead — ' "$OUT"; echo $?)"
    fi ;;
  fill-fresh-past|fill-under|fill-compact)
    # KICK-dKeptSession-14 AC3, AC4, AC5: the session card's first boundary, crossing none → K1, with a
    # transcript named by --transcript and the stub runlog kit answering the planted share. Staged against
    # a crossing past the threshold that prints nothing, fill-fresh-past reds; against a line printed under
    # the threshold or away from a crossing, fill-under; against compact-with-card measuring or reading
    # the threshold, fill-compact.
    run_card_append; set_card_position key "$K1"
    tx="$S/transcript.jsonl"; : > "$tx"
    case "$PLANT" in
      fill-fresh-past) set_card_position fill 72% ;;
      fill-under) set_card_position fill 41% ;;
      fill-compact) set_card_position fill 72%; set_card_policy context.on-full compact-with-card ;;
    esac
    : > "$CARD_STUB_POLICY.log"
    run_card_engine "$R" --card --boundary --build tFix --session t1 --transcript "$tx"
    crossed=$(grep -qxF "boundary — none → $K1" "$OUT"; echo $?)
    case "$PLANT" in
      fill-fresh-past)
        print_card_held "AC3 a crossing at 72% under fresh-at-boundary and 60% prints the fresh-now line" \
          "$([ "$crossed" = 0 ] && tr -d '\r' < "$OUT" | grep -qxF 'context — 72% of window · past 60% · fresh now, at this item boundary (context.on-full: fresh-at-boundary)'; echo $?)" ;;
      fill-under)
        print_card_held "AC4 a crossing at 41% prints no context — line" "$([ "$crossed" = 0 ] && ! grep -q '^context — ' "$OUT"; echo $?)"
        set_card_position fill 72%
        run_card_engine "$R" --card --boundary --build tFix --session t1 --transcript "$tx"
        print_card_held "AC4 no crossing at 72% prints no context — line" \
          "$(grep -qxF "boundary — none crossed · item $K1" "$OUT" && ! grep -q '^context — ' "$OUT"; echo $?)" ;;
      fill-compact)
        print_card_held "AC5 compact-with-card: the crossing at 72% prints no context — line" "$([ "$crossed" = 0 ] && ! grep -q '^context — ' "$OUT"; echo $?)"
        print_card_held "AC5 the stub policy kit's log shows context.on-full read and context.threshold never" \
          "$(tr -d '\r' < "$CARD_STUB_POLICY.log" | grep -qx 'context.on-full' && ! tr -d '\r' < "$CARD_STUB_POLICY.log" | grep -qx 'context.threshold'; echo $?)" ;;
    esac ;;
  fill-replay)
    # KICK-dKeptSession-14 AC6: a compaction replayed with the payload's transcript_path, the stub engine
    # answering act and the stub runlog kit 72%; the line stands after position — and before now —, then
    # reads compact-with-card's own line, and under the threshold S4's `under` line. Staged against the
    # line printed after now —, or not at all, the first row reds.
    run_card_append; set_card_answer act item.build.unit-pass; set_card_position fill 72%
    tx="$S/transcript.jsonl"; : > "$tx"
    run_card_replay compact "$tx"
    want='context — 72% of window · past 60% · fresh at next item boundary (context.on-full: fresh-at-boundary)'
    at=$(tr -d '\r' < "$OUT" | awk -v w="$want" '/^position — / && !o { o = NR } $0 == w && !c { c = NR } /^now — / && !n { n = NR }
      END { print o + 0, c + 0, n + 0 }')
    read -r l1 l2 l3 <<<"$at"
    print_card_held "AC6 fresh-at-boundary at 72%: position, context and now at lines $at, increasing" \
      "$([ "$l1" -gt 0 ] && [ "$l1" -lt "$l2" ] && [ "$l2" -lt "$l3" ]; echo $?)"
    set_card_policy context.on-full compact-with-card; run_card_replay compact "$tx"
    print_card_held "AC6 compact-with-card at 72% reads context — 72% of window (context.on-full: compact-with-card)" \
      "$(tr -d '\r' < "$OUT" | grep -qxF 'context — 72% of window (context.on-full: compact-with-card)'; echo $?)"
    set_card_policy context.on-full fresh-at-boundary; set_card_position fill 41%; run_card_replay compact "$tx"
    print_card_held "S4 fresh-at-boundary at 41% reads context — 41% of window · under 60%" \
      "$(tr -d '\r' < "$OUT" | grep -qxF 'context — 41% of window · under 60%'; echo $?)" ;;
  fill-slow)
    # KICK-dKeptSession-14 AC10: the stub runlog kit sleeping past a lowered CARD_CONTEXT_BOUND, timed
    # against a control replay whose stub answers at once, as position-skips times its bound.
    run_card_append; set_card_answer act item.build.unit-pass; set_card_position fill 72%
    tx="$S/transcript.jsonl"; : > "$tx"
    t0=$EPOCHSECONDS; run_card_replay "" "$tx"; t1=$EPOCHSECONDS
    set_card_position fill-delay 30
    t2=$EPOCHSECONDS; CARD_CONTEXT_BOUND=2 run_card_replay "" "$tx"; t3=$EPOCHSECONDS
    set_card_position fill-delay 0
    print_card_held "AC10 a stub past CARD_CONTEXT_BOUND=2 prints did not answer within 2s, and the replay still ends with its now — and next — lines" \
      "$(tr -d '\r' < "$OUT" | grep -qx 'context — skipped: runlog.py did not answer within 2s' && [ "$(tr -d '\r' < "$OUT" | tail -n 2 | cut -d' ' -f1 | tr '\n' ' ')" = 'now next ' ]; echo $?)"
    print_card_held "AC10 the slow replay took $((t3 - t2 - t1 + t0))s over the control, within the bound plus 5s" "$([ $((t3 - t2 - t1 + t0)) -le 7 ]; echo $?)" ;;
  mail-open|mail-none|mail-off)
    # KICK-dKeptSession-5 AC8: fYard's question to build:tFix on the remote; mail-none adds tFix's ack of it,
    # mail-off turns RUN_CLAIMS off in the repository's conf. Staged against a pointers writer omitting the
    # `mail —` line, or reading the mailbox without --open, the row reds.
    write_card_mail refs/gov/mail/fYard/z/s-other fYard a1b2c3d4e5f6 build:tFix question none
    [ "$PLANT" != mail-none ] || write_card_mail refs/gov/mail/tFix/z/s-fx tFix 0f1e2d3c4b5a build:fYard ack a1b2c3d4e5f6
    if [ "$PLANT" = mail-off ]; then
      sed -i 's/^RUN_CLAIMS="on"$/RUN_CLAIMS="off"/' "$R/.unattended.conf" && git -C "$R" commit -q -am "fixture: RUN_CLAIMS off" \
        || { echo "card-store: RUN_CLAIMS could not be turned off in $R"; exit 2; }
    fi
    case "$PLANT" in mail-open) want='mail — a1b2c3d4e5f6' ;; mail-none) want='mail — none' ;; *) want='mail — skipped: RUN_CLAIMS is off' ;; esac
    set_card_position key "$K1"; run_card_append
    run_card_engine "$R" --card --pointers --build tFix --session t1
    print_card_held "AC8 the session card's pointers section carries $want" \
      "$(read_card_section "$(read_card_copy "$R" t1)" | grep -qxF "$want"; echo $?)" ;;
  mail-boundary)
    # KICK-dKeptSession-10 AC2: the card moved to K1 by a first crossing, then the stub engine answering K2
    # and its planted `mail` line; then the key held, no crossing; then a crossing back to K1 with the
    # stub's `mail-delay` past a lowered CARD_CLAIMS_BOUND. Staged against the step run with no crossing,
    # the second row reds; against a crossing that reads no mail, the first.
    run_card_append; set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    mail='interrupt — mailbox · m1 question from fYard'
    set_card_position key "$K2"; set_card_position mail "$mail"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    at=$(tr -d '\r' < "$OUT" | awk -v b="boundary — $K1 → $K2" -v m="$mail" '$0 == b && !x { x = NR } $0 == m && !y { y = NR }
      END { print x + 0, y + 0 }')
    read -r l1 l2 <<<"$at"
    print_card_held "AC2 a crossing prints boundary — K1 → K2 and then the planted mailbox line, at lines $at" \
      "$([ "$l1" -gt 0 ] && [ "$l1" -lt "$l2" ]; echo $?)"
    n=$(grep -c -- '--mail-interrupts' "$CARD_STUB_POSITION.log" 2>/dev/null)
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC2 no crossing prints no mailbox line and the stub's log gains no --mail-interrupts row" \
      "$(grep -qxF "boundary — none crossed · item $K2" "$OUT" && ! grep -q '^interrupt — mailbox' "$OUT" \
        && [ "$(grep -c -- '--mail-interrupts' "$CARD_STUB_POSITION.log" 2>/dev/null)" = "$n" ]; echo $?)"
    set_card_position key "$K1"; set_card_position mail-delay 5
    CARD_CLAIMS_BOUND=2 run_card_engine "$R" --card --boundary --build tFix --session t1
    set_card_position mail-delay 0
    print_card_held "AC2 a crossing past CARD_CLAIMS_BOUND=2 prints the read passed its 2s bound" \
      "$(grep -qxF "boundary — $K2 → $K1" "$OUT" && tr -d '\r' < "$OUT" | grep -qxF 'interrupt — mailbox · unarmed · the read passed its 2s bound'; echo $?)" ;;
  mail-notice-boundary)
    # KICK-dKeptSession-21 AC3: the card moved to K1 by a first crossing, then fYard's question to build:tFix
    # set on the bare remote and a crossing to K2, the stub engine answering its planted `mail` line; the
    # copied driver's `--mail notice` reads `mailbox.notice` as its default, since the stub policy kit
    # refuses an unplanted key. Then the key held, no crossing; then `mailbox.notice` planted `off` and a
    # crossing back to K1. Staged against the step left out of the boundary verb, the first row reds;
    # against unit 10's read fetching after a fetched notice, the second.
    run_card_append; set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    write_card_mail refs/gov/mail/fYard/z/s-other fYard a1b2c3d4e5f6 build:tFix question none
    mail='interrupt — mailbox · a1b2c3d4e5f6 question from fYard'
    set_card_position key "$K2"; set_card_position mail "$mail"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    at=$(tr -d '\r' < "$OUT" | awk -v n="notice — mail — 1 unread for tFix · a1b2c3d4e5f6 · fetched · item $K2" -v m="$mail" \
      '$0 == n && !x { x = NR } $0 == m && !y { y = NR } END { print x + 0, y + 0 }')
    read -r l1 l2 <<<"$at"
    print_card_held "AC3 a crossing prints the fetched notice naming the id, then the mailbox line, at lines $at" \
      "$([ "$l1" -gt 0 ] && [ "$l1" -lt "$l2" ]; echo $?)"
    print_card_held "AC3 after a fetched notice the stub's log records --mail-interrupts --local" \
      "$([ "$(tail -n 1 "$CARD_STUB_POSITION.log" 2>/dev/null | tr -d '\r')" = 'tFix --mail-interrupts --local' ]; echo $?)"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC3 no crossing prints no notice — line" \
      "$(grep -qxF "boundary — none crossed · item $K2" "$OUT" && ! grep -q '^notice — ' "$OUT"; echo $?)"
    set_card_policy mailbox.notice off; set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC3 under mailbox.notice off a crossing prints no notice — line and the read fetches itself" \
      "$(grep -qxF "boundary — $K2 → $K1" "$OUT" && ! grep -q '^notice — ' "$OUT" \
        && [ "$(tail -n 1 "$CARD_STUB_POSITION.log" 2>/dev/null | tr -d '\r')" = 'tFix --mail-interrupts' ]; echo $?)" ;;
  tail-replay)
    # KICK-aKeptRoute-1 AC4: three replays over ONE card routing two units, the published card routing
    # one: with the view key fresh, then moved by a new untracked file, then moved by a commit. Staged
    # against a replay whose lookup writes the published tail, each reds on a route of one unit.
    write_card_kept
    run_card_replay
    print_card_held "AC4 fresh: the replay keeps the authored tail, its route of two units, and the card file agrees" "$(check_card_kept; echo $?)"
    : > "$R/untracked.txt"
    run_card_replay
    print_card_held "AC4 untracked: the replay after a new untracked file keeps it too, and the now — line reads keys view re-derived" \
      "$(check_card_kept && tr -d '\r' < "$OUT" | grep -q '^now — .* · keys view re-derived · '; echo $?)"
    git -C "$R" commit -q --allow-empty -m "fixture: a later base"
    run_card_replay
    print_card_held "AC4 commit: the replay after a commit keeps the authored tail, and the card file agrees" "$(check_card_kept; echo $?)" ;;
  tail-lookup)
    # AC5: the lookup over the same card, then a second session's, whose fresh card reads the sentinel and
    # so adopts the published tail. Staged against a lookup re-keying the published tail the first row
    # reds; against a lookup adopting nothing over a stored card, the second, on a card with no route.
    write_card_kept
    run_card_engine "$R" --card --lookup --build tFix --session t1
    print_card_held "AC5 oriented: the lookup keeps the authored tail, the card file agrees, and the card — line says the published tail was not adopted" \
      "$(check_card_kept && tr -d '\r' < "$OUT" | grep -q "^card — tFix · .* · published tail not adopted: this session's card holds a real READY line\$"; echo $?)"
    run_card_engine "$R" --card --write --session t2
    run_card_engine "$R" --card --lookup --build tFix --session t2
    print_card_held "AC5 sentinel: a card reading the sentinel adopts the published tail, its route of one unit" \
      "$([ "$(measure_card_units "$(read_card_copy "$R" t2)")" = 1 ] && tail -n 1 "$(read_card_copy "$R" t2)" | grep -q '^READY — tFix' \
        && ! grep -q 'published tail not adopted' "$OUT"; echo $?)" ;;
  tail-pointers)
    # AC7, AC6: five writers over ONE card, in this order. A commit, the stub crossing none → K1 and the
    # boundary verb; the pointers written by hand; a follow, which writes the build card and never the
    # session's; a write over a tail holding one READY line, which keeps it under a fresh header; and a
    # write over a tail planted with a second READY line, which writes the sentinel alone, the repair the
    # append's shape refusal names. Staged against a pointer write altering a line outside its section the
    # first two rows red; against a follow writing the session card, the third; against a write resetting
    # every tail, the fourth; against one keeping every tail, the fifth.
    write_card_kept
    git -C "$R" commit -q --allow-empty -m "fixture: a later base"; set_card_position key "$K1"
    run_card_engine "$R" --card --boundary --build tFix --session t1
    print_card_held "AC7 boundary: it keeps the authored tail, the card file agrees, and the item — line names the planted key" \
      "$(check_card_kept && read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $K1 · at "; echo $?)"
    run_card_engine "$R" --card --pointers --build tFix --session t1
    print_card_held "AC7 pointers verb: --card --pointers --session keeps the authored tail, and the card file agrees" \
      "$(check_card_kept && read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $K1 · at "; echo $?)"
    cp "$(read_card_copy "$R" t1)" "$S/before"
    run_card_engine "$R" --card --follow --build tFix --to designing
    print_card_held "AC7 follow: it leaves the stored card byte-identical" \
      "$(read_ref_card "$O" | head -n 1 | grep -q '^card — tFix · step designing ·' && cmp -s "$S/before" "$(read_card_copy "$R" t1)"; echo $?)"
    run_card_engine "$R" --card --write --session t1
    print_card_held "AC6 write: --card --write keeps the authored tail under a header naming --card --write" \
      "$(check_card_kept && head -n 1 "$(read_card_copy "$R" t1)" | tr -d '\r' | grep -q ' · by manifest-check\.sh --card --write$'; echo $?)"
    { cat "$(read_card_copy "$R" t1)"; printf 'READY — a second line\n'; } > "$S/t1.cut" && write_card_view "$R" t1 < "$S/t1.cut"
    run_card_engine "$R" --card --write --session t1
    print_card_held "AC6 write, planted: over a tail holding two READY lines the write leaves the sentinel alone" \
      "$([ "$(read_card_tail "$(read_card_copy "$R" t1)")" = 'READY — none yet' ]; echo $?)" ;;
  tail-race)
    # AC8: the card routing one unit, under `card.pointers at-transitions`, so a crossing writes the
    # session card's section and publishes no build card. THE STAGED ROUND, the proof: the stub crosses
    # none → K1 and its budget sleeps 3 s inside the boundary's pointer derivation; once the stub logs
    # `budget`, a route of two units is appended, and the boundary's write lands after it. Then 4 UNSTAGED
    # ROUNDS, PINNED 2026-12-02, a smoke over it: a HEAD move, a boundary crossing to the other key in the
    # background, and 0.7 s later an append whose route flips between one unit and two. Staged against a
    # boundary writing the tail it read before the append, the staged row reds on a route of one unit.
    # WHAT THIS DOES NOT CHECK: that no interleaving loses a write. The staged round proves one, an append
    # inside the pointer derivation; the unstaged rounds overlap the two writers wherever the node's
    # scheduling puts them, a round whose writes never met still holds, and all 4 passing proves nothing
    # the staged round did not. No round overlaps an append with the build card's publish.
    run_card_append && write_card_records || { echo "card-store: the card for the race could not be built"; exit 2; }
    set_card_policy card.pointers at-transitions
    set_card_position key "$K1"; set_card_position budget-delay 3; : > "$CARD_STUB_POSITION.log"
    (cd "$R" && bash "$CHECK" --card --boundary --build tFix --session t1 </dev/null) > "$S/boundary.out" 2>&1 &
    bp=$!; opened=1; t0=$EPOCHSECONDS
    while [ $((EPOCHSECONDS - t0)) -lt 20 ]; do
      if grep -qx budget "$CARD_STUB_POSITION.log" 2>/dev/null; then opened=0; break; fi
      sleep 0.2
    done
    run_card_route TOOL-tFix-1 TOOL-tFix-2; rc=$?
    wait "$bp"; set_card_position budget-delay ""
    print_card_held "AC8 staged: an append inside the boundary's pointer derivation is kept, the route naming both units and item — $K1" \
      "$([ "$opened" = 0 ] && [ "$rc" = 0 ] && [ "$(measure_card_units "$(read_card_copy "$R" t1)")" = 2 ] && read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $K1 · at "; echo $?)"
    lost=""; want=2; key=$K1
    for round in 1 2 3 4; do
      git -C "$R" commit -q --allow-empty -m "fixture: round $round"
      if [ "$key" = "$K1" ]; then key=$K2; else key=$K1; fi
      set_card_position key "$key"; want=$((3 - want))
      (cd "$R" && bash "$CHECK" --card --boundary --build tFix --session t1 </dev/null) > "$S/boundary.out" 2>&1 &
      bp=$!; sleep 0.7
      if [ "$want" = 2 ]; then run_card_route TOOL-tFix-1 TOOL-tFix-2; else run_card_route TOOL-tFix-1; fi; rc=$?
      wait "$bp"
      { [ "$rc" = 0 ] && [ "$(measure_card_units "$(read_card_copy "$R" t1)")" = "$want" ] && read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $key · at "; } \
        || lost="$lost $round"
    done
    print_card_held "AC8 unstaged: 4 rounds of a boundary and an append 0.7 s later kept both writes (lost:${lost:- none})" "$([ -z "$lost" ]; echo $?)" ;;
  tail-lock)
    # AC10: a lock no process holds a pid in, its deadline ten minutes off, so it reads live; the append
    # waits CARD_LOCK_WAIT=1 and refuses. Staged against an append writing past a live lock, the row reds.
    # AC11: then a lock whose `pid.door` names a process that has ended, its deadline ten minutes off; the
    # seam's staleness rule breaks it at once. Staged against a door recording no process, the row reds.
    write_card_kept; cp "$(read_card_copy "$R" t1)" "$S/before"
    lk="$R/.git/orientation/t1.lock"
    mkdir "$lk" && printf 'another-writer\n' > "$lk/owner" && printf '%s\n' "$((EPOCHSECONDS + 600))" > "$lk/until" \
      || { echo "card-store: no lock could be planted at $lk"; exit 2; }
    CARD_LOCK_WAIT=1 run_card_route TOOL-tFix-1; rc=$?
    print_card_held "AC10 held: under a live lock the append exits 2, nothing was appended, the card byte-identical" \
      "$([ "$rc" = 2 ] && grep -q 'nothing was appended' "$OUT" && cmp -s "$S/before" "$(read_card_copy "$R" t1)" && [ -d "$lk" ]; echo $?)"
    rm -rf "$lk"; sleep 0 & dead=$!; wait "$dead"
    mkdir "$lk" && printf 'a-dead-writer\n' > "$lk/owner" && printf '%s\n' "$((EPOCHSECONDS + 600))" > "$lk/until" \
      && printf '%s - %s:%s \n' "$dead" "${HOSTNAME:-}" "${OSTYPE:-}" > "$lk/pid.door" \
      || { echo "card-store: no lock could be planted at $lk"; exit 2; }
    run_card_route TOOL-tFix-1; rc=$?
    # The health log is the journal's `health` producer, read through the runtime kit's read verb
    # (TOOL-dWellOiledMachine-34 §8 F6), never at its old home.
    jr=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file runtime journal.py)
    print_card_held "AC11 dead: a lock left by an ended process is broken: the append exits 0, its route written, and the health producer holds card-lock-broken" \
      "$([ "$rc" = 0 ] && [ "$(measure_card_units "$(read_card_copy "$R" t1)")" = 1 ] && [ -n "$jr" ] \
        && [ -n "$(cd "$R" && "$PY" "$jr" read --producer health --class card-lock-broken 2>/dev/null)" ] && [ ! -d "$lk" ]; echo $?)" ;;
  rebind-door)
    # KICK-dReboundCard-5 AC12: the rebind's door, which re-reads the card under the lock, refuses a card a
    # writer changed since the pre-check. Two rounds over the appended card: a live lock planted as
    # tail-lock's, so the door waits; the rebind started in the background under CARD_LOCK_WAIT=60, PINNED
    # by this plant, with a git shim first on PATH logging each call; the rendezvous is the first logged
    # call ending ` status --porcelain`, derive_head_state's, after the pre-check's last read of the card,
    # polled for 20 s, PINNED by this plant, MISSED when it never comes. Then the card is rewritten, round
    # one dropping the READY line's base field (the door's `shape ready`) and round two resetting it to
    # READY — none yet (its `shape 1`), the lock removed, and the rebind waited for. Staged against the
    # door's `shape ready` case deleted, round one reds on `cannot write`.
    # WHAT THIS DOES NOT CHECK: a writer landing between the rendezvous and the door's own read other than
    # this plant's, or a door that never waits, which tail-lock's rows cover.
    run_card_append || { echo "card-store: the card for the rebind could not be appended"; sed 's/^/    /' "$OUT"; exit 2; }
    cp "$(read_card_copy "$R" t1)" "$S/door.card"; lk="$R/.git/orientation/t1.lock"; gs="$S/gshim"; mkdir -p "$gs"
    printf '#!/bin/sh\necho "$*" >> "%s"\nexec "%s" "$@"\n' "$gs/git.log" "$(command -v git)" > "$gs/git"; chmod +x "$gs/git"
    for round in ready 1; do
      write_card_view "$R" t1 < "$S/door.card"; : > "$gs/git.log"
      mkdir "$lk" && printf 'another-writer\n' > "$lk/owner" && printf '%s\n' "$((EPOCHSECONDS + 600))" > "$lk/until" \
        || { echo "card-store: no lock could be planted at $lk"; exit 2; }
      (cd "$R" && PATH="$(render_path_entry "$gs"):$PATH" CARD_LOCK_WAIT=60 bash "$CHECK" --card --rebind --session t1 </dev/null) > "$OUT" 2>&1 &
      bp=$!; opened=1; t0=$EPOCHSECONDS
      while [ $((EPOCHSECONDS - t0)) -lt 20 ]; do
        if grep -q ' status --porcelain$' "$gs/git.log" 2>/dev/null; then opened=0; break; fi
        sleep 0.2
      done
      if [ "$round" = ready ]; then sed '/^READY — /s/ · base [0-9a-f]*//' "$S/door.card" > "$S/door.planted"
        want="carries no '<branch> · base <sha>' pair"
      else sed 's/^READY — .*/READY — none yet/' "$S/door.card" > "$S/door.planted"; want="reads READY — none yet again"; fi
      write_card_view "$R" t1 < "$S/door.planted"; rm -rf "$lk"; wait "$bp"; rc=$?
      print_card_held "AC12 shape $round: a card rewritten after the pre-check is refused by the door, exit 2, the card byte-identical" \
        "$([ "$opened" = 0 ] && [ "$rc" = 2 ] && grep -qF -- "$want" "$OUT" && cmp -s "$S/door.planted" "$(read_card_copy "$R" t1)"; echo $?)"
    done ;;
  incident)
    # KICK-aKeptRoute-3 AC1, AC2: TOOL-aTetheredBrood-51's sequence, once, over the real card engine and
    # the real scratch-guard.js. The kickoff routes one unit and publishes; a second unit is rostered and
    # the first closed; then THE ONE route-only append, step 3, naming both. From there on only the second
    # unit is buildable, so a writer that swaps the route for the published one unit is refused by the
    # write gate. Each later step moves the tree as the incident did, runs the card writer the session met
    # there, and asks the hook. Staged against a replay or a lookup adopting the published tail, the second
    # and third rows red at step 6; against a commit refusal with no list, the first. The steps are an
    # if chain, never a case: AC2 reads this plant to the first line that ends a case arm.
    # WHAT THIS DOES NOT CHECK: the spawn guard; a second session; the build index generator, whose
    # re-render step 9 stands in for with a tracked file under the build's folder left modified; the policy
    # kit's own file, absent here, so actions.free reads its default; a role index, absent here too, so
    # the role arm admits the main loop's write.
    command -v node >/dev/null 2>&1 || { echo "card-store: no node on PATH, so the hook cannot run"; exit 2; }
    HOOK=$(ROOT="$GOVROOT" MC_DIR="$HERE" resolve_kit_file hooks scratch-guard.js)
    [ -n "$HOOK" ] && [ -f "$HOOK" ] || { echo "card-store: no hooks kit scratch-guard.js resolves over $GOVROOT"; exit 2; }
    CF="$R/.claude/orientation-card.md"; refused=0; lost=0; : > "$S/trace"
    # Step 1: the routed path, and the kickoff's READY append, which publishes a route of one unit.
    printf 'ROUTED_PATHS="src/"\n' >> "$R/.memory-tree.conf"; mkdir -p "$R/src"; printf 'a\n' > "$R/src/a.txt"
    git -C "$R" add .memory-tree.conf src/a.txt && git -C "$R" commit -q -m "fixture: the routed path" && run_card_append \
      || { echo "card-store: the kickoff over the routed path could not be built"; sed 's/^/    /' "$OUT"; exit 2; }
    # Step 2: the second unit rostered and the first closed, in one commit.
    sed -i 's/INPROGRESS/CLOSED/' "$R/$SPEC"; write_card_records \
      || { echo "card-store: the second unit could not be rostered"; exit 2; }
    for step in 3 4 5 6 7 8 9 10; do
      rc=0
      if [ "$step" = 3 ]; then run_card_route TOOL-tFix-1 TOOL-tFix-2
      elif [ "$step" = 4 ]; then
        run_card_engine "$R" --card --boundary --build tFix --session t1
        run_card_hook Bash 'git commit -m x'; rc=$?
        print_card_held "the commit at item none is refused once, listing item and its command" \
          "$([ "$rc" = 2 ] && grep -q '^Card preconditions' "$OUT" && grep '^  item — ' "$OUT" | grep -qF -- '--card --boundary --build tFix' \
            && ! grep -q '^  route — ' "$OUT"; echo $?)"
        rc=0
      elif [ "$step" = 5 ]; then
        set_card_position key "$K1"; run_card_engine "$R" --card --pointers --build tFix --session t1
        read_card_section "$(read_card_copy "$R" t1)" | grep -q "^item — $K1 · at " || { refused=1; echo "step 5: the item — line does not name $K1" >> "$S/trace"; }
      elif [ "$step" = 6 ]; then : > "$R/src/new.txt"; run_card_replay; run_card_hook Write "$RT/src/b.txt"; rc=$?
      elif [ "$step" = 7 ]; then printf 'b\n' >> "$R/src/a.txt"; run_card_replay; run_card_hook Edit "$RT/src/a.txt"; rc=$?
      elif [ "$step" = 8 ]; then
        git -C "$R" add src/new.txt; run_card_engine "$R" --card --lookup --build tFix --session t1; run_card_hook Write "$RT/src/b.txt"; rc=$?
      elif [ "$step" = 9 ]; then printf 'a re-rendered line\n' >> "$R/$BRIEF"; run_card_replay; run_card_hook Write "$RT/src/b.txt"; rc=$?
      else
        run_card_hook Bash 'git commit -m x'; rc=$?
        [ "$rc" = 0 ] || { refused=1; { echo "step 10: the hook over the commit exited $rc"; cat "$OUT"; } >> "$S/trace"; }
        git -C "$R" commit -q -m x; run_card_engine "$R" --card --boundary --build tFix --session t1
        run_card_replay; run_card_hook Write "$RT/src/b.txt"; rc=$?
      fi
      [ "$rc" = 0 ] || { refused=1; { echo "step $step: the hook exited $rc"; cat "$OUT"; } >> "$S/trace"; }
      n="$(measure_card_units "$(read_card_copy "$R" t1)") $(measure_card_units "$CF")"
      [ "$step" = 4 ] || [ "$n" = "2 2" ] || { lost=1; echo "step $step: the stored card and the card file route $n unit(s)" >> "$S/trace"; }
    done
    cp "$S/trace" "$OUT"
    print_card_held "every later hook call is admitted" "$refused"
    print_card_held "the stored card and the card file route two units after every step" "$lost" ;;
esac
exit "$MISSED"
