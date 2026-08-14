# Source and evidence manifest

All values below are SHA-256 digests produced with `shasum -a 256`. The source scope is arXiv `2605.18694v1`.

## Paper source

| File | SHA-256 |
|---|---|
| `source/main.tex` | `b70340116bdf5c3d8e2bf4108556c759011bc4ecc67636bcaf214f4687822fef` |
| `source/algorithms.tex` | `f7fe36f29dd841115e8343f7ead1612c384957da5425acd178ed2904743a2501` |
| recorded source tar (not present in clone) | `d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005` |

## Producers

| File | SHA-256 |
|---|---|
| `repro/src/verify_heavy_tail_adagrad.py` | `b4d6c5c1390b562b196269b3d40345cfadc5089128b6c40ed1f3026d70f717ee` |
| `repro/src/symbolic_proof.py` | `f5e5049b70ae6bdbc1263c3c7056abf7ad1c470b4ab79d5fd0bf5b482380d7c6` |
| `repro/src/verify_c3_theorem33_hard_instance.py` | `1ebcc151967e56d5e42e7409fa82549aaa27f6ad9e76635260c7e64524a80f8e` |
| `repro/src/audit_c3_theorem33_hard_instance.py` | `6ea88b7c72604844fea6ad5283c0581a69451a2b7c56a3d8c9722e26e33110f2` |
| `repro/src/verify_c5_limitation.py` | `4042296215222bef833c9bb0034286d9a12395e9cdc24ab8426b5981e2a5d92c` |
| `repro/src/publication_gate.py` | `7e3d8cb3ad9cca2e62acfcbebb7232c1f338b057d1567c6ba4d686c79d68c300` |

## Canonical evidence

| File | SHA-256 |
|---|---|
| `outputs/full_evidence.json` | `877ee9fddc994dcfab893843e0cce46b6d75d29b5ff79a115cb5fefa60dff9e2` |
| `outputs/c3_theorem33_hard_instance.json` | `2eb905822db25861a9109c74ad3a96d216401cbe6c5ffdcbebcb72a924e554f0` |
| `outputs/c3_theorem33_hard_instance_audit.json` | `6a93f8afd1d3ac5e7d427f2274226c9ec45373cc4ffea4b2149412eed1af3a97` |
| `repro/outputs/symbolic_proof.json` | `4591fd1b267bbe6f9a8377c851422b5a9512fb92bcb57a2195b3f2160eb58c4c` |
| `repro/outputs/claim5_limitation.json` | `0686b2d9af56f9de49f8c8a10913f744f7f7b1ff042a9b766c3c18e2df745709` |
| `repro/outputs/empirical_report_snapshot.json` | `1131aeffe01e2ea560d0fd19e6194226607ebf4bf6c24b858d5196c631fa980d` |
| `publication_gate.json` | `336cb584193298e9b02864f29f195686019b668f64babfd4f3de7050aad0389a` |
| `outputs/publication_gate.json` | `336cb584193298e9b02864f29f195686019b668f64babfd4f3de7050aad0389a` |
| `outputs/RELEASE_CANDIDATE_READY.json` | `336cb584193298e9b02864f29f195686019b668f64babfd4f3de7050aad0389a` |

The manifest records the state after the local gate passed. If a producer or output is intentionally regenerated, recompute the affected digest and update this file in the same commit.
