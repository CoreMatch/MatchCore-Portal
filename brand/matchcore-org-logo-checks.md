# 2.0.0

Run `python3 brand/scripts/check.py` to check the current exports. The original report below applies to 1.x only.

# MatchCore org 标识检查报告（V01–V24）

- 检查日期：2026-12-02
- 对象：`matchcore-org` v1.0.0（`matchcore/MatchCore-Portal/brand/`）
- 依据：`LOGO-SPEC-20261202.md` §12 验收清单
- 执行：`brand/scripts/check.py`（V01–V20 自动项）+ 人工视觉复核（V21/V22）
- 结论：**V01–V20 全部 PASS；V21 物理打样、V23 法务、V24 审批仍 BLOCKED；V22 按要求仅记录。当前不可对外发布。**

| # | 检查项 | 结果 | 证据 / 说明 |
|---|---|---|---|
| V01 | 一句话想法 | PASS | 构造卡：“两翼合拢，锁住核心”，9 字 ≤20 |
| V02 | 图元数量 | PASS | 符号 3 图元（2 括弧 + 1 方核）；无布尔额外图元 |
| V03 | 活区 | PASS | 符号墨迹 x[140,860] y[160,840]，全在 800×800 活区（100–900）内 |
| V04 | 网格 | PASS | 全部 M/L 锚点为 20U 整数倍；S=80，R=40；曲线控制柄为参数化圆弧；无过冲 |
| V05 | 最小特征 | PASS | 笔画 80U，通道/负形开口 60U，均 ≥40U |
| V06 | 关键线 | PASS | 正方形 720×720；符号 720×680，面积比 0.94；单关键线 |
| V07 | 符号/字标关系 | PASS | H/C=2.267 ∈[1.6,2.4]；G/C=0.533 ∈[0.4,0.6]；共享 R=40、20U 网格、90° |
| V08 | 三种锁版 | PASS | 横向 3160×680=720+160+2280；竖版 2280×1120；符号 1000×1000 |
| V09 | 响应式 | PASS | 横向 96/160/320/640/1280；竖版 64/96/192/384/768；符号 16/24/32/48/64/128/256/512/1024 齐全 |
| V10 | 留白 | PASS | X=1C=300U，数字端最小 4px；`guides/matchcore-org-clearspace.svg` |
| V11 | 最小尺寸 | PASS | 横版 160；96px 时 C=9.11px；竖版 64px 时 C=8.42px；符号 24；favicon 16 |
| V12 | 像素适配 | PASS | 16/24/32 三变体均精确尺寸、alpha 仅 {0,255}、单色 1 色；独立像素几何，非缩放 |
| V13 | 单色 | PASS | mono 符号仅 `#121826` 一色；24px mono 已导出；不依赖色相 |
| V14 | 反白 | PASS | reverse 使用 paper `#F5F7FA`，独立绘制的反白版，非 `#FFFFFF` 机械反相 |
| V15 | 颜色数量 | PASS | 符号 1 色、横版 2 色（primary+ink）、字标 1 色；无渐变/滤镜 |
| V16 | 对比度 | PASS | primary 白 6.29 / 灰 1.59 / 黑 3.00；ink 白 17.73 / 灰 4.49；paper 黑 17.59；primary 灰底限制已写入 manifest |
| V17 | SVG 技术 | PASS | 无 text/image/filter/foreignObject/外部引用；viewBox 正确；数值 ≤2 位小数 |
| V18 | 命名 | PASS | 全部匹配 `matchcore-org-{lockup}-{variant}[-{size}].{ext}`；master/favicon/guide 为规范例外 |
| V19 | Manifest | PASS | 必填字段齐全；86 条 files 全部存在且 sha256 一致；version=1.0.0 与 CHANGELOG 一致 |
| V20 | 构造卡 | PASS | 附录 A 第 1–8 节齐全；光学修正 4 条逐项记录 |
| V21 | 视觉测试 | BLOCKED | 数字端已查：160px 4px 模糊后墨迹仍在（暗像素 5440），32px 灰度墨迹 L=91，白/灰/黑底可分离；**40mm 物理打样未执行** |
| V22 | 家族测试 | 仅记录 | 与 Arena 的 32px 并排：org 方括弧+方核（90°）/ indigo，Arena 45° 双斜臂+中央负形菱形 / red，像素级不同；11 符号 3 人评审 pending |
| V23 | 法务 | BLOCKED | 商标检索/法务复核未执行；字体 OFL-1.1 已记录，字标已转曲，O 为自绘改造 |
| V24 | 治理 | BLOCKED | manifest/CHANGELOG/构造卡齐备；审批仅设计自检，产品/品牌/法务未签 |

## 关键数值

- 符号：720 × 680U，笔画 80U，R40，最小特征 60U；H/C=2.267。
- 字标：cap 300U，墨迹宽 2269U，画布 2280U，W/C=7.56；Noto Sans Condensed Black，定制方形 O。
- 锁版：横向 3160×680；竖版 2280×1120；符号 1000×1000。
- 最小尺寸：横向 160 / 横向小版 96 / 竖版 64 / 符号 24 / favicon 16。

## 阻断项

1. **V21**：40mm/300dpi 物理打样未做；数字模拟不能替代印刷验收。
2. **V23**：需法务完成商标近似检索与字体使用确认。
3. **V24**：需产品/设计/品牌负责人签署；签署前不得对外发布或并入产品 UI。

## 复现

```
python3 brand/scripts/generate.py   # 需 fontTools、ImageMagick(librsvg)、Pillow
python3 brand/scripts/check.py      # 输出 V01–V24 结果
```
