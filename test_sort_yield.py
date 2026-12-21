import unittest
import sort_yield

class TestSortYield(unittest.TestCase):
    def test_mass_balance(self) -> None:
        res = sort_yield.compute_yield(1000, {"PET": 600, "HDPE": 250, "reject": 120})
        self.assertEqual(res["yield_pct"], 85.0)
        self.assertEqual(res["reject_pct"], 12.0)
        self.assertEqual(res["unaccounted_kg"], 30.0)

if __name__ == "__main__":
    unittest.main()
