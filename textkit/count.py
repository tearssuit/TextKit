"""字符与词的粗粒度统计。"""
from __future__ import annotations

import re

WHITESPACE_RE = re.compile(r"\s+")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z0-9]+")


def char_count(text: str) -> int:
    """返回文本中非空白字符的数量。

    与 ``len(text)`` 不同，空格、制表符和换行不计入字符数。
    """
    return len(WHITESPACE_RE.sub("", text))


def word_count(text: str) -> int:
    """统计词数：汉字逐字计数，英文和数字按连续串计数。"""
    cjk = len(CJK_RE.findall(text))
    latin = len(LATIN_WORD_RE.findall(text))
    return cjk + latin
