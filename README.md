# TextKit

轻量级中文文本统计工具，使用 Python 标准库实现，零第三方依赖。

## 功能

- `char_count(text)`：统计字符数
- `word_count(text)`：按空白切分统计词数
- 命令行：`textkit count "文本"`

## 安装

```bash
python -m pip install -e .
```

也可以不安装，直接运行：

```bash
python -m textkit count "Hello TextKit"
```

## 测试

```bash
python -m unittest discover -s tests -v
```

## 开源协议

本项目采用 MIT 协议，详见 [LICENSE](LICENSE)。
