#!/usr/bin/env bash
# fixture-kits.sh — the files a suite's throwaway tree needs beside a copy of this kit. TOOL-dRedeemedHarness-1.
#
#   . <this kit>/fixture-kits.sh; seed_fixture_kits <kit dir in the fixture> [--whole] <home>...
#   bash <this kit>/fixture-kits.sh <kit dir in the fixture> [--whole] <home>...   # the same, for a caller in Python
#
# Exit 0 seeded; 1 with one `FAIL fixture-kits:` line on stderr, naming the home and the cause.
#
# The driver and its library load modules of the sibling kits and one of their own, and a suite that typed
# those files by hand refused every legal slug once a load moved. So the files of a <home>, a sibling kit, are
# DERIVED: `derive_kit_files` performs a real read of the kit and prints what that read loaded and opened.
# Each lands at <the kit dir's parent>/<home>, where `resolve_kit_dir` probes, and the copy answers the same
# read before the call returns. The driver and the library stay the caller's to copy, because several callers
# write a mutated one. `--whole` copies every tracked file of a home but its suites.
#
# `measure_leg_cost`, for a caller that sources this file, is what the two history legs' suites count a leg with.
#
# WHAT IT DOES NOT CHECK: a file the driver loads that the home's read does not, which shows as the arm's own
# red. And the closure is the point of the short list: it leaves `gov_record.py`, `build_records.py` and
# `gen_build_index.py` out, since the driver looks for each and behaves differently where it finds one.

