import unittest

from textkit.count import char_count, word_count


class CharCountTests(unittest.TestCase):
    def test_ignores_whitespace(self):
        self.assertEqual(char_count("你 好\n世界"), 4)

    def test_empty(self):
        self.assertEqual(char_count(""), 0)

    def test_punctuation_counts(self):
        self.assertEqual(char_count("你好，世界！"), 6)


class WordCountTests(unittest.TestCase):
    def test_chinese_counts_each_character(self):
        self.assertEqual(word_count("你好世界"), 4)

    def test_mixed_chinese_and_english(self):
        self.assertEqual(word_count("你好 TextKit 2026"), 4)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)

    def test_punctuation_not_words(self):
        self.assertEqual(word_count("你好，世界！"), 4)


if __name__ == "__main__":
    unittest.main()
