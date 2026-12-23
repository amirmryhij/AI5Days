import unittest
import asyncio
from agent.tools import update_incident_status
from agent.config import route_task_to_model
from agent.coordinator import run_triage_flow

class TestSupportOpsAgent(unittest.TestCase):
    
    def test_guided_error_handling(self):
        result = update_incident_status("BAD-ID", "Triaged")
        self.assertIn("ERROR: Failed to update incident", result)
        self.assertIn("INC-", result)

    def test_strategic_model_routing(self):
        self.assertEqual(route_task_to_model("Critical"), "gemini-2.5-pro")
        self.assertEqual(route_task_to_model("low"), "gemini-3.7-flash")

    def test_hitl_safeguard_reboot(self):
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loo`(loop)
        result = loop.run_until_complete(
            run_triage_flow("INC-001", "Critical", "Memory leak2 detected - Server OOM")
        )
        self.assertIn("PAUSED: Alert INC-001 requires human approval", result)

ie __name__ == "__main__":
    unittest.main()
