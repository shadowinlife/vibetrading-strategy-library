#!/usr/bin/env python3
"""Generate docs/strategy-list.md from index.json (machine-generated, do not hand-edit).

Run `python3 library.py index` first; this script only reads the index and writes
the holdings list. Pure standard library. Exit non-zero if index is missing.
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TYPE_ORDER = (("strategy", "策略（st-）"), ("knowledge", "先验知识（kn-）"), ("indicator", "指标（in-）"))
COLUMNS = ("id", "标题", "状态", "市场", "频率", "完善度", "标签", "文件")


def cell(value: object) -> str:
    if value is None:
        return "-"
    if isinstance(value, list):
        return ", ".join(str(v) for v in value) if value else "-"
    return str(value).replace("|", "\\|")


def table(entries: list[dict]) -> list[str]:
    lines = ["| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    for e in entries:
        row = [
            e["id"], e["title"], e["status"], cell(e.get("markets")),
            cell(e.get("frequency")), cell(e.get("completeness")), cell(e.get("tags")), e["path"],
        ]
        lines.append("| " + " | ".join(cell(v) for v in row) + " |")
    return lines


def main() -> int:
    index_path = REPO_ROOT / "index.json"
    if not index_path.is_file():
        print("index.json not found; run 'python3 library.py index' first", file=sys.stderr)
        return 1
    data = json.loads(index_path.read_text(encoding="utf-8"))
    entries = data["entries"]
    status_counts: dict[str, int] = {}
    for e in entries:
        status_counts[e["status"]] = status_counts.get(e["status"], 0) + 1

    out = [
        "# 持有策略列表（生成文件，勿手编）",
        "",
        f"生成日期：{datetime.date.today().isoformat()} ｜ 来源：index.json（{data['count']} 条）｜ 生成器：scripts/gen_strategy_list.py",
        "",
        "状态分布：" + "；".join(f"{k} {v}" for k, v in sorted(status_counts.items())),
        "",
        "引用纪律：candidate/research_only 必须标注「未验证，仅供参考」；validated 以条目 evidence 为准；rejected 不得作决策依据；blocked 说明缺口。详见 schema.md 与 skills/strategy-library/SKILL.md。",
        "",
    ]
    for type_key, heading in TYPE_ORDER:
        group = [e for e in entries if e["type"] == type_key]
        out.append(f"## {heading}（{len(group)} 条）")
        out.append("")
        out.extend(table(group))
        out.append("")

    dest = REPO_ROOT / "docs" / "strategy-list.md"
    dest.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {dest} ({len(entries)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
