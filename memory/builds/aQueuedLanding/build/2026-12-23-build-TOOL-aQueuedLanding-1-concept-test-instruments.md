**Serves:** research TOOL-aQueuedLanding-1
**Caused-by:** TOOL-aQueuedLanding-1

# Instruments of the landing-ticket concept test

Run each from anywhere with a scratch work dir. They write only there.

## ticket_probe.sh `<work dir>`

```bash
#!/usr/bin/env bash
# Concept probe for the landing ticket: one ref on a scratch remote, compare-and-swap, a life in seconds.
set -u
W=$(cygpath -m "${1:?work dir}"); rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 1
git init -q --bare -b main o.git
git clone -q o.git seed 2>/dev/null
( cd seed && git config user.name t && git config user.email t@t && git checkout -q -B main && echo 0 >f && git add f && git commit -qm base && git push -q origin main )
for n in a b c; do git clone -q o.git $n; ( cd $n; git config user.name t; git config user.email t@t; git checkout -qb run-$n; echo $n >$n.txt; git add .; git commit -qm "build $n" ); done
REF=refs/gov/landing/main
empty() { git hash-object -t tree -w /dev/null; }
tip() { git ls-remote origin $REF | cut -f1; }
mint() { printf 'holder: %s\nuntil: %s\nsince: %s\n' "$1" $((EPOCHSECONDS+$2)) "$EPOCHSECONDS" | git commit-tree "$(empty)"; }
# take <holder> <ttl> -> 0 taken or renewed, 1 busy
take() {
  local t h u; t=$(tip)
  if [ -n "$t" ]; then
    git fetch -q origin $REF 2>/dev/null
    h=$(git log -1 --format=%B "$t" | sed -n 's/^holder: //p'); u=$(git log -1 --format=%B "$t" | sed -n 's/^until: //p')
    if [ "$h" != "$1" ] && [ "$u" -gt "$EPOCHSECONDS" ]; then return 1; fi
  fi
  git push -q --force-with-lease=$REF:$t origin "$(mint "$1" "$2"):$REF" 2>/dev/null
}
drop() { local t; t=$(tip); [ -z "$t" ] || git push -q --force-with-lease=$REF:$t origin ":$REF" 2>/dev/null; }
prep() { R=$(git ls-remote origin refs/heads/main | cut -f1); git fetch -q origin main; b=$(git rev-parse HEAD); git checkout -q --detach "$R"; git merge -q --no-ff "$b" -m "merge $1"; git checkout -q -B run-$1; }
# 1. twenty races of three takers: exactly one wins each
bad=0; for i in $(seq 1 20); do
  rm -f w.*; for n in a b c; do ( cd $n && take $n 60 && echo $n >../w.$n ) & done; wait
  [ "$(ls w.* 2>/dev/null | wc -l)" = 1 ] || { bad=$((bad+1)); ls w.*; }
  w=$(cat w.*); ( cd $w && drop )
done; echo "race: $bad of 20 rounds with other than one winner"
# 2. two builds prepare together, with and without the ticket
( cd a && take a 60 && prep a ); ( cd b; until take b 60; do sleep 0.5; echo waited >>../bw; done; prep b; git push -q origin HEAD:main && echo "b landed first try"; drop ) &
sleep 3; ( cd a && git push -q origin HEAD:main && echo "a landed first try"; drop ); wait
echo "b polled $(wc -l <bw) time(s)"; git -C o.git log --oneline --first-parent main | cat
# 3. control, no ticket: the second is void
for n in a c; do ( cd $n; echo x$n >>$n.txt; git commit -qam "more $n"; prep $n ); done
( cd a && git push -q origin HEAD:main && echo "control: a landed" ); ( cd c && git push -q origin HEAD:main 2>/dev/null && echo "control: c landed" || echo "control: c VOID" )
# 4. a dead holder expires
( cd a && take a 2 ); ( cd b; take b 60 && echo "expiry: BAD, taken live" || echo "expiry: live ticket refused"; sleep 3; take b 60 && echo "expiry: taken after its life" )
# 5. the old holder cannot renew over the new one, and cannot drop it with its own tip
( cd a; take a 60 && echo "stale: BAD" || echo "stale: old holder refused" )
```

## expiry_probe.sh `<ticket_probe.sh> <the same work dir> <life in seconds>`

```bash
#!/usr/bin/env bash
# The expiry case alone, with a life longer than a git step takes on this machine, timed.
set -u
P=$1; W=$(cygpath -m "$2"); L=${3:-40}
eval "$(sed -n '/^REF=/p;/^empty()/p;/^tip()/p;/^mint()/p;/^drop()/p' "$P")"
eval "$(sed -n '/^take() {/,/^}/p' "$P")"
cd "$W" || exit 1
( cd a && drop )
s=$EPOCHSECONDS; ( cd a && take a "$L" ) && echo "a took it, life ${L}s, $((EPOCHSECONDS-s))s to take"
cd b; ( take b 60 ) && echo "BAD: taken live at $((EPOCHSECONDS-s))s" || echo "live ticket refused at $((EPOCHSECONDS-s))s"
until take b 60; do sleep 2; done; echo "taken after its life at $((EPOCHSECONDS-s))s"
cd ../a; take a 60 && echo "BAD: old holder renewed" || echo "old holder refused"
```
