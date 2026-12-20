# MatchCore 2.0.0 — 2026-12-20

Approved geometric symbol, outlined lockups, application icons and vector print exports.

# Changelog — MatchCore org 标识

## 1.0.0 — 2026-12-02

首版（未审批）。依据 `LOGO-SPEC-20261202.md`，为母品牌 MatchCore（MatchCore Arena 的上位品牌）建立标识系统。

### 交付

- 符号：相向方括弧 + 中央方核；3 图元，720×680U，S=80U，R=40U。
- 字标：Noto Sans Condensed Black（OFL-1.1）转曲；定制方形 O；cap 300U。
- 三锁版：横向 3160×680、竖版 2280×1120、符号 1000×1000。
- 三变体：primary-color / mono-black / reverse-white。
- 响应式：横向 96/160/320/640/1280；符号 16/24/32（像素重绘）/48/64/128/256/512/1024；竖版 64/96/192/384/768。
- favicon：ICO 16/32/48、appicon 180、maskable 192/512。
- 印刷：9 PDF（CMYK）+ 4 EPS；mono-black 印刷版为纯黑 K=100。
- 文档：manifest、构造卡、24 项检查报告、净空示意、生成与检查脚本。

### 决策

- 品牌关系：MatchCore 为母品牌 / org 身份，MatchCore Arena 为子品牌；并排读作 “MatchCore Arena”。
- 与 Arena 的区隔：org 只用 90° 方括弧 + 实心方核，不复用 Arena 的 45° 斜臂与中央负形菱形。
- 主色 `#4F46E5`（Core Indigo），ink `#121826`，paper `#F5F7FA`；无 accent。
- 符号优先；字标定制点仅限 “CORE” 的方形 O。

### 审批前修订

- 稳定 ID 与文件名统一为 `matchcore-org`，与 `LOGO-REGISTRY` / `COLOR-REGISTRY` 对齐（原 `matchcore-` 前缀作废）。
- 16/24/32px PNG 改为 1:1 硬边像素绘制，消除 SVG 降采样灰边。
- 印刷 `mono-black` 改用纯黑 K=100，满足规范 §9.5.2；数字端 mono 仍用 Ink。
- manifest 增加 `usageRestrictions`、`brandArchitecture`、`colorPrint.monoBlackPrint`。

### 已知限制

- V21 物理打样、V23 法务、V24 审批未完成，不得对外发布。
- 专色/Pantone 未选定；CMYK 为 sRGB 换算值，需印厂复核。
- 家族 32px 相似性仅与 Arena 并排记录（V22），11 符号评审未完成。

### 后续（可选，MINOR）

- Pantone/专色版：本轮不做，按现有 CMYK 与单色 K=100 交付。若后续印厂或品牌负责人需要专色，作为独立 MINOR 变更补出专色文件并更新 manifest；不影响当前 1.0.0 的资产结构。
