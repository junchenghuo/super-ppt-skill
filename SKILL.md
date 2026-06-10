---
name: super-ppt
description: 企业技术 PPT 生成技能。支持架构图、流程图、状态机、泳道图、风险矩阵、项目交付汇报、年度总结、架构评审等场景。生成原生可编辑 PPTX，包含结构化图表、企业级主题、自动校验与视觉 QA。
---

# SuperPPT — 企业技术 PPT 生成技能

## 快速索引

| 任务 | 参考 |
|------|------|
| 制定大纲和故事线 | [references/storyline-planning.md](references/storyline-planning.md) |
| 选择页型 | [references/slide-types.md](references/slide-types.md) |
| 构建技术图表 | [references/technical-diagrams.md](references/technical-diagrams.md) |
| 构建架构图 | 先用相邻 Skill `../arch-diag-skill/` |
| 抽取/应用视觉风格 | [references/design-system.md](references/design-system.md) |
| 质量检查清单 | [references/quality-checklist.md](references/quality-checklist.md) |
| 分析参考模板 | `python3 scripts/analyze_pptx_style.py <file.pptx>` |
| 校验输出 | `python3 scripts/validate_pptx.py <output.pptx>` |
| 注册架构图资产 | `python3 scripts/register_arch_asset.py <diagram.html> --manifest <manifest.json>` |

## 核心工作流

遵循人类设计师的工作顺序：**内容先行，结构其次，视觉风格最后**。禁止在故事线和页面计划明确之前就选模板。

### Step 1: 分析源内容

1. 阅读用户提供的源文档、大纲、Markdown 或已有 PPT。
2. 识别听众、目的、决策背景、核心主张、约束条件、期望深度。
3. 提取原始素材为可复用内容块：论点、事实、架构、流程、风险、指标、决策、案例、结论。

### Step 2: 构建故事线大纲

在选择风格之前，先形成 Deck 级故事线：

1. 定义一句话核心结论。
2. 将素材分组为章节。
3. 为每章赋予明确叙事角色：背景、问题、架构、实现、风险/控制、路线图、结论。
4. 起草页面列表，每页只有一个关键 takeaway。
5. 如果章节结构不确定或 PPT 重要性高，先请用户确认大纲再生成。

详见 [references/storyline-planning.md](references/storyline-planning.md)。

### Step 3: 分配页型与视觉证据

为每页分配页型（参考 [references/slide-types.md](references/slide-types.md)）：

| 内容类型 | 页型 |
|----------|------|
| 系统架构/组件/模块 | Architecture Diagram |
| 顺序流程/步骤/管道 | Flow/Pipeline |
| 状态/生命周期/转换 | State Machine |
| 多角色协作/交接 | Swimlane |
| 风险/防线/安全等级 | Risk Matrix |
| 对比/迁移/前后 | Comparison |
| 指标/KPI/数据 | Stats Callout |
| 总结/建议/下一步 | Conclusion |

每页先确定主视觉对象（架构图、原生图表、表格、对比、时间线、截图、卡片），再决定最终主题。

如果某节需要复杂企业架构图，先用 `../arch-diag-skill/` 设计和校验，SuperPPT 负责整副 Deck，arch-diag-skill 负责架构图布局质量。

### Step 4: 抽取或选择视觉风格

**只在大纲、章节、页型全部确定后**，才进入风格阶段。

如果用户提供参考 `.pptx`，运行 `python3 scripts/analyze_pptx_style.py <ref.pptx>` 抽取颜色、字体、形状、媒体用法。只做风格参考，不影响内容结构。

如果没有参考模板，选择内置主题：

| 主题 | 适用场景 |
|------|----------|
| `enterprise-heavy` | 有截图/证据、正式汇报、年度总结、面向领导/客户 |
| `ai-consulting-clean` | 纯文本/Markdown 输入、架构评审、技术方案、迁移计划 |

主题 JSON 位于 `assets/themes/`。

### Step 5: 生成 PPTX

首选引擎：`python-pptx`。保持图表原生可编辑。

架构图页的处理：

1. 用 `../arch-diag-skill/` 设计并校验架构图（HTML + SVG）。
2. 检查预览：方向、间距、图标/文字碰撞、网格对齐。
3. **Mode A（原生形状）**：如果用户要求完全可编辑，用原生 PPT 形状重绘架构图。
4. **Mode B（PNG 嵌入）**：如果优先视觉保真或时间紧，导出 PNG 嵌入，但需注明架构图本身不可编辑。
5. 不要在 SuperPPT 内部另搞一套架构布局——交给 arch-diag-skill。
6. 用 `scripts/register_arch_asset.py` 记录必须随 PPT 一起交付的架构图源文件。

硬规则：

- 所有图表必须是可编辑 PPT 形状：`rect`、`roundRect`、`ellipse`、`line`、箭头。
- 除非用户明确要求 image-only，否则不贴截图。
- 内容页中至少 60% 包含结构化图表。
- 禁止连续 3 页相同布局。
- 使用所选主题的字体、颜色、间距。

### Step 6: 校验

```bash
python3 scripts/validate_pptx.py <output.pptx>
```

检查项：
- 页数与占位文本
- 主题和字体一致性
- 幻灯片尺寸
- 原生形状是否存在
- 空白或异常文本

### Step 7: 视觉 QA

生成缩略图并目视检查：

```bash
qlmanage -t -s 1920 -o /tmp/super-ppt-preview/ <output.pptx>
```

修复：重叠、文字截断、图表过密、间距不一致、视觉层次紊乱。确认无问题后才报告完成。

## 质量红线

- 禁止纯项目符号的架构页。
- 需要原生形状时禁止贴图。
- 禁止连续 3 页相同布局。
- 禁止文字溢出或标签截断。
- 禁止未经校验就交付。
- 禁止模板先行：绝不先选模板再往里塞内容。

## 依赖

- `python-pptx` >= 1.0（首选生成引擎）
- `python3` 标准库（校验脚本）
- 可选：`markitdown`（从已有 PPT 提取文本）
- macOS `qlmanage`（预览缩略图）
- 相邻 Skill：`../arch-diag-skill/`（企业架构图）

## 文件位置

- Skill 主目录：`/Users/imac/midCreate/agentSys/V1/Skill/super-ppt-skill/`
- 架构图 Skill：`/Users/imac/midCreate/agentSys/V1/Skill/arch-diag-skill/`
- 推荐临时目录：`/tmp/super-ppt-output/`
