# 首部件

辅码用的首部件码表：单字取拆字第一块读音的首字母（你 → 人 → `r`），词由输入法按单字推导。
第一块不一定是部首：「到」取「至」（`z`），「期」取「其」（`q`）。拆不开、或第一块没有读音的字用它自己读音的首字母（马 → `m`、一 → `y`）。

- `table.tsv`：`字\t首字母`，由 `tools/first_component.py` 从 `official/chars/chaizi/chaizi.tsv`
  与 `official/chars/stroke-order/stroke-order.tsv` 生成，
  独体字的读音取自 `official/lexicon/zh/base/words/chars/standard.tsv`；两边都没有读音的字不出码。
- 数据来源：開放詞典網《漢語拆字字典》（CC BY 3.0，http://kaifangcidian.com/），
  许可原文见同目录 `LICENSE`；字表与字序来自 `official/chars/stroke-order`。
- 重新生成：`python3 tools/first_component.py`；拆字表或字表变了要升 `dict.toml` 的版本。

`dict.toml` 里的 `codes = "letters"` 告诉 `tools/pack.py` 这一列已经是字母，不走笔画键位转换。