case "${BASH_SOURCE[0]}" in */*) _FXK_HERE=${BASH_SOURCE[0]%/*} ;; *) _FXK_HERE=. ;; esac
_FXK_HERE="$(CDPATH= cd -- "$_FXK_HERE" && pwd)"
_FXK_PY=""
declare -A _FXK_SRC=() _FXK_LIST=()   # a home's installed directory and its files, kept once a copy answered

# One failure, one line, on stderr: `mkfixture` prints its root on stdout. -> 1
print_fixture_refusal() { # home · cause
  printf 'FAIL fixture-kits: %s: %s\n' "$1" "${2%%$'\n'*}" >&2
  return 1
}

# The files a real read of one kit uses: its modules the process loaded and its data files the read opened.
# The read is the whole of what this knows about a home, so a module the kit gains needs no edit here.
derive_kit_files() { # python · kit dir · home -> the files, one per line; or 1 with the FAIL line
  local out
  if ! out=$("$1" -I -B -c '
import os, sys
kit, home = os.path.realpath(sys.argv[1]), sys.argv[2]
seen = set()
def add_kit_file(path):
    real = os.path.realpath(path)   # by prefix, never relpath, which raises where the two sit on two drives
    if os.path.normcase(real).startswith(os.path.normcase(kit + os.sep)) and "__pycache__" not in real and os.path.isfile(real):
        seen.add(real[len(kit) + 1:].replace(os.sep, "/"))
def note_open(event, args):
    if event == "open" and isinstance(args[0], str):
        add_kit_file(args[0])
sys.addaudithook(note_open)
sys.path.insert(0, kit)
sys.stdout = sys.stderr   # what the read says is not the list
try:
    if home == "memory-tree":
        import id_grammar
        id_grammar.derive_slug_grammar()
        import design_lib, legacy_ledger
    elif home == "policy":
        import policy
        bad = policy.validate("")
        if bad:
            raise ValueError("policy.validate reports %s" % bad[0].why)
        policy.read_kit_presets()
    elif home == "loop":
        import loop_lib, review_bounds
        loop_lib.read_definition(kit)
        loop_lib.read_actor_rows(kit)
    else:
        raise ValueError("no read of this home is declared")
except (Exception, SystemExit) as e:
    sys.__stdout__.write("%s: %s" % (type(e).__name__, " ".join(str(e).split())))
    sys.exit(1)
for mod in list(sys.modules.values()):
    if getattr(mod, "__file__", None):
        add_kit_file(mod.__file__)
sys.__stdout__.write("\n".join(sorted(seen)))' "$2" "$3" 2>/dev/null); then
    print_fixture_refusal "$3" "the read of $2 did not answer: ${out:-$1 did not run it}"
    return 1
  fi
  printf '%s\n' "${out//$'\r'/}"
}

# The installed kit of one home, and the interpreter the driver's own resolver answers. Both are asked of the
# driver, sourced in a shell of its own, since a suite that sourced one already holds its read-only stamp. The
# interpreter comes through `resolve_position_engine`, which needs the loop kit this kit requires, so this file
# resolves no python itself and the driver's wrong-shell refusal, run as it is sourced, is the one that stands.
load_fixture_home() { # home · the file only that kit holds -> _FXK_PY and _FXK_SRC[home]; or 1 with the FAIL line
  local out
  out=$(unset GIT_DIR GIT_WORK_TREE; bash -c '. "$1/unattended.sh"
    resolve_position_engine loop_lib.py || { echo "no python at the floor, or no loop kit beside this kit"; exit 1; }
    d=$(resolve_kit_dir "$PE_PY" "$2" "$3" "$1") && top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$1" rev-parse --show-toplevel) \
      && printf "%s\n%s/%s\n" "$PE_PY" "$top" "$d"' _ "$_FXK_HERE" "$1" "$2" 2>&1) \
    || { print_fixture_refusal "$1" "the installed kit did not resolve: ${out##*$'\n'}"; return 1; }
  _FXK_SRC[$1]=${out##*$'\n'}; out=${out%$'\n'*}; _FXK_PY=${out##*$'\n'}
}

seed_fixture_kits() { # kit dir in the fixture · [--whole] · home... -> 0 seeded; or 1 with the FAIL line
  local IFS=$' \t\n' kit=${1:-} whole="" home anchor root list
  [ $# -eq 0 ] || shift
  [ "${1:-}" != --whole ] || { whole=--whole; shift; }
  [ -n "$kit" ] && [ $# -gt 0 ] || { print_fixture_refusal "(no home)" "usage: <kit dir in the fixture> [--whole] <home>..."; return 1; }
  for home; do
    case "$whole:$home" in
      :memory-tree|:policy|:loop|--whole:*) ;;
      *) print_fixture_refusal "$home" "no read of this home is declared, so only --whole copies it"; return 1 ;;
    esac
  done
  # THE TOOL ROOT IS IN A REPOSITORY, because the resolver answers relative to one, and that repository
  # ignores bytecode: `read_record_keys` runs `python -I`, which writes it, and an untracked directory is a
  # dirty tree to `--preflight`. A caller whose repository sits above the tool root makes it before it calls.
  mkdir -p -- "$kit" && root=$(cd -- "$kit/.." && pwd) \
    && ( unset GIT_DIR GIT_WORK_TREE; cd -- "$root" \
      && { git rev-parse --git-dir >/dev/null 2>&1 || git init -q -b main .; } \
      && ex=$(git rev-parse --git-path info/exclude) && mkdir -p -- "${ex%/*}" \
      && { grep -qxF '__pycache__/' "$ex" 2>/dev/null || printf '__pycache__/\n' >> "$ex"; } ) \
    && cp -- "$_FXK_HERE/commit_trailers.py" "$kit/" \
    || { print_fixture_refusal "$*" "the fixture's kit directory $kit could not be prepared"; return 1; }
  for home; do
    list=${_FXK_LIST[$whole$home]:-}
    if [ -z "$list" ]; then
      case "$home" in memory-tree) anchor=id_grammar.py ;; policy) anchor=policy.py ;; loop) anchor=loop_lib.py ;; *) anchor=kit.toml ;; esac
      load_fixture_home "$home" "$anchor" || return 1
      if [ -n "$whole" ]; then
        list=$(unset GIT_DIR GIT_WORK_TREE; git -C "${_FXK_SRC[$home]}" ls-files | grep -v '\.test\.sh$')
      else
        list=$(derive_kit_files "$_FXK_PY" "${_FXK_SRC[$home]}" "$home") || return 1
      fi
    fi
    case "$list" in
      '') print_fixture_refusal "$home" "no file to copy"; return 1 ;;
      */*) print_fixture_refusal "$home" "a file in a sub-directory, which this helper does not copy"; return 1 ;;
    esac
    # shellcheck disable=SC2086
    mkdir -p -- "$root/$home" && ( cd -- "${_FXK_SRC[$home]}" && cp -- $list "$root/$home/" ) \
      || { print_fixture_refusal "$home" "its files could not be copied to $root/$home"; return 1; }
    # THE COPY ANSWERS THE SAME READ, once per home and process
    [ -n "${_FXK_LIST[$whole$home]:-}" ] || [ "$anchor" = kit.toml ] \
      || derive_kit_files "$_FXK_PY" "$root/$home" "$home" >/dev/null || return 1
    _FXK_LIST[$whole$home]=$list
  done
}

