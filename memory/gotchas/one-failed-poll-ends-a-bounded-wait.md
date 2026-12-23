---
name: one-failed-poll-ends-a-bounded-wait
description: a wait loop handles a failed read as its first read would, so one network error in hundreds of polls ends a wait whose reason still stands
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1#M2
gate: push-main self-test
---

# A failed poll is no answer

## Symptom

A loop polls a remote until a holder lets go. The read has a sound rule for failure, for example to go on without
the lock, because the lock is optional. The rule sits inside the loop, so it also runs on every later poll. One
failed read ends the wait and the waiter goes on, while the holder it has already seen is still there.

## Where it bit

`run_ticket_take` in `tools/push-main.sh` left its loop on any failed read of the landing ticket and landed without
one. The other build's prepared merge was then void, which is what the ticket is there to prevent.

## The fix

Keep the last state that was read. Before anything was seen, a failed read takes its own exit. After a holder was
seen, it is one more poll under the same bound, and the message at the bound says that the last read failed.

## Gated by

`tools/push-main.test.sh`, arm 76, which fails the second read of a wait. Another polling loop is not covered.
