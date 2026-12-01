# MatchCore org 标识构造卡

- 产品 / 稳定 ID：MatchCore（org / 母品牌） / `matchcore-org`
- 版本：1.0.0（2026-12-02）
- 规范：`HA/design/brand/LOGO-SPEC-20261202.md`
- 资产根目录（canonical）：`matchcore/MatchCore-Portal/brand/`
- 状态：资产已生成；产品/品牌/法务审批未完成（见 §8）

## 1. 身份

- **一句话想法（9 字）**：两翼合拢，锁住核心。
- **识别锚点（轮廓）**：两侧相向的方括弧轮廓，向中央的方核收拢；读作“对阵签表的两翼汇入决赛核心”，不是代码语法括号。
- **符号/字标策略**：符号优先（favicon、头像、启动器图标先立符号）；字标承担完整名称。
- 最长名称：`MatchCore`（9 个拉丁字母）。
- 最小使用表面：16px favicon / 24px 头像 / 64px 竖版。
- 主要使用场景：门户页头、登录/账户页、启动器启动屏、文档站、赛事转播角标、GitHub 组织头像。

### 1.1 品牌关系（与 MatchCore Arena）

**MatchCore 是母品牌 / org 身份；MatchCore Arena 是子品牌 / 竞技产品。**

仓库证据：

- `MatchCore-Portal/src/site.ts` 以 `projectName: 'MatchCore'` 描述平台，两个落地入口（MatchCore Arena、Armorial）都挂在同一 MatchCore 站点下。
- `MatchCore-Portal/src/i18n/common.json`：站点与页脚品牌名为 “MatchCore”。
- `MatchCoreArena-Client/README.md`：MatchCore Arena 自我介绍为 MatchCore 平台的竞技体验。
- `MatchCoreArena-Client/brand/`：Arena 已按同一规范交付 1.0.0，字标为 `ARENA`。

并排语义：org 标识承载 `MatchCore`，Arena 标识承载 `ARENA`，并排自然读作 “MatchCore Arena”，不重复母品牌名。

**锚点不撞车**：org 用「两侧相向方括弧（90° 正交）+ 中央实心方核」；Arena 用「两侧 45° 斜臂交锋 + 中央负形菱形留白」。两者不共享主轮廓、不共享字母形、不共享负形位置。org 主色 `#4F46E5`（indigo），Arena 主色 `#E94560`（red），同屏可区分。

## 2. 气质坐标（1–5）

| 轴 | 分数 | 说明 |
| --- | --- | --- |
| 几何度 | 1 | 严格正交、90° 构造、20U 网格 |
| 密度 | 4 | 笔画重（80U），覆盖率高 |
| 开放度 | 4 | 中央留出 60U 通道与方核间隙 |
| 温度 | 2 | 冷色、无强调色、克制 |
| 动静 | 1 | 完全轴对称、静态 |

## 3. 构造

| 项 | 值 |
| --- | --- |
| 主关键线 | 正方形 720 × 720 U |
| 次要关键线（如有） | 无（单关键线） |
| 图元数量 | 3（左括弧、右括弧、中央方核） |
| 主笔画 S（U） | 80（活区 10%，允许集合 40–80） |
| 圆角 R（U） | 40（仅外角；内角保持方角） |
| 最小特征 F（U） | 60（通道/负形开口），≥ 40 |
| 符号高 H（U） | 680 |
| 符号宽 W_sym（U） | 720 |
| 字标高 C（U） | 300 |
| H/C | 2.267（规范 1.6–2.4） |
| 间距 G（U） | 160 = 0.533C（规范 0.4–0.6C） |
| 竖版间距 Gs（U） | 120 = 0.4C（规范 0.3–0.5C） |
| 符号与字标共享参数 | 圆角 R=40、20U 网格、90° 角度族 |
| 留白单位 X | capHeight（C） |
| 留白值 | 1C = 300 U；数字端最小 4 px |

画布：1000 × 1000 U，原点左上，中心 (500,500)；构造网格 20 U；活区 800 × 800 U（100–900）。符号墨迹 x[140,860]、y[160,840]，全部落在活区内。

### 锁版画布

| 锁版 | 画布 W×H (U) | 公式 | 用法 |
| --- | --- | --- | --- |
| 横向 | 3160 × 680 | 720 + 160 + 2280 | 门户页头、文档、转播角标 |
| 竖版（stacked） | 2280 × 1120 | max(720,2280) × (680 + 120 + 300) | 登录页、启动屏、方形版位 |
| 仅符号 | 1000 × 1000（墨迹 720×680） | 母版 | 头像、favicon、应用图标 |

## 4. 光学修正记录

| 位置 | 原值 | 修正值 | 原因 |
| --- | --- | --- | --- |
| 括弧外角 8 处 | 方角 | R=40 U | 与字标定制 O 的 R=40 呼应，小尺寸避免尖角刺眼 |
| 括弧内角 | 方角 | 保持方角 | R=40 < S=80，按规范 §3.4.4 内角不跟随 |
| 字标 O 外廓 | 字体原圆角 | R=40 U 方环 | 建立“方核”语义，与小尺寸像素版一致 |
| 字标圆形字母下探 | 基线 | 下探 4.2 U 计入画布 | 避免叠加锁版裁切（未做几何缩放） |

无过冲；所有 M/L 锚点均为 20 U 整数倍，单次偏差 0 U。

## 5. 颜色

