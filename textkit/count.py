"""字符与词的粗粒度统计。"""
from __future__ import annotations


def char_count(text: str) -> int:
    """返回文本的字符数。"""
    return len(text)


def word_count(text: str) -> int:
    """按空白切分统计词数。"""
    return len(text.split())
