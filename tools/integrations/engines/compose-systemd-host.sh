#!/bin/sh
# compose-systemd-host.sh - the half of the deploy engine `compose-systemd` that runs on the host (DEPL-dShippedRelease-6).
#
#   resolve <image>:<tag>                 the digest a registry gives the tag, asked on the node itself
#   read    <host-kind> <unit>            the digest of the image that runs now
#   swap    <host-kind> <unit> <environment> <state-dir> <unit-dir> <image>@<digest> <expected digest>
#
# compose_systemd.py beside it sends this text to `sh -s -- <words>` through the environment's transport, so every value is a
# quoted positional argument and none is part of a command. Its one answer is the last line it prints, `gov-host <word> <text>`,
# and its exit says the same: 0 live, resolved, done or already; 2 refused; 3 stale; 4 locked or unreachable.
#
# THE COMPARE-AND-SWAP is `swap`: a lock directory, the digest read from the daemon inside it, the comparison, then the change.
# A lock that is held is never broken. One that a killed run left stays until a person removes it, and no signal clears it: what
# the run started may still be at work.
#
# It is POSIX sh. Every command here has its own input, since the shell reads this text from the one it was given.
set -uf

# print_answer <exit> <word> [<text>]: the one answer, and the end of the script.
print_answer() {
  printf 'gov-host %s %s\n' "$2" "${3-}"
  exit "$1"
}

# read_compose_digest: `live` set to the one digest every container of the project runs. A container that is not running, none
# at all and a daemon that does not answer are no digest, and never an empty one.
read_compose_digest() {
  ids=$(docker ps --all --quiet --filter "label=com.docker.compose.project=$unit" \
    --filter label=com.docker.compose.oneoff=False </dev/null) ||
    print_answer 4 unreachable "the daemon did not list the containers of $unit"
  [ -n "$ids" ] || print_answer 4 unreachable "the project $unit has no container"
  live=
  for id in $ids; do
    seen=$(docker inspect --type container --format '{{.State.Status}} {{.Image}} {{.Config.Image}}' "$id" </dev/null) ||
      print_answer 4 unreachable "the daemon did not describe the container $id"
    [ "${seen%% *}" = running ] || print_answer 4 unreachable "the container $id of $unit is ${seen%% *}"
    runs=
    case $seen in
    *@sha256:*) runs=${seen##*@} ;;
    *) # started by a tag: the registry's digest, where the daemon holds just one for that image
      held=${seen#* }
      names=$(docker image inspect --format '{{range .RepoDigests}}{{println .}}{{end}}' "${held%% *}" </dev/null) || names=
      for name in $names; do
        [ -z "$runs" ] || [ "$runs" = "${name##*@}" ] ||
          print_answer 2 refused "the container $id runs ${seen##* }, which has more than one digest"
        runs=${name##*@}
      done
      [ -n "$runs" ] || print_answer 2 refused "the container $id runs ${seen##* }, which has no digest of a registry"
      ;;
    esac
    [ -z "$live" ] || [ "$live" = "$runs" ] || print_answer 2 refused "the containers of $unit run $live and $runs"
    live=$runs
  done
}

# read_systemd_digest: `live` set to the digest the active unit's GOV_IMAGE names.
read_systemd_digest() {
  state=$(systemctl show "$unit.service" -p ActiveState </dev/null) &&
    shown=$(systemctl show "$unit.service" -p Environment </dev/null) ||
    print_answer 4 unreachable "systemd did not describe the unit $unit"
  [ "$state" = ActiveState=active ] || print_answer 4 unreachable "the unit $unit is ${state#ActiveState=}"
  live=
  for word in ${shown#Environment=}; do
    case $word in
    GOV_IMAGE=*)
      [ -z "$live" ] || print_answer 2 refused "the unit $unit names GOV_IMAGE twice"
      live=${word#GOV_IMAGE=}
      ;;
    esac
  done
  case $live in
  *@sha256:*) live=${live##*@} ;;
  "") print_answer 4 unreachable "the unit $unit runs with no GOV_IMAGE" ;;
  *) print_answer 2 refused "the unit $unit runs $live, which names no digest" ;;
  esac
}

