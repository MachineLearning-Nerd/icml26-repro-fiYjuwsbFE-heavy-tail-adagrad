# Source audit

## Paper identity

- Title: *Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad*
- Author: Zijian Liu
- arXiv source targeted by this clone: `2605.18694v1`
- OpenReview: `fiYjuwsbFE`
- Official record: <https://arxiv.org/abs/2605.18694>

The repository pins the v1 source files used by the clean-room scripts. The official arXiv record can have a later revision; this audit does not silently substitute that revision for the pinned source.

## Provenance

No author implementation was released with the material audited here. The executable algorithms and certificates are clean-room transcriptions of the paper’s formulas and stated constructions. The repository is not affiliated with or endorsed by the author.

The source tar’s recorded SHA-256 is `d05a2ae40b36532b904645509fe24492f51ad857c5e482ad9fc2061c8fba7005`, but the tar itself is not present in the clone. The two source files consumed by the verifiers are pinned in [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md).

## Disclosed source issue

The Appendix display defining `R_t` uses `sum_{s=1}^t r_t`. The immediately following recurrence and all later equations require cumulative `sum_{s=1}^t r_s`. The verifier uses the recurrence-consistent interpretation and records the mismatch; it does not silently edit the paper source.

## Citation and thanks

```bibtex
@article{liu2026adaptive,
  title         = {Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad},
  author        = {Liu, Zijian},
  journal       = {arXiv preprint arXiv:2605.18694},
  year          = {2026}
}
```

Thank you to Zijian Liu for making the paper and its mathematical construction available for independent study.