| 角色 | HEX | sRGB | CMYK（换算） | Pantone | 允许背景 |
| --- | --- | --- | --- | --- | --- |
| Primary / Core Indigo | `#4F46E5` | 79, 70, 229 | 65.5 / 69.4 / 0 / 10.2 | 未指定 | 白、paper、近黑 |
| Ink | `#121826` | 18, 24, 38 | 52.6 / 36.8 / 0 / 85.1 | 未指定 | 白、paper、50% 灰 |
| Paper | `#F5F7FA` | 245, 247, 250 | 2.0 / 1.2 / 0 / 2.0 | 未指定 | 近黑、50% 灰 |
| Accent | — | — | — | — | 不使用 |

印刷说明：

- **单色印刷版使用纯黑 K=100**（`mono-black` 的 PDF/EPS 输出 `#000000`），满足规范 §9.5.2；数字端 `mono-black` 仍用 Ink `#121826`，避免屏显死黑。
- 专色：1.0.0 不使用专色。若印厂要求专色，需品牌负责人选定 Pantone 后另出专色文件，不得用四色叠印冒充。
- CMYK 为 sRGB 换算近似值，非色彩管理打样值；正式印刷须按印厂 ICC 复核。

### 对比度与允许底色

| 变体 | 白 | 50% 灰 | 近黑 #111 |
| --- | --- | --- | --- |
| primary-color | 6.29 ✓ | 1.59 ✗ | 3.00 ✓ |
| mono-black | 17.73 ✓ | 4.49 ✓ | 1.06 ✗ |
| reverse-white | 1.07 ✗ | 3.68 ✓ | 17.59 ✓ |

规则：primary 不用于 50% 灰底；白/纸底用 primary 或 mono；深底用 reverse-white；灰底用 mono 或 reverse-white。

## 6. 尺寸与变体

| 项 | 值 |
| --- | --- |
| 横版最小 | 160 px 宽（印刷 40mm） |
| 横版小尺寸端（B 层） | 96 px 宽（C≈9.1px） |
| 竖版最小 | 64 px 宽（C≈8.4px） |
| 符号最小 | 24 px 高 |
| favicon | 16 px |
| 变体清单 | primary-color / mono-black / reverse-white |
| 动效 | 无 |

响应式分级（按渲染宽度）：

| 层级 | 宽度 | 锁版 |
| --- | --- | --- |
| A | ≥160 px | 横版 |
| B | 96–159 px | 横版等比缩放（C≥8px） |
| C | 64–95 px | 竖版 |
| D | 24–63 px | 仅符号 |
| E | 16–23 px | 专用像素重绘符号（非缩放） |
| F | <16 px | 仅保留 favicon 16px |

### 32px 家族记录（V22，只记录）

- 同屏样本：`matchcore-org-symbol-primary-color-32.png` 与 `matchcore-arena-symbol-primary-color-32.png`。
- org：两侧 90° 方括弧 + 中央实心方核，indigo。
- Arena：两侧 45° 斜臂 + 中央负形菱形留白，red。
- 结论：轮廓、负形、颜色三项均不同，32px 并排可区分。11 符号全家族评审仍 pending，不判定 V22 通过。

## 7. 文件清单

```
brand/
├── master/       3 个可编辑母版（matchcore-org-*-master.svg）
├── svg/          9 个变体（3 锁版 × 3 变体）
├── png/          57 个响应式 PNG（含 16/24/32 像素重绘）
├── favicon/      favicon.ico + matchcore-org-appicon-180 + maskable-192/512
├── print/        9 个 PDF（CMYK，mono=K100）+ 4 个 EPS
├── guides/       matchcore-org-clearspace.svg（X=C=300U）
├── scripts/      generate.py（复现资产）、check.py（V01–V24）
├── matchcore-org-manifest.json
├── matchcore-org-construction.md
├── matchcore-org-logo-checks.md
└── CHANGELOG.md
```

字标基字：**Noto Sans Condensed Black**（Version 2.015，Copyright 2022 The Noto Project Authors，**SIL Open Font License 1.1**），全部转曲，SVG 内无 `<text>`；仅把 “CORE” 的 O 定制为外圆角 40U、内方角的方形环。字标 cap 300U，墨迹宽 2269U，画布圆整 2280U。

命名遵循 `matchcore-org-{lockup}-{variant}[-{size}].{ext}`；母版以 `-master` 结尾；favicon/appicon/maskable 使用固定例外名。变更后必须重跑 `scripts/generate.py` 与 `scripts/check.py`。

## 8. 审批与已知限制

| 角色 | 姓名 | 日期 | 结论 |
| --- | --- | --- | --- |
| 产品 | 待指派 | — | pending |
| 设计 | 设计代理 | 2026-12-02 | 已按规范自检 |
| 品牌 | 待指派 | — | pending |
| 法务 | 待指派 | — | pending |

- 商标检索：**未执行**（V23 BLOCKED）。
- 物理打样：未执行；仅完成数字模拟与灰度检查（V21 BLOCKED）。
- 32px 家族相似性：仅与 Arena 并排记录，11 符号评审未完成（V22 RECORD）。
- 专色/Pantone：未选定；如印厂需要，须品牌负责人裁决。
- 交付前需由品牌负责人确认主色、命名与母/子品牌层级；由法务完成商标与字体使用复核。

## 9. 禁用

- 不得改为 45° 斜臂或中央负形菱形（Arena 的锚点）。
- 不得改圆角半径、笔画宽度或 60U 通道后继续使用同一识别。
- 不得拉伸、倾斜、加投影、描边、渐变、透明叠加。
- 不得在 50% 灰底使用 primary；不得在白底使用 reverse-white；不得在深底使用 mono-black。
- 不得把 16/24/32 px 版本用作矢量放大源；矢量请用 master。
- 不得移除字标中方形 O 的定制，或把字标改回原字体直排。
