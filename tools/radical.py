#!/usr/bin/env python3
"""从拆字表（official/chars/chaizi）生成部首码表（official/codes/radical/table.tsv）。

取码规则与问字模式一致：
- 第一块部件就是部首，码是它的读音首字母（ASCII a-z）；
- 有几种拆法取第一种，取第 4 列（拆法读音）第一组的首字母；缺项不收；
- 只收 official/chars/stroke-order/stroke-order.tsv 里的字，按它排。

    python3 tools/radical.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAIZI = ROOT / "official/chars/chaizi/chaizi.tsv"
ORDER = ROOT / "official/chars/stroke-order/stroke-order.tsv"
OUT = ROOT / "official/codes/radical/table.tsv"


def initials(path: Path) -> dict[str, str]:
    table: dict[str, str] = {}
    for line in path.read_text("utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) < 4:
            continue
        char = fields[0].strip()
        first = fields[3].strip().split(" ")[0] if fields[3].strip() else ""
        if char and first and first[0].isascii() and first[0].isalpha():
            table.setdefault(char, first[0].lower())
    return table


def main() -> None:
    table = initials(CHAIZI)
    order = [
        line.split("\t")[0]
        for line in ORDER.read_text("utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    lines = ["# 字\t部首读音首字母（由 tools/radical.py 生成，勿手改）"]
    lines += [f"{char}\t{table[char]}" for char in order if char in table]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{OUT.relative_to(ROOT)}: {len(lines) - 1} 字（拆字表 {len(table)} 字）")


if __name__ == "__main__":
    main()
