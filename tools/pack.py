#!/usr/bin/env python3
"""把一本或几本词库打成 Release 附件：`dist/<id>-v<版本>/` 下的数据包与 `manifest.json`，再更新 index.json。

    python3 tools/pack.py official/lexicon/zh/domains/medicine official/lexicon/zh/general
    QINGJIAN_DICT_CONVERT=/path/to/qingjian-dict-convert python3 tools/pack.py …

`.qj` 由输入法仓库的 dict-convert 生成（缺省 ../ime/target/release/qingjian-dict-convert，
先在 ime 里 `cargo build --release -p qingjian-dict-convert`），元数据取 dict.toml：名字、许可、作者、主页、版本。
数据包一律是 `<id>.qjz`（压缩的 .qj）。
manifest.json 与模型仓库的同一个格式（archive + parts），输入法的下载代码两边共用；词库压完都不到 95MB，只有一块。
平时不用手动跑：合进 main 后发版 workflow 调 tools/release.py 打包发版。
"""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CONVERT = Path(os.environ.get("QINGJIAN_DICT_CONVERT", ROOT.parent / "ime/target/release/qingjian-dict-convert"))

# Gitee 单个附件的上限留出余量；超了要像模型仓库那样切块
PART_LIMIT = 95 * 1000 * 1000

# 原样发 TSV、不打成 .qj 的类别
PLAIN_KINDS = ("reigns", "chars")

# 笔顺表写键位（h s p n z），dict-convert 的 pack codes 读数字写法
STROKE_DIGITS = str.maketrans("hspz", "1235")

sys.path.insert(0, str(ROOT / "tools"))
import index  # noqa: E402


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def stroke_digits(source: Path, stage: Path) -> Path:
    """把笔顺表转成 pack codes 读的 `字\\t数字笔顺`。"""
    out = stage / "stroke-digits.tsv"
    with out.open("w", encoding="utf-8", newline="\n") as file:
        for line in source.read_text("utf-8").splitlines():
            if line and not line.startswith("#"):
                char, strokes = line.split("\t")[:2]
                file.write(f"{char}\t{strokes.translate(STROKE_DIGITS)}\n")
    return out


def build_qj(directory: Path, meta: dict, stage: Path) -> Path:
    if meta["kind"] in PLAIN_KINDS:
        out = stage / f"{meta['id']}.tsv"
        shutil.copyfile(directory / meta["files"][0], out)
        return out
    if not CONVERT.is_file():
        sys.exit(f"找不到 dict-convert：{CONVERT}")
    if meta.get("format", "tsv") != "tsv" or not meta.get("files"):
        sys.exit(f"{directory}: 只能打 format = \"tsv\"、数据放在本目录（files）的词库")
    inputs = [str(directory / name) for name in meta["files"]]
    common = [
        "--name", meta["name"],
        "--license", meta["license"],
        "--attribution", "、".join([meta["author"]["name"], *meta.get("credits", [])]),
        "--source", meta.get("homepage", ""),
        "--data-version", meta["version"],
    ]
    kind = meta["kind"]
    if kind in ("base", "extra"):
        args, out = ["pack", "dict", "--input", *inputs], stage / "dict.qj"
    elif kind == "glossary":
        language = meta["language"]
        args, out = ["pack", "glossary", "--language", language, "--input", inputs[0]], stage / f"glossary-{language}.qj"
    elif kind == "wordlist":
        out = stage / f"{meta['id']}.qj"
        args = ["pack", "wordlist", "--input", inputs[0], "--output", str(out)]
    elif kind == "scheme":
        out = stage / f"{meta['id']}.qj"
        args = ["pack", "codetable", "--input", inputs[0], "--output", str(out), "--description", meta["description"]]
    elif kind == "codes":
        out = stage / f"{meta['id']}.qj"
        dictionary = directory / meta["dictionary"]
        if dictionary.name == "dict.toml":
            dict_meta = tomllib.loads(dictionary.read_text("utf-8"))
            merged_dict = stage / "codes-dict.tsv"
            with merged_dict.open("w", encoding="utf-8", newline="\n") as out_tsv:
                for rel in dict_meta.get("files") or []:
                    for line in (dictionary.parent / rel).read_text("utf-8").splitlines():
                        if line and not line.startswith("#"):
                            out_tsv.write(line + "\n")
            dictionary = merged_dict
        args = ["pack", "codes", "--stroke", str(stroke_digits(Path(inputs[0]), stage)), "--dict", str(dictionary), "--output", str(out)]
    elif kind == "pronunciation":
        out = stage / f"{meta['id']}.qj"
        args = ["pack", "pronunciations", "--input", inputs[0], "--output", str(out)]
    else:
        sys.exit(f"{directory}: kind = {kind} 不发 Release")
    subprocess.run([str(CONVERT), "--out-dir", str(stage), *args, *common], check=True)
    return out


def pack(directory: Path) -> Path:
    meta = tomllib.loads((directory / "dict.toml").read_text("utf-8"))
    tag = f"{meta['id']}-v{meta['version']}"
    out = DIST / tag
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as stage_name:
        stage = Path(stage_name)
        qj = build_qj(directory, meta, stage)
        target = out / f"{meta['id']}.qjz"
        if meta["kind"] in PLAIN_KINDS:
            # 纯文本表，不是 .qj 词库：直接 gzip 成 .qjz，qj_format 记 0；输入法按 kind 当 TSV 解开。
            with qj.open("rb") as source, target.open("wb") as raw:
                with gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0) as packed:
                    shutil.copyfileobj(source, packed)
            qj_format = 0
        else:
            subprocess.run([str(CONVERT), "--out-dir", str(stage), "qjz", str(qj)], check=True)
            qj.with_suffix(".qjz").replace(target)
            with gzip.open(target, "rb") as file:
                header = file.read(12)
            qj_format = int.from_bytes(header[8:10], "little")
    if target.stat().st_size > PART_LIMIT:
        sys.exit(f"{directory}: 压完 {target.stat().st_size} 字节，超过一块的上限，要先补上切块")
    piece = {"bytes": target.stat().st_size, "sha256": sha256(target)}
    manifest = {
        "dict": meta["id"],
        "version": meta["version"],
        "tag": tag,
        "qj_format": qj_format,
        "archive": piece,
        "parts": [{"name": target.name, **piece}],
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"{tag}: {piece['bytes']} 字节")
    return out


def main(args: list[str]) -> int:
    if not args:
        sys.exit(__doc__)
    for name in args:
        pack((ROOT / name).resolve())
    return index.main([])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
