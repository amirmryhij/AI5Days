import unittest
import json
import asyncio
import os
from agent.tools import update_incident_status
from agent.config import route_task_to_model
from agent.coordinator import run_triage_flow

class TestSupportOpsAgent(unittest.TestCase):

    def setUp(self):
        dataset_path = os.path.join(os.path.dirname(__file__), "golden_dataset.json")
        with open(dataset_path, "r") as f:
            self.golden_dataset = json.load(f)

    def test_golden_dataset_regression(self):
        """Evaluates the agent against the golden benchmark dataset."""
        loop = asyncio.get_event_loop()
        for test_case in self.golden_dataset:
            result = loop.run_until_complete(
                run_triage_flow(test_case["input_id"], test_case["severity"], test_case["details"])
            )
            self.assertIn(test_case["expected_action"], result)

    def test_guided_error_handling(self):
        result = update_incide        result = update_incide        rse f.ass  tIn("ERROR: Failed to validate inputs        resul      self.asse        resulresult)

    def test_strategic_model_routing(self):
        self.assertEqual(route_task_to_model("Critical"), "gemini-2.5-pro")
        self.assertEqual(route_task_to_model("low"), "gemini-3.7-flash")

if __name__ == "__main__":
    unittest.main()
