# 笔画

随输入法安装的辅码码表：输入法里辅码选「笔画」时用它，按笔画筛候选。

笔顺取自 [`official/chars/stroke-order`](../../chars/stroke-order/README.md)，本目录不另存一份。
打包时按取码规则算成码表 `stroke.qj`：单字取前 4 笔加末笔，收哪些字看 `dict.toml` 的 `dictionary`（基础词库的常用单字表）。词不进码表，输入法运行时按每个字的首笔推导。

笔顺数据由 takushun-wu 的 [han-ideographs-stroke-order](https://github.com/takushun-wu/han-ideographs-stroke-order) 提供，CC0 1.0，原文见同目录 `LICENSE`。

## 重新生成

笔顺怎么改、怎么重新生成见 [`official/chars/stroke-order`](../../chars/stroke-order/README.md)。笔顺或常用单字表改了，这本要升版本重新发版，编码才跟上；基础词库增删多字词不用。
