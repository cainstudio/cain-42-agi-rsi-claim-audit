# CAIN-42 — AGI–RSI name-claim audit

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

This repository tests the public name claim **"CAIN-42 is an AGI–RSI superorganism"** against evidence, using the project's own audit pattern: **FALSEWORK → independent witness → signed record → offline verifier**.

**Verdict: the name is NOT supported by the evidence.** The name remains an owner-directed research identity; it is not a measured capability.

## Why this exists

A claim of AGI–RSI superorganism should survive five checks. It does not survive any of them:

| Criterion (declared in `CLAIM.md`) | Observed |
|---|---|
| ARC-AGI-1 public eval ≥ 0.50 | **2/400 = 0.005** |
| ARC-AGI-2 public eval > 0 | **0/120** |
| ≥1 external attestation | **0** |
| Replicated second-order RSI gain ≥ 0.05 | **0.0** (FRD-1 plateau) |
| Independent frontier metric | **none** (E123 unranked on METR) |

CLADDER 94.07% is a narrow symbolic benchmark. HumanEval 92.3% is Claude Haiku 4.5, not CAIN. E356 supports only governed collective correctness under Byzantine error; E155 found no general colony advantage.

## The trinity, used honestly

- **FALSEWORK** (`FALSEWORK.json`): `cainwitness` grades `check_claim.py` and `witness.py` **REAL**, 0 findings. It checks for fabrication, not for truth.
- **KEYSTONE** (`witness.py`): an independent witness written from `CLAIM.md`. It recomputes the ARC accuracies from `ARC_ROWS.json` and passes only when the evidence genuinely fails. On `EVIDENCE_FABRICATED.json` — where the accuracies are edited to 0.90/0.40, attestations to 3 and the verdict to SUPPORTED — it returns **FAIL** because the rows disagree. See `WITNESS_MUTANT.txt`.
- **PROOFLOOP** (`LOOP.json`): DETECT → ACT → PROVE → SIGN → EXPORT. Detect found no fabrication; the claim itself was already worded as a research identity; the witness proves the negative; the record is signed; `verify_offline.py` re-checks it offline.

**A tool can prove that a claim is unsupported. It cannot make the claim true.**

## Files

- `CLAIM.md` — the claim and the five declared criteria.
- `EVIDENCE.json` — the structured evidence and verdict.
- `ARC_ROWS.json` — per-task ARC results (2/400; 0/120).
- `check_claim.py` — recomputes the verdict.
- `witness.py` — the independent witness.
- `FALSEWORK.json` — the fabrication scan.
- `WITNESS_MUTANT.txt` — witness FAIL on fabricated evidence.
- `MANIFEST.json`, `MERKLE_ROOT.txt`, `SIGNATURE.json` — signed bundle.
- `verify_offline.py` — standalone verifier (stdlib only; verifies Ed25519 with `cryptography`).

## Verify

```bash
python3 check_claim.py     # verdict: NOT_SUPPORTED
python3 witness.py         # PASS
python3 verify_offline.py  # PASS
python3 witness.py --evidence EVIDENCE_FABRICATED.json  # FAIL (as intended)
```

## Scope and honesty

- ARC results are from the deterministic DSL baseline in **cain-42-benchmark-arc-agi**, on the official public evaluation splits.
- Thresholds are declared for this dossier, not a universal AGI definition.
- No external reviewer; no third-party audit; 0 external attestations.
- The record is signed with a study key (integrity), not an external identity.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