# read_live_digest: the reader of the host's kind.
read_live_digest() {
  case $kind in
  compose) read_compose_digest ;;
  systemd) read_systemd_digest ;;
  *) print_answer 2 refused "$kind is no host kind" ;;
  esac
}

# read_compose_label <name>: `label` set to what compose wrote about how the project's first container was made.
read_compose_label() {
  label=$(docker inspect --type container --format "{{index .Config.Labels \"com.docker.compose.project.$1\"}}" \
    "${ids%%[!0-9a-f]*}" </dev/null) || print_answer 4 unreachable "the daemon did not describe the project $unit"
}

# run_compose_swap: the project brought up again from the files it was made from, GOV_IMAGE the new image. An --env-file takes
# the place of the project's own .env, so the ones it was made with go first.
run_compose_swap() {
  env_file=$state_dir/$environment.env
  read_compose_label working_dir
  dir=$label
  read_compose_label config_files
  files=$label
  read_compose_label environment_file
  [ -n "$dir" ] && [ -n "$files" ] || print_answer 2 refused "the containers of $unit do not name their compose file"
  printf 'GOV_IMAGE=%s\n' "$image" >"$env_file" || print_answer 2 refused "$env_file is not written"
  set --
  IFS=,
  for file in $label; do
    [ "$file" = "$env_file" ] || set -- "$@" --env-file "$file"
  done
  unset IFS
  [ "$#" -gt 0 ] || [ ! -f "$dir/.env" ] || set -- --env-file "$dir/.env"
  GOV_IMAGE=$image COMPOSE_FILE=$files COMPOSE_PATH_SEPARATOR=, docker compose -p "$unit" --project-directory "$dir" "$@" \
    --env-file "$env_file" up -d </dev/null >&2
}

# run_systemd_swap: the unit's override written, then the unit started again under it.
run_systemd_swap() {
  override=$unit_dir/$unit.service.d
  mkdir -p "$override" && printf '[Service]\nEnvironment=GOV_IMAGE=%s\n' "$image" >"$override/gov-image.conf" ||
    print_answer 2 refused "$override/gov-image.conf is not written"
  systemctl daemon-reload </dev/null >&2 && systemctl restart "$unit.service" </dev/null >&2
}

# run_swap: the compare-and-swap.
run_swap() {
  target=${image##*@}
  lock=$state_dir/$environment.lock
  mkdir -p "$state_dir" || print_answer 2 refused "the state directory $state_dir is not made"
  if ! mkdir "$lock" 2>/dev/null; then
    [ ! -d "$lock" ] || print_answer 4 locked "$lock"
    print_answer 2 refused "the lock $lock is not made"
  fi
  trap 'rmdir "$lock"' EXIT
  read_live_digest
  [ "$live" != "$target" ] || print_answer 0 already "$live"
  [ "$live" = "$expected" ] || print_answer 3 stale "$live"
  "run_${kind}_swap" || print_answer 2 refused "the swap of $unit to $target failed part way, so read what it runs"
  read_live_digest
  [ "$live" = "$target" ] ||
    print_answer 2 refused "the swap ran and $unit still runs $live, so its file does not take its image from GOV_IMAGE"
  print_answer 0 "done" "$live"
}

main() {
  verb=${1-}
  case $verb:$# in
  resolve:2)
    digest=$(docker buildx imagetools inspect --format '{{.Manifest.Digest}}' "$2" </dev/null) ||
      print_answer 4 unreachable "no registry gave a digest for $2"
    print_answer 0 resolved "$digest"
    ;;
  read:3)
    kind=$2 unit=$3
    read_live_digest
    print_answer 0 live "$live"
    ;;
  swap:8)
    kind=$2 unit=$3 environment=$4 state_dir=$5 unit_dir=$6 image=$7 expected=$8
    run_swap
    ;;
  esac
  print_answer 2 refused "no such call: $verb with $# words"
}

# The last line, so a text cut off on its way here runs nothing.
main "$@"
