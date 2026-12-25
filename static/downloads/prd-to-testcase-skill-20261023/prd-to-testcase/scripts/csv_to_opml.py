#!/usr/bin/env python3
import argparse
import csv
import re
from collections import OrderedDict
from pathlib import Path
from xml.sax.saxutils import escape


def parse_csv(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split_steps(text):
    if not text:
        return []
    text = text.replace("→", "\n")
    parts = re.split(r"(?:^|\n)\s*(\d+)\s*[.、．]\s*", text)
    results = []
    i = 1
    while i < len(parts):
        num = parts[i]
        content = parts[i + 1].strip() if i + 1 < len(parts) else ""
        if content:
            results.append(f"{num}. {content}")
        i += 2
    if not results and text.strip():
        results = [line.strip() for line in text.strip().split("\n") if line.strip()]
    return results


def split_expected(text):
    if not text:
        return []
    parts = re.split(r"(?:^|\n)\s*(\d+)\s*[.、．]\s*", text)
    results = []
    i = 1
    while i < len(parts):
        content = parts[i + 1].strip() if i + 1 < len(parts) else ""
        if content:
            results.append(content)
        i += 2
    if not results and text.strip():
        results = [line.strip() for line in text.strip().split("\n") if line.strip()]
    return results


def esc(value):
    return escape(str(value or "")).replace('"', "&quot;")


def map_directory(directory):
    """
    Map CSV 所属目录 to an OPML business-module path.
    Default behavior removes a leading version segment such as V1.133/.
    """
    directory = (directory or "未分类").strip('"').strip()
    parts = [part for part in directory.split("/") if part]
    if parts and parts[0].startswith("V"):
        parts = parts[1:]
    return parts or ["未分类"]


class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = OrderedDict()
        self.cases = []

    def get_or_create(self, path):
        if not path:
            return self
        key = path[0]
        if key not in self.children:
            self.children[key] = TreeNode(key)
        return self.children[key].get_or_create(path[1:])

    def add_case(self, case):
        self.cases.append(case)


def render_case(case, pad):
    lines = []
    name = case.get("用例名称", "")
    steps = split_steps(case.get("执行步骤", ""))
    expected = split_expected(case.get("预期结果", ""))
    lines.append(f'{pad}<outline text="{esc(name)}">')
    if steps:
        lines.append(f'{pad}  <outline text="操作步骤">')
        for step in steps:
            lines.append(f'{pad}    <outline text="{esc(step)}"/>')
        lines.append(f"{pad}  </outline>")
    if expected:
        lines.append(f'{pad}  <outline text="预期结果">')
        for item in expected:
            lines.append(f'{pad}    <outline text="{esc(item)}"/>')
        lines.append(f"{pad}  </outline>")
    lines.append(f"{pad}</outline>")
    return lines


def render_outline(node, indent=0):
    lines = []
    pad = "  " * indent
    for child_name, child_node in node.children.items():
        lines.append(f'{pad}<outline text="{esc(child_name)}">')
        case_pad = "  " * (indent + 1)
        for case in child_node.cases:
            lines.extend(render_case(case, case_pad))
        lines.extend(render_outline(child_node, indent + 1))
        lines.append(f"{pad}</outline>")
    return lines


def build_opml(rows, title):
    root = TreeNode(title)
    for row in rows:
        path = map_directory(row.get("所属目录", "未分类"))
        root.get_or_create(path).add_case(row)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<opml version="2.0">',
        "  <head>",
        f"    <title>{esc(title)}</title>",
        "  </head>",
        "  <body>",
        f'    <outline text="{esc(title)}">',
        *render_outline(root, indent=3),
        "    </outline>",
        "  </body>",
        "</opml>",
    ]
    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(description="Convert testcase CSV to all/smoke OPML files.")
    parser.add_argument("--csv", default="testcases_all.csv", help="Merged testcase CSV path.")
    parser.add_argument("--all-output", default="testcases_all.opml", help="All-cases OPML output path.")
    parser.add_argument("--smoke-output", default="testcases_smoke.opml", help="Smoke OPML output path.")
    parser.add_argument("--all-title", required=True, help="Title for the all-cases OPML.")
    parser.add_argument("--smoke-title", required=True, help="Title for the smoke OPML.")
    return parser.parse_args()


def main():
    args = parse_args()
    rows = parse_csv(args.csv)
    smoke = [row for row in rows if "SMOKE" in (row.get("标签") or "").upper()]

    Path(args.all_output).write_text(build_opml(rows, args.all_title), encoding="utf-8")
    Path(args.smoke_output).write_text(build_opml(smoke, args.smoke_title), encoding="utf-8")

    print(f"全量: {len(rows)} 条 -> {args.all_output}")
    print(f"冒烟: {len(smoke)} 条 -> {args.smoke_output}")


if __name__ == "__main__":
    main()
