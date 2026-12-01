# MatchCore 标识检查报告（V01–V24）

- 检查日期：2026-12-02
- 对象：`matchcore` v1.0.0（`matchcore/MatchCore-Portal/brand/`）
- 依据：`LOGO-SPEC-20261202.md` §13
- 执行：`brand/scripts/check.py`（自动项）+ 人工视觉复核（V21/V22）
- 结论：**资产级 MUST 项通过；V23 法务、V24 审批未完成，当前不可对外发布。**

| # | 检查项 | 结果 | 证据 / 说明 |
|---|---|---|---|
| V01 | 交付完整性 | PASS | 3 master + 9 svg + 57 png + 4 favicon + 13 print；manifest 86 条路径全部存在 |
| V02 | 几何基元 | PASS | 符号 3 图元（2 括弧 + 1 方核）；无渐变/滤镜/位图；正方形 keyline 720 |
| V03 | 间距与净空 | PASS | X=C=300U；G=0.533C；Gs=0.4C；净空示意 `guides/matchcore-clearspace.svg` |
| V04 | 网格约束 | PASS | 符号 M/L 锚点全部为 20U 整数倍；S=80，R=40；三次曲线控制柄为参数化圆弧 |
| V05 | 最小特征 | PASS | 最小通道 60U ≥ 40U；笔画 80U；16/24/32 px 版最小笔画/间隙 ≥1px |
| V06 | 安全区违例自动检查 | PASS | 净空与锁版间距写入 manifest 并由 check.py 校验；无“条件不明确”跳过 |
| V07 | 小而密 | PASS | 1024px 符号在活区内墨迹覆盖 28.8%，未出现负形糊连；16px 另有像素重绘 |
| V08 | 文字/描边禁令 | PASS | 符号 3 条 `<path>` 纯几何，无文字、无未转曲描边残留 |
| V09 | 变体完整性 | PASS | symbol/horizontal/stacked × primary-color/mono-black/reverse-white = 9 |
| V10 | 单色可识别性 | PASS | mono 在白/灰、reverse 在黑/灰、primary 在白/深底均 ≥3:1；primary 灰底禁用已记录 |
| V11 | 矢量完整性 | PASS | 13 个 SVG 无 `<text>/<image>/<filter>/<foreignObject>`；无外链 |
| V12 | 像素适配完整性 | PASS | 16/24/32 专用像素几何；logo 主体 ≥1px；非缩放降采样 |
| V13 | 响应式五级 | PASS | A 160+、B 96–159、C 320/640/1280、D 24–63、E 16–23、F favicon 齐全 |
| V14 | 锁版一致性 | PASS | 三锁版同一几何、同一间距比例，无拉伸；叠加 64px 字标 C=8.4px |
| V15 | 颜色变量 | PASS | 1 主色 + ink/paper；无 accent；三变体由同一几何生成 |
| V16 | 颜色对比度 | PASS | 见构造卡 §6；主色 50% 灰 1.59 已标禁用，mono/reverse 兜底 |
| V17 | 路径精度 | PASS | SVG 数值最多 2 位小数 |
| V18 | 文件命名 | PASS | 变体/尺寸文件符合正则；master、favicon、guide 为规范例外并在构造卡说明 |
| V19 | 性能预算 | PASS | 最大 SVG 3.7KB（≤20KB）；PNG 齐备；无外部引用 |
| V20 | 无障碍与清单 | PASS | 所有 SVG 含 `role="img"`、`aria-label`、`<title>`；manifest 完整 |
| V21 | 人工视觉测试 | PASS（数字） | 8px cap 模糊、灰度、40mm/300dpi 渲染已检查；**物理打样未做** |
| V22 | 32px 家族相似性 | 仅记录 | 家族目前 1/11（仅 MatchCore），无法横向比较；本符号 16/24/32 连续 |
| V23 | 法务与授权 | BLOCKED | 商标检索/法务复核未执行；字体 OFL-1.1 已记录，字标已转曲，O 为自绘改造 |
| V24 | 版本与审批 | BLOCKED | manifest/CHANGELOG/构造卡齐备；审批仅设计自检，产品/品牌/法务未签 |

## 关键数值

- 符号：720 × 680U，笔画 80U，R40，最小特征 60U；H/C=2.267。
- 字标：cap 300U，墨迹宽 2269U，画布 2280U，W/C=7.56；Noto Sans Condensed Black，定制方形 O。
- 锁版：横向 3160×680；叠加 2280×1120；符号 1000×1000。
- 最小尺寸：横向 160 / 横向小版 96 / 叠加 64 / 符号 24 / favicon 16。

## 阻断项

1. **V23**：需法务完成商标近似检索与字体使用确认。
2. **V24**：需产品/设计/品牌负责人签署；签署前不得对外发布或并入产品 UI。

## 复现

```
python3 brand/scripts/generate.py   # 需 fontTools、ImageMagick(librsvg)、Pillow
python3 brand/scripts/check.py      # 输出 V01–V24 结果
```
