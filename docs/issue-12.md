# Issue #12 中文文本统计结果与预期不一致

- 状态：已修复（见 PR）
- 版本：TextKit 0.2.0
- 环境：Windows 11，Python 3.12

## 现象

对中文文本调用 `char_count` 与 `word_count` 时，结果与直觉不符：

```python
from textkit.count import char_count, word_count

char_count("你 好")          # 期望 2，实际 3
word_count("今天天气很好")    # 期望 6，实际 1
```

## 复现步骤

1. 安装 TextKit 0.2.0；
2. 执行上面的代码；
3. 观察输出。

## 原因分析

- `char_count` 直接返回 `len(text)`，把空白字符计入了字符数；
- `word_count` 使用 `str.split()`，而中文句子内部没有空格，整段文字只被切分为一个词。

## 期望行为

- 字符数只统计非空白字符；
- 中文按字计数，英文和数字按连续串计数。

## 影响范围

所有包含空白或中文的统计结果，命令行 `textkit count` 与后续统计功能均受影响。
