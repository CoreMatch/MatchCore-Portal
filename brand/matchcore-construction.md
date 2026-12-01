# MatchCore 标识构造卡

- 产品/品牌：MatchCore
- 稳定 ID：`matchcore`
- 版本：1.0.0（2026-12-02）
- 规范：`HA/design/brand/LOGO-SPEC-20261202.md`
- 资产根目录：`matchcore/MatchCore-Portal/brand/`
- 状态：资产已生成；产品/品牌/法务审批未完成（见 §10）

## 1. 身份与关系

MatchCore 是**母品牌 / 组织品牌**，代表整个竞技平台与生态；**MatchCore Arena 是其子品牌 / 产品**，负责具体的匹配与对局体验。仓库中的佐证：

- `MatchCore-Portal/src/i18n/common.json`：站点与页脚品牌名为 “MatchCore”，对外入口同时指向 MatchCore Arena 与 Armorial。
- `MatchCore-Portal/src/site.ts`：两个落地入口（MatchCore Arena、Armorial）都挂在同一个 MatchCore 站点下。
- `MatchCoreArena-Client/README.md`：MatchCore Arena 自我介绍为 “MatchCore 平台的竞技体验”。

同族还有 Armorial（账户/身份）与 Samuel（启动器）。因此 MatchCore 不并列于 Arena，而是其上位品牌；Arena 的识别锚点（现有 `ha-assets/brand/mca.svg` 为六边形 + A 形 + 菱形强调）不得被本标识复用。

**为谁用**：竞技玩家、赛事组织者、接入 Armorial/Samuel 的生态用户；使用场景包括门户页头、登录/账户页、启动器启动屏、文档站、赛事转播角标、GitHub 组织头像。

## 2. 想法与识别锚点

- **一句话想法（10 字）**：两翼合拢，锁住核心。
- **识别锚点（轮廓）**：两侧相向的方括弧轮廓，向中央的方核收拢；读作“对阵签表的两翼汇入决赛核心”，不是代码语法括号。
- **与 Arena 的区分**：MatchCore 使用**方括弧 + 方形核**（轮廓锚点）；Arena 沿用**六边形 + A 形/菱形**。两者不共享主轮廓、不共享字母形、不共享强调菱形。
- **符号/字标主次**：符号优先（favicon、头像、启动器图标先立符号）；字标承担完整名称。

## 3. 气质坐标（1–5）

| 几何 | 密度 | 开放 | 温度 | 动静 |
|---|---|---|---|---|
| 1 | 4 | 4 | 2 | 1 |

说明：严格正交与 90° 构造；笔画重、覆盖率高；内部留出 60U 通道；冷色、无强调色；完全轴对称、静态。

## 4. 构造参数（与 manifest 一致）

| 项 | 值 |
|---|---|
| 画布 | 1000 × 1000 U |
| 构造网格 | 20 U |
| 活区 | 800 × 800 U（100–900） |
| 主 keyline | 正方形 720 × 720 U |
| 符号外廓 | 720 W × 680 H U |
| 笔画宽度 S | 80 U（活区 10%） |
| 外圆角 R | 40 U（内角保持方角） |
| 最小特征 F | 60 U（通道/开口），≥ 40 U |
| 符号高/字标高 H/C | 680 / 300 = 2.267（规范 1.6–2.4） |
| 符号-字标间距 G | 160 U = 0.533C（规范 0.4–0.6C） |
| 叠加间距 Gs | 120 U = 0.4C |
| 净空 X | 1C = 300 U；数字端最小 4 px |
| 画布圆整 | 20 U 的整数倍；多余空间均分 |

符号由 3 个图元构成：左括弧、右括弧、中心方核。括弧为单个连通轮廓（外角 R40，内角方角），无渐变、无投影、无描边残留。

### 锁版画布

| 锁版 | 画布 W×H (U) | 用法 |
|---|---|---|
| 横向 | 3160 × 680 | 门户页头、文档、转播角标；C 层主用 |
| 叠加 | 2280 × 1120 | 登录页、启动屏、方形版位 |
| 符号 | 1000 × 1000（墨迹 720×680） | 头像、favicon、应用图标 |

字标墨迹底部与符号底部对齐；字标圆形字母的 4.2U 下探已计入画布，未裁切。

## 5. 字标

