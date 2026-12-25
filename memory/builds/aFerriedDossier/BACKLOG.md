# aFerriedDossier — asks

## Asks

- DEPL-aFerriedDossier-1 · filed 2026-08-16 · the hand-fork update path exists: `govkit adopt` (DEPL-dCarriedReceipt-13, spec CLOSED rev-8) writes the receipt an installed tree never had, and WIRE-INTO-PROJECT section 5b is the runbook for it → builds/dGaugedVintage/
- DEPL-aFerriedDossier-2 · filed 2026-08-16 · Widen unit 3 S5's fixture family with a non-default-prefix entry and one adopt-existing variant. Cheaper than any single fix it protects: without the first, the prefix fixes can land and regress unobserved. → builds/aFerriedDossier/
- DEPL-aFerriedDossier-3 · filed 2026-08-16 · 13 defects inCMS measured in this tree with line numbers: the discarded prefix answer, the literal probe, the unresolved sentinel, the unconditional engine write, absolute gov_source, an unhandled gov-side rename. → builds/aFerriedDossier/
- DEPL-aFerriedDossier-4 · filed 2026-12-24 · `govkit intake` WRITES ONE MACHINE'S ABSOLUTE PATH INTO A COMMITTED FILE. The intake verb in `tools/govkit/govkit.py` writes `gov_source` into the adopter's `deploy.toml` as gov's absolute path on the machine that ran it, so the committed value is wrong on every other node. DEPL-dShippedRelease-25 drops the same key from the receipt and leaves `deploy.toml` out by its section 3 (review 2026-12-24 of TOOL-aMendedLedger-1, item H1) · accept `intake` writes no absolute path under `gov_source`, or a spec states why the value stays and what reads it

## Dispositions

- SEV · DEPL-aFerriedDossier-4 · LOW · the adopters' renderers only ask whether the value is `.`, so a foreign path changes no render
- KEEP · DEPL-aFerriedDossier-4 · split off DEPL-aFerriedDossier-3 as that ask closed, because no other id holds the `deploy.toml` half
- CLOSED · DEPL-aFerriedDossier-1 · by DEPL-dCarriedReceipt-13 · the hand-fork update path exists: `govkit adopt` (DEPL-dCarriedReceipt-13, spec CLOSED rev-8) writes the receipt an installed tree never had, and WIRE-INTO-PROJECT section 5b is the runbook for it → builds/dGaugedVintage/
- CLOSED · DEPL-aFerriedDossier-2 · by 1142b3cb2645352decd1a9bf27e5d00dfee6af5c · both fixtures exist at that sha: `tools/govkit/selftest.py` installs targets at prefix `scripts`, and its adopt arms run `govkit adopt --write` over an installed tree that holds no receipt
- CLOSED · DEPL-aFerriedDossier-3 · by 1142b3cb2645352decd1a9bf27e5d00dfee6af5c · read defect by defect at that sha: ten are fixed. `apply` now refuses a tree whose kits no receipt claims, though a re-run still rewrites a claimed engine file; the checker's skip outside a repository stands by design. Two remain, each with an owner: text reads naming no encoding (TOOL-aRepatriatedFork-20), and the absolute gov_source, whose receipt half is DEPL-dShippedRelease-25 S5 (DEFERRED) and whose `deploy.toml` half is DEPL-aFerriedDossier-4
