"""TextKit 命令行入口。"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .count import char_count, word_count
from .stats import analyze


def _read_text(args) -> str:
    if args.file:
        return Path(args.file).read_text(encoding="utf-8")
    return args.text or ""


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="textkit", description="轻量级中文文本统计工具")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command")

    count_cmd = subparsers.add_parser("count", help="统计字符数与词数")
    count_cmd.add_argument("text", nargs="?", help="待统计的文本")
    count_cmd.add_argument("-f", "--file", help="从 UTF-8 文件读取文本")
    count_cmd.set_defaults(func=_run_count)

    stats_cmd = subparsers.add_parser("stats", help="输出详细统计信息")
    stats_cmd.add_argument("text", nargs="?", help="待统计的文本")
    stats_cmd.add_argument("-f", "--file", help="从 UTF-8 文件读取文本")
    stats_cmd.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    stats_cmd.set_defaults(func=_run_stats)

    return parser


def _run_count(args) -> int:
    text = _read_text(args)
    print(f"字符数（不含空白）：{char_count(text)}")
    print(f"词数：{word_count(text)}")
    return 0


def _run_stats(args) -> int:
    stats = analyze(_read_text(args))
    if args.json:
        print(json.dumps(stats.as_dict(), ensure_ascii=False, indent=2))
        return 0

    print(f"字符数（不含空白）：{stats.characters}")
    print(f"汉字数：{stats.chinese_characters}")
    print(f"字母数：{stats.letters}")
    print(f"数字数：{stats.digits}")
    print(f"标点数：{stats.punctuation}")
    print(f"空白数：{stats.whitespace}")
    print(f"词数：{stats.words}")
    print(f"句数：{stats.sentences}")
    print(f"行数：{stats.lines}")
    print(f"预计阅读：{stats.reading_minutes} 分钟")
    return 0


def main(argv=None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    func = getattr(args, "func", None)
    if func is None:
        parser.print_help()
        return 1
    return func(args)


if __name__ == "__main__":
    sys.exit(main())
