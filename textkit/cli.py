"""TextKit 命令行入口。"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .count import char_count, word_count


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
    return parser


def _run_count(args) -> int:
    text = _read_text(args)
    print(f"字符数：{char_count(text)}")
    print(f"词数：{word_count(text)}")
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
