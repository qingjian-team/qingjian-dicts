# 笔顺表

单字的标准笔顺，按国标《通用规范汉字笔顺规范》（GF 0023—2020）。**笔顺只有这一份**：问字模式（`u` 加笔顺）直接读它，辅码的笔画码表（[`official/codes/stroke`](../../codes/stroke/README.md)）打包时从它算。

## 格式

`stroke-order.tsv`，制表符分隔，无表头：

| 列 | 内容 |
| --- | --- |
| 1 | 字 |
| 2 | 笔顺：`h` 横（含提）/ `s` 竖（含竖钩）/ `p` 撇 / `n` 点与捺 / `z` 折 |
| 3 | 可空；写 `aux` 的只给辅码用，问字模式不出这个字 |

`aux` 的几行在文件末尾，都是繁简索引（[`fanjian_suoyin.txt`](../../upstream/chaizi/fanjian_suoyin.txt)）里列为繁体字形的字，问字模式把它们并到简体字上（`瞭` → `了`）。

## 来源与许可

由 takushun-wu 的 [han-ideographs-stroke-order](https://github.com/takushun-wu/han-ideographs-stroke-order)（CC0 1.0，原文见 `LICENSE`）筛出，不手改。固定的版本、重新生成与更新办法见 [`official/upstream/stroke`](../../upstream/stroke/README.md)。
