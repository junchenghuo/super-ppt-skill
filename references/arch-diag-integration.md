# Architecture Diagram Integration

SuperPPT delegates complex enterprise architecture diagrams to the adjacent `arch-diag-skill`.

## When To Use ArchDiagSkill

Use `/Users/imac/midCreate/agentSys/V1/Skill/arch-diag-skill/` when a slide needs:

- 企业架构图 / 技术架构图 / 分层架构图。
- 系统拓扑、AI 平台架构、MCP/Spring AI/Vue/PostgreSQL 架构。
- 多层泳道、右侧横切能力、底部仓库栏。
- 严格网格、图标安全区、流向控制、无斜线连接。

## Integration Workflow

1. Read the architecture-related source section.
2. Use `arch-diag-skill` rules and template to create an `HTML + SVG` architecture diagram.
3. Run its validation script:

```bash
python3 ../arch-diag-skill/scripts/validate_arch_diag.py <diagram.html>
```

4. Generate or inspect a preview screenshot.
5. Put the result into the PPT deck using one of two modes.

## Mode A: Native Editable PPT Shapes

Use this mode when the user requires editable PPT diagrams.

- Treat the `arch-diag-skill` HTML/SVG as the blueprint.
- Recreate layers, boxes, labels, arrows, and sidebars with `pptxgenjs` native shapes.
- Keep the same grid, flow direction, and spacing principles.
- Validate the final `.pptx` with `scripts/validate_pptx.py`.

## Mode B: High-Fidelity Embedded Image

Use this mode when visual fidelity or speed matters more than editability.

- Export the architecture diagram from HTML to PNG.
- Embed the PNG into a slide.
- Clearly state that the architecture diagram image is not native-editable.
- Keep the original HTML next to the PPT as the editable source of truth.

## Decision Rule

- Default for formal technical deliverables: Native Editable PPT Shapes.
- Default for review previews and rapid iterations: High-Fidelity Embedded Image.
- If unclear, ask one short question: “架构图需要在 PPT 内原生可编辑，还是高保真嵌入即可？”

## Quality Gate

Before final delivery, check:

- Architecture flow direction is semantically correct.
- No diagonal lines in the architecture source.
- No icon/text overlap.
- Multi-row architecture sections are grid-aligned.
- Slide title, legend, and source notes are readable at presentation size.
