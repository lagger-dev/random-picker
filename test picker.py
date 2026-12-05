import unittest
from unittest import mock
import picker


class PickerTests(unittest.TestCase):
    def test_picks_from_items(self):
        out = []
        with mock.patch("builtins.print", side_effect=lambda x: out.append(x)):
            picker.main(["a", "b", "c"])
        self.assertIn(out[0], {"a", "b", "c"})

    def test_count_without_repeats(self):
        out = []
        with mock.patch("builtins.print", side_effect=lambda x: out.append(x)):
            picker.main(["a", "b", "c", "d", "-n", "3"])
        self.assertEqual(len(out), 3)
        self.assertEqual(len(set(out)), 3)

    def test_file_input(self):
        import tempfile, os
        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8", suffix=".txt") as f:
            f.write("Аня\n\nБоря\n")
            name = f.name
        try:
            out = []
            with mock.patch("builtins.print", side_effect=lambda x: out.append(x)):
                picker.main(["-f", name, "-n", "2"])
            self.assertEqual(sorted(out), ["Аня", "Боря"])
        finally:
            os.remove(name)

    def test_too_many_requested(self):
        with self.assertRaises(SystemExit):
            picker.main(["a", "-n", "5"])


if __name__ == "__main__":
    unittest.main()
