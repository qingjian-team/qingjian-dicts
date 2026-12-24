# 笔画

随输入法安装的辅码码表：输入法里辅码选「笔画」时用它，按笔画筛候选。

笔顺取自 [`official/chars/stroke-order`](../../chars/stroke-order/README.md)，本目录不另存一份。
打包时按取码规则算成码表 `stroke.qj`：单字取前 4 笔加末笔，词取每个字的首笔，词表用 `dict.toml` 的 `dictionary`，有字不在笔顺表里的词跳过。

笔顺数据由 takushun-wu 的 [han-ideographs-stroke-order](https://github.com/takushun-wu/han-ideographs-stroke-order) 提供，CC0 1.0，原文见同目录 `LICENSE`。

## 重新生成

笔顺怎么改、怎么重新生成见 [`official/chars/stroke-order`](../../chars/stroke-order/README.md)。笔顺改了或基础词库加了词，这本要升版本重新发版，编码才跟上。
