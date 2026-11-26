import unittest

from main import parse_tags


class ParseTagsTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(parse_tags("vue, react"), ["vue", "react"])

    def test_drops_empty_entries(self):
        self.assertEqual(parse_tags("vue,, react,"), ["vue", "react"])

    def test_strips_spaces(self):
        self.assertEqual(parse_tags("  vue  ,react "), ["vue", "react"])


if __name__ == "__main__":
    unittest.main()
