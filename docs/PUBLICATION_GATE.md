# Publication gate

The canonical gate is produced by `repro/src/publication_gate.py` and stored in three byte-identical locations:

- [`publication_gate.json`](../publication_gate.json)
- [`outputs/publication_gate.json`](../outputs/publication_gate.json)
- [`outputs/RELEASE_CANDIDATE_READY.json`](../outputs/RELEASE_CANDIDATE_READY.json)

Run it with:

```bash
uv run --frozen python repro/src/publication_gate.py
```

The gate reruns unit tests, the finite audit, symbolic proof reconstruction, the direct C3 verifier and independent audit, and the C5 limitation verifier. It checks source hashes and verifies that the empirical snapshot is explicitly marked `RETAINED_REPORT_NOT_FRESH_CLONE` with `raw_json_committed: false`.

## Interpretation

- `gate_status: SCOPED_PASS` means the local evidence contract passed.
- `overall_status: VERIFIED_SCOPED_WITH_RETAINED_EMPIRICAL_REPORT` means the claim statuses are deliberately scoped.
- `strict_paper_gate: NOT_READY` means the repository does not claim a complete fresh-clone reproduction of the paper’s empirical report.
- The old `outputs/PUBLICATION_GATE_PASSED.json` is retained as a historical artifact. It depended on a stale Trackio marker and covered only three claims; it is not the canonical gate.
