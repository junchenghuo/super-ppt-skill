# SuperPPT Slide Types Catalog

## Cover Slides

### 1. Title Slide

- Large centered title, 36-44pt.
- Subtitle below, 18-24pt, muted color.
- Optional date, author, version.

### 2. Section Divider

- Full-bleed dark or primary-color background.
- Large centered section title.
- Optional section number badge.

## Content Slides

### 3. Architecture Diagram

- Content: system layers, components, connections.
- Structure: layered rectangles with labeled arrows.
- Shapes: `rect`, `roundRect`, `line` arrows.
- Rules: prefer no more than 4 visible layers per slide; split if crowded.
- For complex enterprise architecture diagrams, delegate layout design to `../arch-diag-skill/` first, then convert or embed in PPT.

### 4. Flow/Pipeline

- Content: sequential processes, CI/CD, data flow.
- Structure: horizontal or vertical chain.
- Shapes: `roundRect`, `line`, `diamond`-like decision shapes if needed.
- Rules: max 8 visible steps; group into phases if more.

### 5. State Machine

- Content: lifecycle and transitions.
- Structure: start node -> states -> end node.
- Shapes: `ellipse` for start/end, `roundRect` for states, arrows for transitions.
- Rules: max 6 visible states; label every transition.

### 6. Swimlane

- Content: multi-actor process.
- Structure: horizontal lanes with steps crossing lanes.
- Shapes: lane rectangles, process blocks, arrows.
- Rules: max 4 lanes; direction must be consistent.

### 7. Risk Matrix / Defense Layers

- Content: risks, security layers, quality gates.
- Structure: grid or layered defense model.
- Shapes: table cells with color fills.
- Rules: include legend and consistent color coding.

### 8. Timeline / Roadmap

- Content: phases, milestones, delivery schedule.
- Structure: horizontal line with milestone dots.
- Rules: alternate labels above/below to avoid crowding.

### 9. Comparison / Before-After

- Content: option analysis, migration before/after, pros/cons.
- Structure: two columns or two rows.
- Rules: label both sides clearly.

### 10. Stats Callout

- Content: key metrics and KPIs.
- Structure: 3-4 large numbers with labels.
- Rules: max 4 stats per slide.

### 11. Table / Matrix

- Content: structured data, responsibility, feature comparison.
- Structure: bordered table with header row.
- Rules: max 6 columns and 8 rows visible.

### 12. Conclusion / Recommendations

- Content: summary and next steps.
- Structure: numbered cards or action list.
- Rules: max 5 items.

## Slide Selection Algorithm

```
1. Contains 架构/层/组件/模块 -> Architecture Diagram
2. Contains 流程/步骤/管道/pipeline -> Flow/Pipeline
3. Contains 状态/生命周期/转换 -> State Machine
4. Contains 角色/职责/协作/交接 -> Swimlane
5. Contains 风险/防线/安全/等级 -> Risk Matrix
6. Contains 阶段/里程碑/路线 -> Timeline
7. Contains 对比/迁移/前后/方案 -> Comparison
8. Contains 数据/指标/KPI/数字 -> Stats Callout
9. Contains 表格/清单/矩阵 -> Table
10. Contains 总结/建议/下一步 -> Conclusion
11. Default -> Architecture Diagram or structured cards, not bullet-only
```

## Density Requirements

| Deck Length | Min Diagram Slides | Max Bullet-Only Slides |
|------------|-------------------|------------------------|
| 5-8 slides | 3 | 1 |
| 9-15 slides | 6 | 2 |
| 16-25 slides | 10 | 4 |
| 26+ slides | 60% of content slides | 20% of content slides |
