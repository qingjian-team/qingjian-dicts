# 部首

辅码用的部首码表：单字取第一块部件（部首）的读音首字母，词由输入法按单字推导。

- `table.tsv`：`字\t首字母`，由 `tools/radical.py` 从 `official/chars/chaizi/chaizi.tsv`
  与 `official/chars/stroke-order/stroke-order.tsv` 生成，共 17,275 字；拆字表第一块部件读音的第 4 列缺项的字不出码。
- 数据来源：開放詞典網《漢語拆字字典》（CC BY 3.0，http://kaifangcidian.com/），
  许可原文见同目录 `LICENSE`；字表与字序来自 `official/chars/stroke-order`。
- 重新生成：`python3 tools/radical.py`；拆字表或字表变了要升 `dict.toml` 的版本。

## 打包

`kind = "codes"`，`codes = "letters"` 告诉 `tools/pack.py` 这列已经是单个小写字母，不走笔画键位转换；
`pack codes` 仍按 `dictionary` 算词的码并把名称、许可、署名、来源写进 `.qj` 元数据。