- 基字：**Noto Sans Condensed Black**，Version 2.015，Copyright 2022 The Noto Project Authors，**SIL Open Font License 1.1**。
- 处理：全部转曲，交付 SVG 内无 `<text>`；字距 0%（设计值），由字形自身 advance 决定。
- 定制：把 “CORE” 的 **O** 替换为**外圆角 40U、内方角的方形环**，与符号中心方核形成同族呼应；这是字标唯一的字形改造。
- 字标 cap height C = 300 U；字标墨迹宽 2269 U，画布圆整为 2280 U；W/C = 7.56。
- 共享参数：与符号共享 **R=40U**（定制 O）、**20U 网格**（O 的构造）与 **90° 角度族**；字标其余字母为授权字体轮廓，不强行套 20U 网格（规范 §3.7 允许授权字体转曲）。

## 6. 颜色

| 角色 | HEX | CMYK（近似） | 说明 |
|---|---|---|---|
| Primary / Core Indigo | `#4F46E5` | 65.5 / 69.4 / 0 / 10.2 | 唯一主色；无 accent |
| Ink | `#121826` | 52.6 / 36.8 / 0 / 85.1 | 字标与 mono 版 |
| Paper | `#F5F7FA` | 2.0 / 1.2 / 0 / 2.0 | 反白与浅底 |

专色：**未指定 Pantone**，印刷按上述 CMYK（由 sRGB 换算，非色彩管理打样值；正式印刷需按印厂 ICC 复核）。

### 对比度与允许底色

| 变体 | 白 | 50% 灰 | 近黑 #111 |
|---|---|---|---|
| primary-color | 6.29 ✓ | 1.59 ✗ | 3.00 ✓ |
| mono-black | 17.73 ✓ | 4.49 ✓ | 1.06 ✗ |
| reverse-white | 1.07 ✗ | 3.68 ✓ | 17.59 ✓ |

规则：primary 不用于 50% 灰底；白/纸底用 primary 或 mono；深底用 reverse-white；灰底用 mono 或 reverse-white。单色识别由 mono + reverse 成对保证。

## 7. 变体与响应式

- 三变体：`primary-color`（符号 primary + 字标 ink）、`mono-black`、`reverse-white`。
- 五级（含 favicon 特例）：
  - A ≥160 px：横向母版；
  - B 96–159 px：横向，最小 96 px（此时 C≈9.1 px）；
  - C 320/640/1280 px：横向高清/2x/4x；
  - D 24–63 px：仅符号，最小 24 px；
  - E 16–23 px：专用像素重绘符号（非缩放）；
  - F favicon：16/32/48 ICO、180 不透明 appicon、192/512 maskable。
- 叠加锁版 64–768 px 单独提供；64 px 时字标 C≈8.4 px，满足字标最小高度。
- 16/24/32 px 为独立像素几何：16 px 笔画/间隙 1–2 px；24 px 1–3 px；32 px 2–4 px。

## 8. 文件

```
brand/
├── master/       3 个可编辑母版（符号/横向/叠加）
├── svg/          9 个变体（3 锁版 × 3 变体）
├── png/          57 个响应式 PNG（含 16/24/32 像素重绘）
├── favicon/      favicon.ico + appicon-180 + maskable-192/512
├── print/        9 个 PDF（CMYK）+ 4 个 EPS
├── guides/       净空示意（X=C=300U）
├── scripts/      generate.py（复现资产）、check.py（24 项检查）
├── matchcore-manifest.json
├── matchcore-construction.md
├── matchcore-logo-checks.md
└── CHANGELOG.md
```

命名遵循 `matchcore-{lockup}-{variant}[-{size}].{ext}`；母版以 `-master` 结尾。变更后必须重跑 `scripts/generate.py` 与 `scripts/check.py`。

## 9. 禁用

- 不得改为六边形、A 形或菱形强调（Arena 的锚点）。
- 不得改圆角半径、笔画宽度或 60U 通道后继续使用同一识别。
- 不得拉伸、倾斜、加投影、描边、渐变、透明叠加。
- 不得在 50% 灰底使用 primary；不得在白底使用 reverse-white；不得在深底使用 mono-black。
- 不得把 16/24/32 px 版本用作矢量放大源；矢量请用 master。
- 不得移除字标中方形 O 的定制，或把字标改回原字体直排。

## 10. 审批与已知限制

- 产品/设计/品牌/法务负责人：待指派；当前仅有设计自检记录。
- 商标检索：**未执行**（V23 BLOCKED）。
- 物理打样：未执行；已完成 40mm/300dpi 数字模拟（V21 记录为数字验证）。
- 32px 家族相似性：仅本符号就绪，家族 1/11，无法完成横向比较（V22 只记录）。
- 交付前需由品牌负责人确认主色、命名与母/子品牌层级；由法务完成商标与字体使用复核。
