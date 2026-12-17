# 第三方素材与许可说明

Qure 图标库以资源共享与学习交流为目的分发，请勿用于商业用途。本仓库的图标集由多个来源的素材组成，各项素材继续适用其原有许可，**不以单一许可覆盖整个图标集**。

## 本仓库同步来源

| 同步内容 | 上游来源 | 许可与说明 |
| --- | --- | --- |
| `IconSet/Color/svg`、`IconSet/Color/png` | [aaANDkk/Qure_Style_SVG](https://github.com/aaANDkk/Qure_Style_SVG) 的 `icon/svg/common`、`icon/png/common` | 多许可组件的图标集，见[下表](#图标集组件来源与许可)；上游声明原文保留在 [licenses/Qure_Style_SVG-THIRD_PARTY_NOTICES.md](licenses/Qure_Style_SVG-THIRD_PARTY_NOTICES.md) |
| `IconSet/region-flags` | [googlefonts/noto-emoji](https://github.com/googlefonts/noto-emoji) 的 `third_party/region-flags/svg` | 旗帜取自 Wikipedia，已核验为公有领域（Public Domain）或依法不受版权保护；上游说明见 [licenses/region-flags-LICENSE.txt](licenses/region-flags-LICENSE.txt) |

## 本地补充图标

以下图标不来自上游镜像，由本仓库手工维护：文件名登记在 [sync-icons](.github/workflows/sync-icons.yml) 的 `LOCAL_ICONS` 中，每周同步时不会被镜像删除逻辑移除。它们补齐了规则配置里引用、但图标集缺失的图标。

| 图标 | 用途 | 来源 |
| --- | --- | --- |
| `IconSet/Color/png/Clock.png`、`IconSet/Color/svg/Clock.svg` | 「⏰ 时间校准」策略组 | [googlefonts/noto-emoji](https://github.com/googlefonts/noto-emoji) 的 `2D/png/512/emoji_u23f0.png`、`2D/svg/emoji_u23f0.svg`（⏰ U+23F0） |
| `IconSet/Color/png/LocalLAN.png`、`IconSet/Color/svg/LocalLAN.svg` | 「🕸️ 局域网服务」策略组 | 同上，`emoji_u1f578`（🕸️ U+1F578） |
| `IconSet/Color/png/AI-Oversea.png`、`IconSet/Color/svg/AI-Oversea.svg` | 「🤖 AI-Oversea」策略组 | 同上，`emoji_u1f916`（🤖 U+1F916） |

PNG 统一缩放为图标包标准的 288×288 画布，SVG 原样复制。

noto-emoji 的许可在上游有过变化：仓库 `LICENSE` 自 2024-07（提交 `254596e5f`）起为 SIL Open Font License 1.1，而 README 仍称图像资源适用 Apache License 2.0。两种原文都已归档，再分发时请一并保留：[OFL-1.1](licenses/noto-emoji-2D-OFL-1.1.txt)、[Apache-2.0](licenses/noto-emoji-2D-Apache-2.0.txt)。

## 图标集组件来源与许可

以下根据上游 [aaANDkk/Qure_Style_SVG](https://github.com/aaANDkk/Qure_Style_SVG) 的 [THIRD_PARTY_NOTICES.md](https://github.com/aaANDkk/Qure_Style_SVG/blob/main/THIRD_PARTY_NOTICES.md) 整理；各项素材继续适用原有许可。

| 来源 | 使用范围与说明 | 保留的许可文本 |
| --- | --- | --- |
| [Koolson/Qure](https://github.com/Koolson/Qure) | 视觉风格及部分图标参考、矢量重绘；保留 Koolson 署名，学习交流，不用于商业盈利 | [原始来源记录](licenses/geometry-and-qure.txt) |
| [lipis/flag-icons](https://github.com/lipis/flag-icons) | 部分旗帜几何轮廓，MIT | [来源与许可](licenses/geometry-and-qure.txt) |
| [HatScripts/circle-flags](https://github.com/HatScripts/circle-flags) | 部分地区旗帜图案与图形素材，MIT | [MIT](licenses/CircleFlags-MIT.txt) |
| [phamfoo/figma-squircle](https://github.com/phamfoo/figma-squircle) | 连续圆角几何参考，MIT | [来源与许可](licenses/geometry-and-qure.txt) |
| [lobehub/lobe-icons](https://github.com/lobehub/lobe-icons) | 部分 AI 与品牌图标轮廓，MIT | [MIT](licenses/LobeIcons-MIT.txt) |
| [appshubcc/Bettbox](https://github.com/appshubcc/Bettbox) | 部分品牌内置 SVG 几何，如 Kraken、EHentai、V2EX 等，GPL-3.0 | [GPL-3.0](licenses/Bettbox-GPL-3.0.txt) |
| [simple-icons/simple-icons](https://github.com/simple-icons/simple-icons) | 部分品牌轮廓，包括 Docker、HBO、Binance、Messenger、Riot Games、Pixiv、eBay、Shopee、Wise、Threads 等，CC0 | [CC0](licenses/SimpleIcons-CC0.md) |
| [spothq/cryptocurrency-icons](https://github.com/spothq/cryptocurrency-icons) | Huobi 火焰轮廓，CC0 | [CC0](licenses/cryptocurrency-icons-CC0.md) |
| [bangumi/Bangumi-iOS](https://github.com/bangumi/Bangumi-iOS) | Bangumi 图标参考，MIT | [MIT](licenses/Bangumi-MIT.txt) |
| [chen08209/FlClash](https://github.com/chen08209/FlClash) | FlClash 标志参考，GPL-3.0 | [GPL-3.0](licenses/FlClash-GPL-3.0.txt) |
| [open-ani/animeko](https://github.com/open-ani/animeko) | Anime 图标采用原生启动标志作绘制参考 | [原项目](https://github.com/open-ani/animeko) |
| [Unicode CLDR](https://github.com/unicode-org/cldr-json) | 地区中文名称参考 | [原项目](https://github.com/unicode-org/cldr-json) |

### GPL-3.0 图标

来自 [appshubcc/Bettbox](https://github.com/appshubcc/Bettbox)（上游列举 `Kraken`、`EHentai`、`V2EX` 等）与 [chen08209/FlClash](https://github.com/chen08209/FlClash)（`FlClash`）的图标受 GPL-3.0 约束。当前已镜像的对应文件为 `IconSet/Color/png/` 与 `IconSet/Color/svg/` 下的 `Kraken`、`EHentai`、`V2EX`、`FlClash`。再分发这些图标时请遵守 GPL-3.0，并保留 [licenses/Bettbox-GPL-3.0.txt](licenses/Bettbox-GPL-3.0.txt) 与 [licenses/FlClash-GPL-3.0.txt](licenses/FlClash-GPL-3.0.txt)。

## 品牌与商标

品牌名称、商标与标志属于各自权利人。第三方许可不表示品牌方对本项目的认可或授权背书。

## 许可文本

`licenses/` 目录保存上游组件的许可原文及上游声明，由 [sync-icons](.github/workflows/sync-icons.yml) 工作流随图标同步更新，请勿手动修改；其中 `noto-emoji-2D-*` 是本地补充图标的许可，同步时会被保留。
