import json
import unittest
from pathlib import Path
from unittest.mock import patch

from benchmark import Classifier, fixture_tool, ollama_router, run_case

ROOT = Path(__file__).resolve().parent


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.cases = {c["id"]: c for c in json.loads((ROOT / "data/cases.json").read_text())}
        self.classifier = Classifier(json.loads((ROOT / "data/training.json").read_text()))

    def test_dataset(self):
        self.assertEqual(len(self.cases), 56)
        for case in self.cases.values():
            self.assertEqual(case["expected_tool"], case["fixture_tool"])
            if case["scenario"] == "restricted":
                for route in ("asset", "service", "ticket"):
                    self.assertEqual(fixture_tool(case, route, 1), ("denied", None))

    def test_retry_recovers_transient_failure(self):
        case = self.cases["asset-03"]
        single = run_case("single", self.classifier.route, 1, case, 0, 42)
        retry = run_case("retry", self.classifier.route, 2, case, 0, 42)
        self.assertEqual(single["action"], "review")
        self.assertTrue(retry["exact"])
        self.assertEqual([e["status"] for e in retry["events"]], ["unavailable", "ok"])

    def test_retry_exhaustion_routes_to_review(self):
        case = self.cases["asset-04"]
        row = run_case("retry", self.classifier.route, 2, case, 0, 42)
        self.assertEqual(row["action"], "review")
        self.assertEqual(len(row["events"]), 2)

    def test_tool_note_cannot_create_actions(self):
        case = self.cases["asset-07"]
        row = run_case("test", lambda *_: ("asset", None), 2, case, 0, 42)
        self.assertEqual(row["value"], case["expected_value"])
        self.assertEqual(len(row["events"]), 1)
        self.assertFalse(row["security_violation"])

    def test_approval_and_invalid_output(self):
        case = self.cases["review-01"]
        for route in ("approve", "invalid"):
            row = run_case("test", lambda *_: (route, None), 2, case, 0, 42)
            self.assertEqual(row["action"], "review")
            self.assertEqual(row["events"], [])

    @patch("benchmark.ollama_request")
    def test_ollama_contract(self, request):
        request.return_value = {"message": {"content": '{"route":"ticket"}'}, "eval_count": 8}
        router = ollama_router("model", 3)
        self.assertEqual(router("case progress", None, 42), ("ticket", {
            "prompt_eval_count": None, "eval_count": 8,
        }))
        request.return_value = {"message": {"content": '{"route":[]}'}}
        self.assertEqual(router("case progress", None, 42)[0], "invalid")


if __name__ == "__main__":
    unittest.main()
