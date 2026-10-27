import unittest

from textkit.count import char_count, word_count


class CountTests(unittest.TestCase):
    def test_char_count(self):
        self.assertEqual(char_count("abc"), 3)

    def test_word_count(self):
        self.assertEqual(word_count("hello world"), 2)


if __name__ == "__main__":
    unittest.main()
