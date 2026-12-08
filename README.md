# TextKit

轻量级中文文本统计工具，使用 Python 标准库实现，零第三方依赖，支持 Python 3.9 及以上版本。

## 功能

- `char_count(text)`：统计非空白字符数（空格、制表符、换行不计入）
- `word_count(text)`：汉字逐字计数，英文和数字按连续串计数
- `analyze(text)`：返回 `TextStats`，包含汉字、字母、数字、标点、空白、词数、句数、行数与预计阅读时间
- 命令行：`textkit count`、`textkit stats`（支持 `--json`）

## 安装

```bash
python -m pip install -e .
```

也可以不安装，直接在仓库根目录运行：

```bash
python -m textkit count "你好，TextKit 2026"
```

## 使用

```bash
# 基本统计
textkit count "你好，TextKit 2026"

# 详细统计
textkit stats "你好，TextKit 2026！"

# 从文件读取并以 JSON 输出
textkit stats -f examples/sample.txt --json
```

不安装时，把 `textkit` 换成 `python -m textkit` 即可。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 统计口径

- 字符数：去除所有空白字符后的长度；
- 汉字：Unicode 基本区与扩展 A 区的汉字；
- 词数：汉字逐字计数，英文、数字按连续串计数；
- 句数：以 `。！？!?` 结尾的片段数；无终止标点但内容非空时记为 1；
- 预计阅读时间：按每分钟 300 词估算，向上取整。

## 开源协议

本项目采用 MIT 协议，详见 [LICENSE](LICENSE)。

## 参与贡献

欢迎提交 Issue 与 Pull Request，具体流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。
