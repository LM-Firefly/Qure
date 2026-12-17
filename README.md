# Qure

![Qure Logo](https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/Qure_Logo.png)

Qure 是一套专为 [Quantumult X](https://github.com/crossutility/Quantumult-X/) 策略组设计的图标库：彩色 PNG / SVG 图标与地区旗帜，通过图标库 JSON 订阅使用，并随仓库自动更新。

## 目录结构

| 路径 | 内容 |
| --- | --- |
| `IconSet/Color/png/` | 彩色图标 PNG（2000+） |
| `IconSet/Color/svg/` | 彩色图标 SVG（与 PNG 同名成套） |
| `IconSet/region-flags/` | 地区旗帜 SVG（350+） |
| `Gallery/` | 图标库订阅 JSON 与预览图 |
| `licenses/` | 第三方许可文本与上游声明 |

## 图标库订阅

| 图标库 | 订阅地址 |
| --- | --- |
| Qure Color（PNG） | https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureColor.json |
| Qure Color (SVG) | https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureColor-Svg.json |
| Qure Region Flags（地区旗帜） | https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureRegionFlags.json |

将订阅地址填入 Quantumult X 的图标库（或其它支持同格式的工具）即可浏览并同步更新。单个图标也可用直链引用：

```text
https://raw.githubusercontent.com/LM-Firefly/Qure/main/IconSet/Color/png/<图标名>.png
```

## 自动同步

图标与第三方许可文本每周由 GitHub Actions 工作流 [sync-icons](.github/workflows/sync-icons.yml) 从上游镜像（上游删除的文件会一并移除），并重建订阅 JSON 与预览图：

| 同步目标 | 上游来源 |
| --- | --- |
| `IconSet/Color/svg`、`IconSet/Color/png` | [aaANDkk/Qure_Style_SVG](https://github.com/aaANDkk/Qure_Style_SVG) 的 `icon/svg/common`、`icon/png/common` |
| `IconSet/region-flags` | [googlefonts/noto-emoji](https://github.com/googlefonts/noto-emoji) 的 `third_party/region-flags/svg` |
| `licenses/` | 上述上游的 `licenses/`、`THIRD_PARTY_NOTICES.md` 与 `third_party/region-flags/LICENSE` |

同步后由 [complete-viewbox.py](.github/scripts/complete-viewbox.py) 为 `IconSet/region-flags` 中缺少 `viewBox` 的旗帜按 `width`/`height` 补全等值 viewBox（坐标系与渲染结果不变，仅使图标可随容器缩放）。

`Gallery/` 下的订阅 JSON 由 [generate-galleries.py](.github/scripts/generate-galleries.py) 依据目录内容生成，各列表预览图由 [generate-previews.py](.github/scripts/generate-previews.py) 依据订阅 JSON 生成，无需手动维护。

少数图标不属于上游镜像，而是本地补充（文件名登记在 [sync-icons](.github/workflows/sync-icons.yml) 的 `LOCAL_ICONS`，同步时保留）：`Clock`（⏰ 时间校准）、`LocalLAN`（🕸️ 局域网服务）与 `AI-Oversea`（🤖 AI-Oversea），取自 noto-emoji 的 2D emoji 资源，来源与许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 效果预览

![Preview](https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureColor_Preview.png)

其它列表预览：[QureColor-Svg](https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureColor-Svg_Preview.png) · [QureRegionFlags](https://raw.githubusercontent.com/LM-Firefly/Qure/main/Gallery/QureRegionFlags_Preview.png)

## 许可

Qure 仅用于资源共享与学习交流，请勿用于商业用途。图标集由多种许可的组件构成，各组件继续适用原有许可，不以单一许可覆盖全部内容：

- **MIT**：flag-icons、circle-flags、lobe-icons、figma-squircle、Bangumi-iOS 等
- **CC0**：simple-icons、cryptocurrency-icons 等
- **GPL-3.0**：来自 Bettbox 的个别图标（如 `Kraken`、`EHentai`、`V2EX`）与 `FlClash`，再分发时请遵守 GPL-3.0 并保留许可文本
- **公有领域**：`IconSet/region-flags/` 地区旗帜，取自 googlefonts/noto-emoji，核验为公有领域或不受版权保护
- **OFL-1.1 / Apache-2.0**：本地补充的 noto-emoji 2D emoji 图标（`Clock`、`LocalLAN`），上游许可状态存在歧义，两种原文均已归档
- **保留署名 / 非商业**：Koolson/Qure 重绘参考部分，保留 Koolson 署名，学习交流、不用于商业盈利

完整来源、品牌商标说明与各许可原文见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 与 [`licenses/`](licenses/)。

## 免责声明

1. Qure 项目内所涉及图标、LOGO 仅为资源共享、学习参考之目的，不保证其合法性、正当性、准确性；切勿使用 Qure 项目做任何商业用途或牟利。
2. 遵循避风港原则，若有图片和内容侵权，请在 Issues 告知，核实后删除，其版权均归原作者及其网站所有。
3. 本人不对任何内容承担任何责任，包括但不限于任何内容错误导致的任何损失、损害。
4. 其它人通过任何方式登陆本网站或直接、间接使用 Qure 项目相关资源，均应仔细阅读本声明，一旦使用、转载 Qure 项目任何相关教程或资源，即被视为您已接受此免责声明。

## 致谢

- [Koolson/Qure](https://github.com/Koolson/Qure) — Qure 原项目
- [aaANDkk/Qure_Style_SVG](https://github.com/aaANDkk/Qure_Style_SVG) — 图标源
- [googlefonts/noto-emoji](https://github.com/googlefonts/noto-emoji) — 地区旗帜源

转载请注明出处，谢谢！
