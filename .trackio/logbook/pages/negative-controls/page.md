# Negative controls


---
<!-- trackio-cell
{"type": "code", "id": "cell_04539ebeecaf", "created_at": "2026-07-20T08:34:38+00:00", "title": "Unit tests and negative controls", "command": ["python", "-m", "unittest", "discover", "-s", "repro/tests", "-v"], "exit_code": 0, "duration_s": 0.081}
-->
````bash
$ python -m unittest discover -s repro/tests -v
````

exit 0 · 0.1s


````output
test_adagrad_order (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_adagrad_order) ... ok
test_lower_oracle_is_unbiased_and_bounded (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_lower_oracle_is_unbiased_and_bounded) ... ok
test_rate_threshold (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_rate_threshold) ... ok
test_source_pin (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_source_pin) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_704434eff286", "created_at": "2026-07-20T08:35:15+00:00", "title": "Unit tests", "command": ["python", "-m", "unittest", "discover", "-s", "repro/tests", "-v"], "exit_code": 0, "duration_s": 0.076}
-->
````bash
$ python -m unittest discover -s repro/tests -v
````

exit 0 · 0.1s


````output
test_adagrad_order (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_adagrad_order) ... ok
test_lower_oracle_is_unbiased_and_bounded (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_lower_oracle_is_unbiased_and_bounded) ... ok
test_rate_threshold (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_rate_threshold) ... ok
test_source_pin (test_heavy_tail_adagrad.HeavyTailAdaGradTests.test_source_pin) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK

````


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_663052f94d86", "created_at": "2026-07-20T08:35:37+00:00", "title": "Rejected mutations"}
-->
The verifier rejects a shifted upper-rate threshold, a p-aware AdaGrad mutation, and an unscaled Bernoulli oracle because it is biased.
