# SuperPPT Design System

## Timing Rule

Only enter visual style work after the storyline, chapter outline, slide list, slide takeaway, and primary visual object for each slide are defined.

If a reference PPT is provided, treat it as a style source only: colors, fonts, title bars, page chrome, card shapes, chart styling, icon style, and spacing. Do not let the reference template decide the deck structure unless the user explicitly asks to follow its structure.

## Theme Selection Decision Tree

```
Storyline and slide plan confirmed?
  NO  -> Stop and complete references/storyline-planning.md first
  YES -> Continue

User input has screenshots/images?
  YES -> enterprise-heavy
  NO  -> Does user mention "正式汇报/年度总结/领导"?
          YES -> enterprise-heavy
          NO  -> ai-consulting-clean
```

## Enterprise-Heavy Theme

**Origin:** 模版参考1 (54页企业年终总结)

### Visual Identity

- Dominant color: Purple `#7030A0` for section headers and sidebars.
- Supporting colors: Navy `#1F4E79`, Orange `#ED7D31`.
- Background: white with purple/blue accent bars.
- Information density: high.
- Image usage: heavy, including screenshots, product UI, and evidence materials.

### Layout Patterns

1. Full-width purple/navy title bar at top.
2. 2-3 columns with screenshots plus captions.
3. Full-bleed dark section divider.
4. Evidence page with 2-4 screenshots and numbered annotations.
5. Full-width table with alternating row colors.

### Typography

- Title: 微软雅黑 Bold, 28-36pt.
- Body: 微软雅黑 Regular, 12-14pt.
- Caption: 微软雅黑, 10pt, gray.
- Number callout: Arial Black, 48-72pt.

### When To Choose

- Annual summary / 年度总结.
- Project deliverable report / 项目成果汇报.
- Customer-facing formal presentation.
- Evidence-heavy technical review.

## AI-Consulting-Clean Theme

**Origin:** 模版参考2 (7页AI架构方案)

### Visual Identity

- Dominant color: Deep charcoal `#1F2937`.
- Supporting colors: Consulting blue `#214E8A`, light blue `#D6DEE8`.
- Accent colors: Gold `#E0B04B`, Green `#56A36C`.
- Background: white/light gray `#F8FBFF` with blue card backgrounds.
- Information density: medium.
- Image usage: minimal; prefer icons and native shapes.

### Layout Patterns

1. Centered title page.
2. Single large overview card with internal grid.
3. Horizontal flow page.
4. Clean bordered table with header highlight.
5. Conclusion with accent sidebar.

### Typography

- Title: 微软雅黑 Bold, 32-40pt.
- Body: 微软雅黑 Regular, 14-16pt.
- Card header: 微软雅黑 Bold, 18pt.
- Label: 微软雅黑, 11pt.

### When To Choose

- Architecture design review / 架构评审.
- Technical proposal / 技术方案.
- Migration plan / 迁移方案.
- Process documentation / 流程规范.
- Internal team sharing.

## Shared Rules

### Spacing

| Element | Value |
|---------|-------|
| Slide margin | `0.5"` all sides |
| Between blocks | `0.3-0.5"` |
| Card internal padding | `0.15-0.2"` |
| Title-to-content gap | `0.4"` |

### Color Usage

1. Primary color: title bars, key shapes, headers, about 60% visual weight.
2. Secondary color: supporting shapes, borders, table headers, about 25%.
3. Accent color: highlights, callouts, status indicators, about 15%.
4. Never give all colors equal visual weight.

### Layout Variation

Track the last two slide layouts. The next slide must differ in at least one of:

- Column count.
- Primary element type.
- Visual weight distribution.

### Font Fallback

```
微软雅黑 -> PingFang SC -> Noto Sans SC -> Arial
```
