---
name: local-identity-written-to-a-published-ref
description: a coordination record needs a name for its writer, takes the host and an absolute path because they are unique, and pushes them to a remote that others read
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1#M1
gate: push-main self-test
---

# A unique local name is not a public one

## Symptom

A lock, lease or ticket that lives on a remote names its holder by `$HOSTNAME`, a user name or an absolute path.
Everyone who can read the remote reads where the writer works. For a clone under a home directory the path holds
the user's login name. Deleting the ref does not take the object off the host.

## Where it bit

`tools/push-main.sh` wrote `holder: <host>:<absolute git dir>` into the landing ticket of an attended landing. The
same value is harmless in a lock file under the git directory, which is where the pattern came from.

## The fix

Ask what the readers do with the value. Where they only compare and print it, publish a digest of it, and print the
local value on the writer's own terminal beside that digest. A digest is no secret: someone who can guess the
host and the path can check the guess.

## Related

- It coexists-with `beacon-published-before-it-is-complete`: there a coordination record is visible before others can
  judge it, and here it is complete and shows others more than they need.

## Gated by

`tools/push-main.test.sh`, arm 67: the pushed ticket object holds neither the host nor the git dir. Another ref
that is written with a local name is not covered.
