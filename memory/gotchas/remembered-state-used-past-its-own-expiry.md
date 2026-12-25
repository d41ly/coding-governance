---
name: remembered-state-used-past-its-own-expiry
description: a last-read state is used again after a failed read without testing the expiry it carries, so a lock that is known to have run out is still treated as held
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2#M1
gate: push-main self-test
---

# A remembered state still has its own expiry

## Symptom

A loop keeps the last state it read, so that one failed read does not end a wait. The state carries the time at
which it stops being true. The branch for a read that answered tests that time, and the branch for a failed read does
not. While reads go on failing, a lock whose expiry is in the past is held for as long as the loop runs.

The message gives it away: it says that a holder `holds it until` a time that has already passed.

## Where it bit

`run_ticket_take` in `tools/push-main.sh`, in the repair of [[one-failed-poll-ends-a-bounded-wait]]. After a holder of
the landing ticket was seen, each failed read counted that ticket as live. A lander that knew the ticket had expired
waited on to the end of its own bound, and was then refused at exit 6.

## The fix

Test the remembered state by the same rule as a fresh one, against the present time and at each use. Past its expiry
it says nothing, so a failed read then takes the exit it takes where nothing was ever seen.

## Related

[[one-failed-poll-ends-a-bounded-wait]] is the opposite fault on the same line: it drops the remembered state too
early, and this one keeps it too long. A change to either is checked against both.
[[held-now-read-as-held-throughout]] is about the time before a lock was read, and this one is about the time after.

## Gated by

`tools/push-main.test.sh`, arm 87, where every read after the first fails and the ticket's life ends before the wait.
Another cache of a state with an expiry is not covered.
