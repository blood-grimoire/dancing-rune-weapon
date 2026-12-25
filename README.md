<p align="center"><img src="assets/logo.png" alt="Dancing Rune Weapon" width="280"></p>

# Dancing Rune Weapon

**Status:** ✅ CAST — built and verified 2026-12-25
**Capabilities:** the twin is `std.sys.Stdio` only; the host runs the weapons, neither weapon runs the host.

A second blade that mimics the first. This repo holds the **shadow twin**: an independent implementation of Blood Strike's stream specification, written separately on purpose — it even walks a different path (folding each value's *mix* into its checksum, where the original folds the raw value). The host (`drw.py`) sets both weapons on the same stream and compares the dance:

- `drw.py concord <ints-file>` — Blood Strike vs the twin: the shared spec fields (count, sum, min, max, mean) must agree, and two twin runs must be identical
- `drw.py run <file> -- <cmd A> -- <cmd B>` — the generic dance: any two commands, same input, stdout and exit codes compared

**Concord** is exit 0. **Discord** is exit 1 with the first divergent line named, both versions shown. This is the sim-vs-verifier pattern worn as a spell: when two independent implementations agree, the agreement is evidence; when they part, the twin has caught something — in either blade.

## Receipts (2026-12-25)

- `blood check` ok · `blood lint` 0 findings · `blood test` **2/2**
- Concord: **1,000,000 random integers** — Strike and twin agree on every shared field; the twin is deterministic across runs
- Discord: a deliberately faulty twin (sum off by one) was **caught at line 1**, both lines printed side by side

## The law

Blood is early pre-alpha: no backward compatibility before 1.0, an ownership checker with known gaps, unaudited cryptography/TLS. Everything in this org is **laboratory work** — no keys, no payments, no production, no real secrets. Claims are only what the receipts show.
