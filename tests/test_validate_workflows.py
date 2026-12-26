import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from validate_workflows import validate_workflow

VALID = {
    "name": "Contoh",
    "active": False,
    "nodes": [
        {"name": "Webhook", "type": "n8n-nodes-base.webhook"},
        {"name": "Sheets", "type": "n8n-nodes-base.googleSheets",
         "credentials": {"googleSheetsOAuth2Api":
                         {"id": "GANTI_DENGAN_KREDENSIAL_ANDA"}}},
    ],
    "connections": {
        "Webhook": {"main": [[{"node": "Sheets", "type": "main", "index": 0}]]}
    },
}


class ValidateWorkflowTest(unittest.TestCase):
    def check(self, data, raw="{}"):
        return validate_workflow(data, raw)

    def test_valid_workflow_passes(self):
        self.assertEqual(self.check(copy.deepcopy(VALID)), [])

    def test_active_example_is_rejected(self):
        data = copy.deepcopy(VALID)
        data["active"] = True
        self.assertTrue(any("active" in e for e in self.check(data)))

    def test_real_credential_id_is_rejected(self):
        data = copy.deepcopy(VALID)
        data["nodes"][1]["credentials"]["googleSheetsOAuth2Api"]["id"] = "abc123"
        self.assertTrue(any("GANTI" in e for e in self.check(data)))

    def test_unknown_connection_target_is_rejected(self):
        data = copy.deepcopy(VALID)
        data["connections"]["Webhook"]["main"][0][0]["node"] = "Hantu"
        self.assertTrue(any("Hantu" in e for e in self.check(data)))

    def test_duplicate_node_names_are_rejected(self):
        data = copy.deepcopy(VALID)
        data["nodes"][1]["name"] = "Webhook"
        self.assertTrue(any("duplicate" in e for e in self.check(data)))

    def test_token_shaped_text_is_rejected(self):
        raw = '{"x": "gho_' + "A" * 36 + '"}'
        self.assertTrue(any("github token" in e
                            for e in self.check(copy.deepcopy(VALID), raw)))

    def test_task_id_is_not_an_api_key(self):
        raw = '{"x": "task-' + "a" * 24 + '"}'
        self.assertEqual(self.check(copy.deepcopy(VALID), raw), [])


if __name__ == "__main__":
    unittest.main()
