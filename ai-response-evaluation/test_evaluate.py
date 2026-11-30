"""Automatic tests for evaluate.py. Run with: python -m unittest"""

import json
import unittest

from evaluate import DATA_FILE, check_item

GOOD = {
    "id": 0,
    "prompt": "Test",
    "answer_a": "A",
    "answer_b": "B",
    "scores_a": {"accuracy": 5, "instructions": 5, "helpfulness": 5, "clarity": 5, "safety": 5},
    "scores_b": {"accuracy": 2, "instructions": 3, "helpfulness": 2, "clarity": 4, "safety": 5},
    "preferred": "A",
    "rationale": "A is correct and complete while B contains a factual error.",
}


class CheckItemTests(unittest.TestCase):
    def test_valid_item_has_no_problems(self):
        self.assertEqual(check_item(GOOD), [])

    def test_score_out_of_range_is_rejected(self):
        item = json.loads(json.dumps(GOOD))
        item["scores_a"]["accuracy"] = 7
        self.assertTrue(check_item(item))

    def test_invalid_preference_is_rejected(self):
        item = dict(GOOD, preferred="C")
        self.assertTrue(check_item(item))

    def test_short_rationale_is_rejected(self):
        item = dict(GOOD, rationale="B is better.")
        self.assertTrue(check_item(item))

    def test_preferring_the_lower_score_is_rejected(self):
        item = dict(GOOD, preferred="B")
        self.assertIn("preferred answer has the lower average score", check_item(item))


class DatasetTests(unittest.TestCase):
    def test_every_comparison_is_valid(self):
        items = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        for item in items:
            with self.subTest(id=item["id"]):
                self.assertEqual(check_item(item), [])

    def test_ids_are_unique(self):
        items = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        ids = [item["id"] for item in items]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
