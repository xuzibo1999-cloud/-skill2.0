#!/usr/bin/env python3
"""候选中文论文正文的确定性机械检查。

用法：
  python 检查/确定性行文检查.py 草稿.txt
  cat 草稿.txt | python 检查/确定性行文检查.py -

本工具只做机械检查。语义审计仍然必须执行。
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

HARD = {"中文冒号": "：", "中文分号": "；"}
RISK_PHRASES = [
    "这就引出了", "基于上述分析", "由此需要进一步讨论", "那么，一个自然的问题是",
    "下面进一步讨论", "值得注意的是", "需要指出的是", "并不", "并非",
    "不能简单地认为", "打开黑箱", "揭开面纱", "理论拼图", "理论闭环",
]

def read_text(source: str) -> str:
    if source == "-": return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8")

def main() -> int:
    parser = argparse.ArgumentParser(description="检查中文正式论文候选文本中的硬标点与高风险模板词")
    parser.add_argument("source", help="UTF-8 文本文件，或使用 - 从标准输入读取")
    args = parser.parse_args()
    text = read_text(args.source)
    hard = {name: text.count(token) for name, token in HARD.items()}
    risk = {phrase: text.count(phrase) for phrase in RISK_PHRASES if phrase in text}
    result = {
        "硬规则命中": hard,
        "高风险短语命中": risk,
        "硬规则通过": all(v == 0 for v in hard.values()),
        "说明": "高风险短语命中需要进一步做语义功能审计，不能自动判定失败。",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["硬规则通过"] else 2

if __name__ == "__main__": raise SystemExit(main())
