import unittest

from command_catalog import PROFILES


class SafeCatalogTests(unittest.TestCase):
    def test_every_nmap_profile_is_loopback_only(self):
        for profile in PROFILES:
            if profile.tool == "Nmap":
                self.assertEqual(profile.args[-1], "127.0.0.1", profile.name)

    def test_nmap_catalog_excludes_high_risk_switches(self):
        forbidden = {
            "--script", "-A", "-D", "-S", "--source-port",
            "--data-length", "-f", "--mtu", "-b",
        }
        for profile in PROFILES:
            if profile.tool == "Nmap":
                self.assertTrue(
                    forbidden.isdisjoint(profile.args),
                    f"High-risk option in profile: {profile.name}",
                )

    def test_tshark_profiles_read_a_selected_capture(self):
        for profile in PROFILES:
            if profile.tool == "TShark":
                self.assertIn("-r", profile.args)
                self.assertIn("{capture}", profile.args)

    def test_catalog_has_searchable_profiles(self):
        self.assertGreaterEqual(len(PROFILES), 10)
        self.assertTrue(all(p.name and p.description for p in PROFILES))


if __name__ == "__main__":
    unittest.main()
