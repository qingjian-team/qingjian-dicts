# 笔顺数据

[`official/chars/stroke-order`](../../chars/stroke-order/README.md) 的上游：汉字笔画排序数据库，按国标《通用规范汉字笔顺规范》（GF 0023—2020）整理，29,167 字。

| 项 | 内容 |
| --- | --- |
| 作者 | takushun-wu |
| 仓库 | <https://github.com/takushun-wu/han-ideographs-stroke-order> |
| 版本 | 提交 `9fda75e04642ea9aec17afa0434c91b2fd6a90df`（2026-11-07） |
| 许可 | CC0 1.0，原文见 `LICENSE` |
| `order.tsv` | 原样收录，SHA-256 `6fd0eb71a25d9e5387702a523df2e14312fd8f853d8a321ed7dc0f1db2c9e169` |

`order.tsv` 每行：排序序号、字、Unicode 编码、笔画数、笔顺（1 横 / 2 竖 / 3 撇 / 4 点与捺 / 5 折）、GB 字形的笔顺与序号（与主要字形不同时才有，不用）。竖钩归竖，提归横。

## 生成

生成工具在输入法仓库（[qingjian-team/qingjian](https://github.com/qingjian-team/qingjian)），在输入法仓库根目录跑，本仓库与它放在同一级目录：

```bash
cargo run --release -p qingjian-dict-convert -- stroke --output ../qingjian-dicts/official/chars/stroke-order/stroke-order.tsv
```

收哪些字由 `--filter` 定，缺省是通用规范字表、繁体拆字表与部件别名表（输入法仓库的 `parts.tsv`）；繁体字形按繁简索引并到简体字上，通用规范字表里被并走的字补在末尾，第三列标 `aux`，只给辅码用。

## 更新

换新版本：下载新的 `order.tsv`，改上表的提交号与 SHA-256，重新生成，再升 `official/chars/stroke-order` 与 `official/codes/stroke` 两本的版本。发现笔顺错误先报给上游。
