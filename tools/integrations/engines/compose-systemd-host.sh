#!/bin/sh
# compose-systemd-host.sh - the half of the deploy engine `compose-systemd` that runs on the host (DEPL-dShippedRelease-6).
#
#   resolve      <image>:<tag>            the digest a registry gives the tag, asked on the node itself
#   read-current <host-kind> <unit> <service> <environment> <state-dir> <unit-dir>
#                                         the deployment's id: what runs, else what is configured, else `none`
#   read-running <host-kind> <unit> <service>
#                                         the digest that runs, refused where the deployment is down
#   swap         <host-kind> <unit> <environment> <state-dir> <unit-dir> <image>@<digest> <expected id> <service> <project-dir>
#
# compose_systemd.py beside it sends this text to `sh -s -- <words>` through the environment's transport, so every value is a
# quoted positional argument and none is part of a command. Its one answer is the last line it prints, `gov-host <word> <text>`,
# and its exit says the same: 0 live, resolved, done or already; 2 refused, with nothing swapped; 3 stale; 4 locked or
# unreachable; 5 written, a swap whose file stands and whose image does not run.
#
# TWO READS, and a call takes the right one. `read-running` is what runs, and `read-back` and the check after a swap are it.
# `read-current` and the comparison read what runs first, then the file a swap wrote on this host, which answers for a
# deployment that is down or runs two digests, then what the daemon still holds. `none` is a daemon's own answer that it holds
# nothing, and a read that failed is never it.
#
# THE COMPARE-AND-SWAP is `swap`: a lock directory, the id read inside it, the comparison, then the change. A lock that is held
# is never broken. One that a killed run left stays until a person removes it, and no signal clears it: what the run started
# may still be at work.
#
# It is POSIX sh. Every command here has its own input, since the shell reads this text from the one it was given.
set -uf

# The head of an environment's keys as the policy names them. compose_systemd.py puts the environment's name in.
# `wrote` is set once the file of a swap stands.
keys='release.engine.compose-systemd.<environment>' wrote=

# print_answer <exit> <word> [<text>]: the one answer, and the end of the script. A swap whose file stands is never `refused`,
# which says that nothing was swapped: its image does not run, or, where nothing could say, the answer is `unreachable`. The
# word `unnamed` is a deployment that its service does not name, which is refused before the write.
print_answer() {
  case $wrote:$2 in
  yes:refused) set -- 5 written "swap written · $3" ;;
  yes:unnamed | yes:unreachable) set -- 4 unreachable "swap written · $3" ;;
  *:unnamed) set -- 2 refused "$3" ;;
  esac
  printf 'gov-host %s %s\n' "$2" "${3-}"
  exit "$1"
}

# derive_digest <text>: `digest` set to what the one image in it is pinned to, and to nothing where that is no whole digest.
derive_digest() {
  digest=
  case $1 in
  *@sha256:*[!0123456789abcdef]*) ;;
  *@sha256:*) digest=${1##*@} ;;
  esac
  [ "${#digest}" -eq 71 ] || digest=
}

# read_container <id>: its `state` and the `digest` of its image, empty where `odd` says why it has none.
read_container() {
  seen=$(docker inspect --type container --format '{{.State.Status}} {{.Image}} {{.Config.Image}}' "$1" </dev/null) ||
    print_answer 4 unreachable "the daemon did not describe the container $1"
  state=${seen%% *}
  derive_digest "${seen##* }"
  [ -z "$digest" ] || return 0
  # started by a tag: the registry's digest, where the daemon holds just one for that image
  image_id=${seen#* }
  names=$(docker image inspect --format '{{range .RepoDigests}}{{println .}}{{end}}' "${image_id%% *}" </dev/null) ||
    print_answer 4 unreachable "the daemon did not describe the image of the container $1"
  first=
  for name in $names; do
    derive_digest "$name"
    first=${first:-$digest}
    [ "$first" = "$digest" ] || odd="the container $1 runs ${seen##* }, which has more than one digest"
  done
  [ -n "$digest" ] || odd="the container $1 runs ${seen##* }, which has no digest of a registry"
}

# read_compose_state: what the daemon says of the project, its containers in `rows`, each `<id>=<service>`. Of the service that
# is the deployment: `held` the one digest its containers hold in any state, `none` where the project has no container and
# empty where `odd` or `split` says why they hold no one digest; `down` empty where every one of them runs, else what does not.
read_compose_state() {
  rows=$(docker ps --all --filter "label=com.docker.compose.project=$unit" --filter label=com.docker.compose.oneoff=False \
    --format '{{.ID}}={{.Label "com.docker.compose.service"}}' </dev/null) ||
    print_answer 4 unreachable "the daemon did not list the containers of $unit"
  services=
  for row in $rows; do
    name=${row#*=}
    case "$services " in
    *" ${name:-?} "*) ;;
    *) services="$services ${name:-?}" ;;
    esac
  done
  picked=${service:-${services# }}
  case $service:$services in
  :*" "*" "*)
    print_answer 2 unnamed "$unit runs the services$services, and $keys.service does not say which is the deployment" ;;
  esac
  case "$rows:$services " in
  ": " | *" $picked "*) ;;
  *) print_answer 2 unnamed "$unit has no container of the service $keys.service names, but of$services" ;;
  esac
  held=none down="the project $unit has no container" odd='' split=''
  [ -z "$rows" ] || held='' down=''
  for row in $rows; do
    name=${row#*=}
    [ "${name:-?}" = "$picked" ] || continue
    read_container "${row%%=*}"
    [ "$state" = running ] || down="the container ${row%%=*} of $unit is $state"
    [ -z "$held" ] || [ -z "$digest" ] || [ "$held" = "$digest" ] ||
      split="the containers of the service $picked of $unit hold $held and $digest"
    held=${held:-$digest}
  done
  [ -z "$odd$split" ] || held=
}

