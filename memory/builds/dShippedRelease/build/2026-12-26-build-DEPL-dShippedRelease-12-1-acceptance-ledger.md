# DEPL-dShippedRelease-12 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-12
**Caused-by:** DEPL-dShippedRelease-12

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, which builds a bare remote and two clones and,
where the case lands, runs this tree's lander in them.

**Evidences:** DEPL-dShippedRelease-12
- AC1 — `two-enqueue` — the clone that read first wrote last: its compare-and-swap was lost, its retry appended behind the
  winner, whose commit is dated years ahead, and a repeat of a slug and tree added no entry.
- AC2 — `queue-first-verified` — the second queued build exits 3 and the first 0; with the first landed the second exits 0.
- AC3 — `queue-default` — no policy file: `admit` keeps the same order, the `landing.order: plan-priority-then-first-verified reads first-verified — no plan priority in this tree` line naming the absent plan priority printed on each run.
- AC4 — `owner-orders-no-order` — two runs exit 3 and raise a single `landing-order` item, and answered `land-next` the
  build exits 0; `owner-orders-hold`, answered `hold`: exit 3. With an undisposed item read as an order the first plant
  is MISSED.
- AC5 — `two-nodes-one-turn` — a second clone landing inside the first's push exits 6 having pushed nothing, the ticket
  is gone once the first exits, and the second then lands. With another holder's live ticket ignored the plant is MISSED.
- AC6 — `turn-released-on-failure` — refused at the carry check, refused at a race and landed at the lander's exit 4,
  each through `land`, the remote holds no ticket; an `INT` inside the push leaves the ticket until the lander exits.
  With the release taken out the plant is MISSED.
- AC7 — `stale-holder` — the ticket passed to another build inside the hook of a fenced push: neither the branch nor the
  build lease moves, and the line names the new holder. With the ticket's lease taken out of the push the plant is MISSED.
- AC8 — `no-turn-claims-off` — RUN_CLAIMS off: a single `no landing turn` line names why and the landing goes through;
  `no-turn-no-kit`, no loop kit beside the lander: the same.
- AC9 — `outcome` — `class-gated`, `class-ungated`, `class-held-already`, `class-refused`, `class-unreachable`,
  `class-queue` at exit 5 and `class-turn` at exit 6 each print their own class, and the prior tip is the tip before the
  push on each landed one; `class-argument` leaves no record.
- AC10 — `outcome` — asked of the clone that never landed the commit, where no record stands: `landed-ungated`, with the
  commit's first parent.
- AC11 — `land` — each class plant prints the route its row in `loop.toml` holds. The row's outcomes and routes agree
  and its `[[stand-in]]` row is gone, read by a probe; `loop_lib.py --check` and `loop_table.py check` are OWED to the close.
- AC12 — `policy.py get landing.order` — it prints the default, both lists count no row of the key, and the literal
  reader is `deploy_items.py`'s.

`queue-parent-held` and `queue-lease-gone` show an entry passed over with its place kept. `admit` asked of this repository
exits 0 with no queue on the remote.

**The arms.** Both `New arm:` lines are written and OWED their red and their green: `deploy_items.py --selftest`, whose
staged break is an undisposed `landing-order` item read as an order, and rows 92 to 97 of `push-main.test.sh`, whose staged
break is another holder's live ticket ignored. Row 59 of that suite now expects the ticket's refspec too, and is OWED its run.
