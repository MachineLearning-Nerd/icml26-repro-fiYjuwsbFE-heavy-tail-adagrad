# Methods and provenance

This is a clean-room audit of arXiv `2605.18694v1`. No author implementation was released.

## Inputs

- `source/main.tex` — SHA-256 pinned in `docs/SOURCE_MANIFEST.md`.
- `source/algorithms.tex` — SHA-256 pinned in `docs/SOURCE_MANIFEST.md`.
- Recorded source-tar SHA-256: `d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005`; tar not present in this clone.

## Evidence paths

```text
paper source
  ├─ finite audit → outputs/full_evidence.json
  ├─ symbolic reconstruction → repro/outputs/symbolic_proof.json
  ├─ direct C3 verifier + independent audit → outputs/c3_*.json
  ├─ C5 exact limitation check → repro/outputs/claim5_limitation.json
  └─ optional empirical producer → retained report + explicit snapshot
                                      ↓
                              publication_gate.py
```

The Appendix `R_t` display has an index typo (`r_t` where cumulative `r_s` is required). The recurrence-consistent interpretation is disclosed and used consistently.

See the repository README for the citation, author thank-you note, branch map, and commands.
