import tempfile
import unittest
from pathlib import Path
from cli import build_parser, hash_file, system_info

class CliTests(unittest.TestCase):
    def test_parser_exposes_cli_and_gui(self):
        self.assertEqual(build_parser().parse_args(["hash","sample.bin"]).command,"hash")
        self.assertEqual(build_parser().parse_args(["gui"]).command,"gui")
    def test_hash_file_returns_sha256_without_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"sample.txt"
            path.write_bytes(b"AHM CyberGuard X")
            result=hash_file(str(path))
            self.assertEqual(len(result["sha256"]),64)
            self.assertEqual(result["size_bytes"],len(b"AHM CyberGuard X"))
            self.assertIn("never executed",result["scope"])
    def test_system_info_is_local(self):
        result=system_info()
        self.assertIn("hostname",result)
        self.assertIn("local read-only",result["scope"])

if __name__=="__main__":
    unittest.main()
