import unittest

from network_audit import collect_network_snapshot


class PassiveNetworkAuditTests(unittest.TestCase):
    def test_snapshot_has_expected_sections_and_scope(self):
        report = collect_network_snapshot()
        self.assertIn("interfaces", report)
        self.assertIn("connections", report)
        self.assertIn("io_counters", report)
        self.assertIn("passive local metadata only", report["scope"])

    def test_interface_records_are_structured(self):
        report = collect_network_snapshot()
        for interface in report["interfaces"]:
            self.assertIn("name", interface)
            self.assertIn("addresses", interface)
            self.assertIsInstance(interface["addresses"], list)


if __name__ == "__main__":
    unittest.main()
