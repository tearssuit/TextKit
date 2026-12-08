# 更新日志

本项目遵循 [语义化版本](https://semver.org/lang/zh-CN/) 规范。

## [0.3.0] - 2026-12-08

### 修复

- `char_count` 不再把空格、制表符和换行计入字符数（#12）
- `word_count` 支持中文逐字统计，中英文混排时不再把整段中文当作一个词（#12）

### 新增

- 新增 `textkit.stats.analyze()` 与 `TextStats` 数据类，统计汉字、字母、数字、标点、空白、词数、句数、行数与预计阅读时间
- 命令行新增 `textkit stats` 子命令，支持 `--json` 输出
- 补充 `examples/sample.txt` 示例文件

### 测试

- 新增 10 个用例，测试总数达到 12 个，覆盖空文本、纯中文、中英文混排、标点与换行等场景

### 文档

- 更新 README 的安装、使用与统计口径说明；新增 `docs/issue-12.md` 与 `docs/PR.md`

## [0.2.0] - 2026-10-20

- 新增 `char_count`、`word_count` 两个统计函数
- 新增命令行 `textkit count`
- 支持从 UTF-8 文件读取文本