# read_unit_property <name>: `shown` set to what systemd says of the unit.
read_unit_property() {
  shown=$(systemctl show "$unit.service" -p "$1" </dev/null) ||
    print_answer 4 unreachable "systemd did not describe the unit $unit"
  shown=${shown#"$1="}
}

# read_systemd_state: the same of the unit, `held` the digest its GOV_IMAGE names and `none` where it has none. A unit systemd
# did not load has an empty environment too, so only a loaded one is asked for it.
read_systemd_state() {
  read_unit_property LoadState
  [ "$shown" = loaded ] || print_answer 4 unreachable "the unit $unit is $shown"
  read_unit_property ActiveState
  held=none down='' odd='' split=''
  [ "$shown" = active ] || down="the unit $unit is $shown"
  read_unit_property Environment
  for word in $shown; do
    case $word in
    GOV_IMAGE=*)
      derive_digest "$word"
      [ -n "$digest" ] || odd="the unit $unit has the image ${word#GOV_IMAGE=}, which names no digest"
      [ "$held" = none ] || odd="the unit $unit names GOV_IMAGE twice"
      held=$digest
      ;;
    esac
  done
  [ -z "$odd" ] || held=
}

# read_file_digest: `digest` set to the one the file of a swap names, empty where it names none -> 1 where there is no file. A
# directory this user may not look into is no answer that the file is not there.
read_file_digest() {
  above=${file%/*}
  while case $above in */*) [ ! -d "$above" ] ;; *) false ;; esac; do above=${above%/*}; done
  [ ! -d "$above" ] || [ -x "$above" ] || print_answer 4 unreachable "$file is not read"
  [ -e "$file" ] || [ -L "$file" ] || return 1
  named=$(sed -n 's/^\(Environment=\)*GOV_IMAGE=//p' "$file" </dev/null) || print_answer 4 unreachable "$file is not read"
  derive_digest "$named"
}

# read_current_digest: `live` set to the deployment's id, the first that is there of what runs, what the file names, what the
# daemon holds, and `none`. An image with no digest that runs is refused, file or not: a person put it there.
read_current_digest() {
  "read_${kind}_state"
  [ -n "$down" ] || [ -z "$odd" ] || print_answer 2 refused "$odd"
  live=$held
  case $down:$held in
  :sha256:*) return 0 ;;
  esac
  if read_file_digest; then
    [ -n "$digest" ] || print_answer 2 refused "$file names no digest"
    live=$digest
  fi
  [ -n "$live" ] || print_answer 2 refused "${odd:-$split}"
}

# read_running_digest [<text>]: `live` set to the digest that runs. A deployment that is down is refused, <text> before why.
read_running_digest() {
  "read_${kind}_state"
  [ -z "$down" ] || print_answer 2 refused "${1-}$down"
  [ "$held" != none ] || print_answer 2 refused "the unit $unit has no GOV_IMAGE"
  [ -z "$odd$split" ] || print_answer 2 refused "${odd:-$split}"
  live=$held
}

# read_compose_label <name>: `label` set to what compose wrote about how the project's first container was made.
read_compose_label() {
  label=$(docker inspect --type container --format "{{index .Config.Labels \"com.docker.compose.project.$1\"}}" \
    "${rows%%=*}" </dev/null) || print_answer 4 unreachable "the daemon did not describe the project $unit"
}

# write_image_file <line>...: the file of the swap, whole or as it was, since a later read may take its id from it. From here
# on the host is changed, and `wrote` says so. It is written under a name nobody can know before it is there, so no other user
# of the directory can plant a link at it; the umask gives it its mode, and a write that fails leaves nothing.
write_image_file() {
  mkdir -p "${file%/*}" && temp=$(mktemp -u "$file.XXXXXXXX") && printf '%s\n' "$@" >"$temp" && mv -f "$temp" "$file" && wrote=yes ||
    { rm -f "${temp-}"; print_answer 2 refused "$file is not written"; }
}

# run_compose_swap: the project brought up again from the files it was made from, or from the directory the policy names where
# it has no container to say, GOV_IMAGE the new image. An --env-file takes the place of the project's own .env, so the ones it
# was made with go first. With no COMPOSE_FILE compose finds the directory's own files, and an empty one finds none.
run_compose_swap() {
  unset COMPOSE_FILE
  if [ -n "$rows" ]; then
    read_compose_label working_dir
    dir=$label
    read_compose_label config_files
    [ -n "$dir" ] && [ -n "$label" ] || print_answer 2 refused "the containers of $unit do not name their compose file"
    export COMPOSE_FILE="$label" COMPOSE_PATH_SEPARATOR=,
    read_compose_label environment_file
  else
    [ -n "$project_dir" ] ||
      print_answer 2 refused "the project $unit has no container to name its compose file, and $keys.project-dir is not set"
    dir=$project_dir label=
  fi
  write_image_file "GOV_IMAGE=$image"
  set --
  IFS=,
  for name in $label; do
    [ "$name" = "$file" ] || set -- "$@" --env-file "$name"
  done
  unset IFS
  [ "$#" -gt 0 ] || [ ! -f "$dir/.env" ] || set -- --env-file "$dir/.env"
  GOV_IMAGE=$image docker compose -p "$unit" --project-directory "$dir" "$@" --env-file "$file" up -d </dev/null >&2
}

# run_systemd_swap: the unit's override written, then the unit started again under it.
run_systemd_swap() {
  write_image_file '[Service]' "Environment=GOV_IMAGE=$image"
  systemctl daemon-reload </dev/null >&2 && systemctl restart "$unit.service" </dev/null >&2
}

# run_swap: the compare-and-swap. The target that runs already is done where the file names no other, whatever was expected.
run_swap() {
  target=${image##*@}
  lock=$state_dir/$environment.lock
  mkdir -p "$state_dir" || print_answer 2 refused "the state directory $state_dir is not made"
  if ! mkdir "$lock" 2>/dev/null; then
    [ ! -d "$lock" ] || print_answer 4 locked "$lock"
    print_answer 2 refused "the lock $lock is not made"
  fi
  trap 'rmdir "$lock"' EXIT
  read_current_digest
  if [ "$down:$held" = ":$target" ]; then
    read_file_digest && [ "$digest" != "$target" ] || print_answer 0 already "$target"
  fi
  [ "$live" = "$expected" ] || print_answer 3 stale "$live"
  "run_${kind}_swap" || print_answer 2 refused "restart failed"
  read_running_digest "restart failed · "
  [ "$live" = "$target" ] ||
    print_answer 2 refused "$unit still runs $live, so its file does not take its image from GOV_IMAGE"
  print_answer 0 "done" "$live"
}

main() {
  call=${1-}:$#
  case $call in
  resolve:2)
    digest=$(docker buildx imagetools inspect --format '{{.Manifest.Digest}}' "$2" </dev/null) ||
      print_answer 4 unreachable "no registry gave a digest for $2"
    print_answer 0 resolved "$digest"
    ;;
  read-current:7) kind=$2 unit=$3 service=$4 environment=$5 state_dir=$6 unit_dir=$7 ;;
  read-running:4) kind=$2 unit=$3 service=$4 environment='' state_dir='' unit_dir='' ;;
  swap:10)
    kind=$2 unit=$3 environment=$4 state_dir=$5 unit_dir=$6 image=$7 expected=$8 service=$9
    shift 9
    project_dir=$1
    ;;
  *) print_answer 2 refused "no such call: ${1-} with $# words" ;;
  esac
  case $kind in
  compose) file=$state_dir/$environment.env ;;
  systemd) file=$unit_dir/$unit.service.d/gov-image.conf ;;
  *) print_answer 2 refused "$kind is no host kind" ;;
  esac
  case $call in
  read-current:*) read_current_digest ;;
  read-running:*) read_running_digest ;;
  *) run_swap ;;
  esac
  print_answer 0 live "$live"
}

# The last line, so a text cut off on its way here runs nothing.
main "$@"
