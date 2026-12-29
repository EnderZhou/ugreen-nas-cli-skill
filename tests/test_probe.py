import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ugreen-nas-cli" / "scripts"))
import probe


class ProbeTests(unittest.TestCase):
    def run_case(self, auth, doctor="{}"):
        outputs = ['{"version":"0.1.117"}', "  file   files\n  photo    photos\n  private  hidden",
                   json.dumps(auth), doctor]
        with patch.object(probe, "call", side_effect=outputs) as mock:
            data, code = probe.probe(True)
            self.assertNotIn("private", json.dumps(data))
            return data, code, mock.call_count

    def test_closed(self):
        for auth in [{}, {"authenticated": False}, {"authenticated": True, "token_valid": False}]:
            self.assertEqual(self.run_case(auth)[1:], (3, 3))

    def test_allowlist(self):
        data, code, calls = self.run_case(
            {"authenticated": True, "username": "private"},
            '{"overall_status":"ok","checks":[{"name":"nas","status":"ok","detail":"private"},'
            '{"name":"private","status":"ok"},{"name":"cli","status":"private"}]}')
        self.assertEqual((code, calls), (0, 4))
        self.assertEqual(data["entrypoints"], ["file", "photo"])
        self.assertEqual(data["checks"], {"nas": "ok", "cli": "unknown"})

    def test_bad_doctor(self):
        self.assertEqual(self.run_case({"authenticated": True}, "private")[1], 4)

    def test_bad_version(self):
        with patch.object(probe, "call", return_value='{"version":"private"}'):
            self.assertEqual(probe.probe(), ({"error": "unc_version_unavailable"}, 2))
