import os
import tempfile
import unittest

from main import LINE, write_entry


class TestMain(unittest.TestCase):
    def test_line_valid(self):
        self.assertNotIn("\n", LINE)
        self.assertNotIn("\r", LINE)
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)

    def test_deterministic_writes(self):
        with tempfile.TemporaryDirectory() as d:
            p1 = os.path.join(d, "a", "entry.txt")
            p2 = os.path.join(d, "b", "entry.txt")
            write_entry(p1)
            write_entry(p2)
            with open(p1, "rb") as f1, open(p2, "rb") as f2:
                b1, b2 = f1.read(), f2.read()
            self.assertEqual(b1, b2)
            self.assertTrue(b1.endswith(b"\n"))
            self.assertEqual(b1.count(b"\n"), 1)
            self.assertEqual(b1.decode("utf-8"), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
