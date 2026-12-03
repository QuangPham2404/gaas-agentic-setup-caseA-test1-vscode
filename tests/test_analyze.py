import unittest
from src.analyze import analyze


class AnalysisTest(unittest.TestCase):
    def test_statistics(self):
        result = analyze([1, 2, 3, 4])
        self.assertEqual(result["count"], 4)
        self.assertEqual(result["mean"], 2.5)
        self.assertAlmostEqual(result["stddev"], 1.118033988749895)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            analyze([])


if __name__ == "__main__":
    unittest.main()
