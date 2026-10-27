# 参与贡献

感谢关注 TextKit。提交代码前请先阅读以下约定。

## 流程

1. 先在 Issue 中描述问题或需求，确认后再开始编码；
2. Fork 仓库，从 `main` 创建功能分支，如 `fix/12-stats`；
3. 保持提交粒度清晰，一个提交只做一件事；
4. 补充或更新单元测试，运行 `python -m unittest discover -s tests -v` 确保全部通过；
5. 更新 README 或 CHANGELOG（如涉及用户可见变化）；
6. 提交 Pull Request，说明变更内容、关联 Issue 与测试结果。

## 代码约定

- 只使用 Python 标准库，不引入第三方运行时依赖；
- 公共函数需包含文档字符串，说明统计口径；
- 面向 Python 3.9 及以上版本；
- 统计口径发生变化时，必须补充对应用例并在 CHANGELOG 中说明。

## 提交信息

采用 Conventional Commits 风格，例如：

- `fix(count): 统计字符数时排除空白`
- `feat(stats): 新增文本统计分析模块`
- `test: 补充中英文混排用例`
- `docs: 更新 README 使用说明`