# WHAT A HISTORY LEG FORKS, AND WHAT ITS WALK VISITS (TOOL-aForeignRunner-1, the closing review's M7). The leg runs
# once per tree, over a copy of it, under the gate-lint kit's `fork-count.sh`, and that one trace answers both
# questions: the counter's forks and sites, and each assignment `build_commit` made. The walk is `ok` where every
# call took the candidate map, no range fell outside it, and every commit visited names the unit asked for. Not
# seen: whatever the counter's own header says it does not see. The caller finds the counter, which an install may lack.
measure_leg_cost() { # the counter · the leg's path inside each tree · tree... -> `forks <n>...`, one count per tree; `grown <site>...`, each site the last tree forks more at than the first; `walk ok`, or what each walk did
  local counter=$1 leg=$2 last=$(($# - 2)) work l k=0 forks="" grown="" walk=""
  local -A at=()
  shift 2
  work=$(mktemp -d) || return 1
  for l; do
    k=$((k + 1))
    printf 't%s\t%s\t1\tcp -R "%s/." .\tbash "%s"; cp .fork-trace "%s/t%s"\t1\tabcdef12\tseeded\n' \
      "$k" "${BASH_VERSINFO[0]}.${BASH_VERSINFO[1]}" "$l" "$leg" "$work" "$k"
  done > "$work/rows"
  k=""
  while IFS= read -r l; do
    case $l in
      *" t"[0-9]*" · measured "*) l=${l#* measured }; forks+=" ${l%% *}"; k="" ;;   # the ten worst sites follow it
      "fork-count: sites t"*) k=${l#*sites t}; k=${k%% *} ;;
      "    "[0-9]*)
        l=${l#"    "}
        if [ "$k" = 1 ]; then at[${l#* }]=${l%% *}
        elif [ "$k" = "$last" ] && [ "${l%% *}" -gt "${at[${l#* }]:-0}" ]; then grown+=" ${l#* }"; fi ;;
    esac
  done < <(bash "$counter" "$work/rows" "$work" --sites 2>&1)
  for ((k = 1; k <= last; k++)); do
    walk+=$(awk '
      !match($0, /^\++[0-9]+\|[^|]*\|/) { next }
      { s = substr($0, RLENGTH + 1) }
      s ~ /^_bc_id=/ { calls++; id = " " substr(s, 8) " " }
      s == "_bc_map=1" { mapped++ }
      s == "_BC_AT_OK=0" { out++ }
      s ~ /^_bc_subj=/ { visits++; if (!index(s, id)) foreign++ }
      END { if (!visits || mapped != calls || out || foreign)
              printf " t%s: %d of %d calls took the map, %d ranges outside it, %d of %d visits to a commit naming another unit", k, mapped, calls, out, foreign, visits }
      ' k="$k" "$work/t$k" 2>&1)
  done
  rm -rf "$work"
  printf 'forks%s\ngrown%s\nwalk%s\n' "$forks" "$grown" "${walk:- ok}"
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  set -u
  seed_fixture_kits "$@"
  exit
fi
