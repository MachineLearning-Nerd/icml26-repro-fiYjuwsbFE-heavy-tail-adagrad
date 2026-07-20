# Heavy-tailed AdaGrad — clean-room reproduction

This package reproduces the three scored claims in OpenReview paper `fiYjuwsbFE`, *Can Adaptive Gradient Methods Converge under Heavy-Tailed Noise? A Case Study of AdaGrad* (arXiv:2605.18694v1).

There is no released author implementation.  The verifier is therefore a deliberately small, standard-library clean-room implementation of the formulas in the source.  It performs the full finite audits, not an optimizer training proxy:

- a 100,001-point tail-exponent sweep for the upper-bound threshold;
- implementation-level checks that coordinatewise AdaGrad never accepts or consumes the tail index `p`;
- the source Bernoulli lower-bound oracle, including its moment budget, the constructed smooth objective's derivative, all `2^12` oracle paths, and the binomial obstruction event.

The source’s Appendix equation defining `R_t` writes `sum_{s=1}^t r_t`; the next equations require cumulative successes `sum_{s=1}^t r_s`.  The verifier uses the latter recurrence-consistent interpretation and treats the mismatch as a disclosed source typo, not an alteration of the claim.

Run from this directory:

```bash
python repro/src/verify_heavy_tail_adagrad.py --output outputs/full_evidence.json
python -m unittest discover -s repro/tests -v
python repro/src/publication_gate.py
```

CPU only; no GPU, network dependency, or nonstandard Python package is required.
