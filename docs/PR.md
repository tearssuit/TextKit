# feat: 新增 stats 统计模块并修正字符、词数口径（fixes #12）

## 变更内容

- 修复 `char_count`：改为统计非空白字符，不再计入空格、制表符和换行；
- 修复 `word_count`：汉字逐字计数，英文和数字按连续串计数；
- 新增 `textkit/stats.py`：`analyze()` 与 `TextStats`，统计字符数、汉字数、字母数、数字数、标点数、空白数、词数、句数、行数和预计阅读时间；
- 命令行新增 `textkit stats`，同时支持人类可读输出与 `--json`；
- 新增 `examples/sample.txt`，更新 README 与 CHANGELOG；
- 补充单元测试，测试用例由 2 个增加到 12 个。

## 关联 Issue

Closes #12

## 方案说明

统计口径采用“正则 + 字符分类”的轻量实现，不引入分词库：汉字按字计数、英文数字按连续串计数。这样既避免引入第三方依赖，也便于用例句手工核算并固化为单元测试。命令行部分把文本读取、统计计算与输出格式化分开，便于单元测试直接调用 `analyze()`。

## 测试

```bash
python -m unittest discover -s tests -v
```

结果：12 个用例全部通过。另在 Windows 11、Python 3.12 下手工验证：

```bash
python -m textkit stats "你好，TextKit 2026！"
python -m textkit stats -f examples/sample.txt --json
```

## 兼容性

- 接口保持向后兼容，仅修正返回值口径；
- 无第三方运行时依赖，支持 Python 3.9 及以上版本。

## 自查清单

- [x] 已阅读 CONTRIBUTING.md
- [x] 已补充单元测试并全部通过
- [x] 已更新 README 与 CHANGELOG
- [x] 提交信息符合 Conventional Commits 规范
