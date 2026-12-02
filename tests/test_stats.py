import unittest

from textkit.stats import analyze


class AnalyzeTests(unittest.TestCase):
    def test_mixed_text(self):
        stats = analyze("你好，TextKit 2026！\n第二行。")
        self.assertEqual(stats.characters, 19)
        self.assertEqual(stats.chinese_characters, 5)
        self.assertEqual(stats.letters, 7)
        self.assertEqual(stats.digits, 4)
        self.assertEqual(stats.punctuation, 3)
        self.assertEqual(stats.whitespace, 2)
        self.assertEqual(stats.words, 7)
        self.assertEqual(stats.sentences, 2)
        self.assertEqual(stats.lines, 2)

    def test_empty_text(self):
        stats = analyze("")
        self.assertEqual(stats.characters, 0)
        self.assertEqual(stats.words, 0)
        self.assertEqual(stats.sentences, 0)
        self.assertEqual(stats.lines, 0)
        self.assertEqual(stats.reading_minutes, 0)

    def test_sentence_count_without_terminal_punctuation(self):
        stats = analyze("没有句号的一句话")
        self.assertEqual(stats.sentences, 1)

    def test_reading_minutes(self):
        stats = analyze("字" * 600)
        self.assertEqual(stats.reading_minutes, 2)

    def test_as_dict(self):
        stats = analyze("测试")
        data = stats.as_dict()
        self.assertEqual(data["characters"], 2)
        self.assertIn("reading_minutes", data)


if __name__ == "__main__":
    unittest.main()
