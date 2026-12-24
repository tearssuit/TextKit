"""文本统计分析（0.3.0 新增）。"""
from __future__ import annotations

import math
import re
from dataclasses import asdict, dataclass

from . import count as _count

WHITESPACE_RE = re.compile(r"\s+")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
SENTENCE_END_RE = re.compile(r"[。！？!?]+|[.](?=\s|$)")

CHARS_PER_MINUTE = 300


@dataclass(frozen=True)
class TextStats:
    """一段文本的统计结果。"""

    characters: int
    chinese_characters: int
    letters: int
    digits: int
    punctuation: int
    whitespace: int
    words: int
    sentences: int
    lines: int
    reading_minutes: int

    def as_dict(self) -> dict:
        """转换为便于序列化的字典。"""
        return asdict(self)


def analyze(text: str) -> TextStats:
    """分析文本并返回统计结果。

    统计口径与 ``count`` 模块保持一致：字符数不含空白，词数为
    “汉字逐字 + 英文数字连续串”之和。
    """
    nonspace = WHITESPACE_RE.sub("", text)
    chinese = len(CJK_RE.findall(nonspace))
    letters = sum(1 for ch in nonspace if ch.isalpha() and not CJK_RE.match(ch))
    digits = sum(1 for ch in nonspace if ch.isdigit())
    punctuation = len(nonspace) - chinese - letters - digits

    sentences = len(SENTENCE_END_RE.findall(text))
    if sentences == 0 and nonspace:
        sentences = 1

    words = _count.word_count(text)
    lines = len(text.splitlines()) if text else 0
    minutes = math.ceil(words / CHARS_PER_MINUTE) if words else 0

    return TextStats(
        characters=len(nonspace),
        chinese_characters=chinese,
        letters=letters,
        digits=digits,
        punctuation=punctuation,
        whitespace=len(text) - len(nonspace),
        words=words,
        sentences=sentences,
        lines=lines,
        reading_minutes=minutes,
    )
