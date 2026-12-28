#!/usr/bin/env python3
"""从拆字表（official/chars/chaizi）生成首部件码表（official/codes/first-component/table.tsv）。

取码规则：
- 码是拆字第一块读音的首字母（ASCII a-z）；第一块不一定是部首：到 取 至、期 取 其；
- 有几种拆法取第一种，取第 4 列（拆法读音）第一组的首字母；
- 拆不开、或第一块没有读音的字（一、马、以），用它自己最常用读音的首字母；字表里也没有读音的不收；
- 只收 official/chars/stroke-order/stroke-order.tsv 里的字，按它排。

    python3 tools/first_component.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAIZI = ROOT / "official/chars/chaizi/chaizi.tsv"
ORDER = ROOT / "official/chars/stroke-order/stroke-order.tsv"
READINGS = ROOT / "official/lexicon/zh/base/words/chars/standard.tsv"
OUT = ROOT / "official/codes/first-component/table.tsv"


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


def own_initials(path: Path) -> dict[str, str]:
    """字 → 最常用读音的首字母。"""
    best: dict[str, tuple[int, str]] = {}
    for line in path.read_text("utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        char, reading, frequency = line.split("\t")[:3]
        if reading[0].isascii() and int(frequency) > best.get(char, (-1, ""))[0]:
            best[char] = (int(frequency), reading[0])
    return {char: initial for char, (_, initial) in best.items()}


def main() -> None:
    components = initials(CHAIZI)
    table = own_initials(READINGS) | components
    order = [
        line.split("\t")[0]
        for line in ORDER.read_text("utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    lines = ["# 字\t首部件读音首字母（由 tools/first_component.py 生成，勿手改）"]
    lines += [f"{char}\t{table[char]}" for char in order if char in table]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{OUT.relative_to(ROOT)}: {len(lines) - 1} 字（其中拆字表 {sum(char in components for char in order)} 字）")


if __name__ == "__main__":
    main()
