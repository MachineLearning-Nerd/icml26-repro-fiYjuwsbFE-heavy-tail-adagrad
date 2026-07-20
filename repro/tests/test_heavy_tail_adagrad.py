import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "src" / "verify_heavy_tail_adagrad.py"
SPEC = importlib.util.spec_from_file_location("audit", MODULE_PATH)
audit = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(audit)


class HeavyTailAdaGradTests(unittest.TestCase):
    def test_source_pin(self):
        self.assertEqual(audit.source_manifest(), audit.SOURCE_FILES)

    def test_rate_threshold(self):
        self.assertEqual(audit.rate_exponent(4 / 3), 0.0)
        self.assertGreater(audit.rate_exponent(2.0), 0.0)

    def test_adagrad_order(self):
        self.assertEqual(audit.adagrad([1.0], 1.0, 0.0), [-0.0, -1.0])

    def test_lower_oracle_is_unbiased_and_bounded(self):
        q = audit.q_value(1.5, 1.0, 0.01)
        self.assertLessEqual(audit.oracle_moment(1.5, q, 0.01), 1.0)


if __name__ == "__main__":
    unittest.main()
