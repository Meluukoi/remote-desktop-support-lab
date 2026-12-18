import unittest
from scripts.analyze_rdp import diagnose


class DiagnosticTests(unittest.TestCase):
    def test_dns_failure(self):
        self.assertEqual(diagnose({"dns": "fail", "tcp": "fail", "login": "not_tested"}),
                         "DNS resolution failure")

    def test_unreachable_port(self):
        self.assertEqual(diagnose({"dns": "pass", "tcp": "fail", "login": "not_tested"}),
                         "RDP port unreachable")

    def test_authorization_failure(self):
        self.assertEqual(diagnose({"dns": "pass", "tcp": "pass", "login": "denied"}),
                         "Remote login authorization failure")

    def test_successful_session(self):
        self.assertEqual(diagnose({"dns": "pass", "tcp": "pass", "login": "success"}),
                         "RDP session operational")

    def test_recovered_port_only(self):
        self.assertEqual(diagnose({"dns": "pass", "tcp": "pass", "login": "not_tested"}),
                         "TCP connectivity restored; login untested")


if __name__ == "__main__":
    unittest.main()
