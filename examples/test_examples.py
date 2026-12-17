"""python -m unittest discover examples"""
import importlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
retry = importlib.import_module("01_retry")
checked = importlib.import_module("02_checked_output")
evals = importlib.import_module("03_evals")
loop = importlib.import_module("04_tool_loop")


class Examples(unittest.TestCase):
    def test_retry_recovers(self):
        call = retry.fake_provider([retry.RateLimited(), "ok"])
        self.assertEqual(retry.call_with_retry(call, "x", base_delay=0), "ok")

    def test_retry_gives_up(self):
        call = retry.fake_provider([TimeoutError()] * 3)
        with self.assertRaises(TimeoutError):
            retry.call_with_retry(call, "x", attempts=3, base_delay=0)

    def test_only_the_first_reply_passes(self):
        passed = []
        for reply in checked.REPLIES:
            try:
                passed.append(checked.parse_ticket(reply))
            except ValueError:
                pass
        self.assertEqual(passed, [{"category": "billing", "urgent": True}])

    def test_score_matches_the_readme(self):
        score, _ = evals.run()
        self.assertEqual((score, len(evals.CASES)), (8, 10))

    def test_loop_stops_early(self):
        result, history = loop.run(loop.stubborn_model)
        self.assertIn("stock failed 2 times", result)
        self.assertEqual(len(history), 3)


if __name__ == "__main__":
    unittest.main()
