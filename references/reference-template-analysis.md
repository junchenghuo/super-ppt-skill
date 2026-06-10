# Reference Template Analysis

## Template 1: Enterprise Heavy

**File:** `/Users/imac/wiki/经验/总结/模版参考1.pptx`

### Characteristics

- 54 slides, large file, heavy media usage.
- Many screenshots and product UI examples.
- Dominant shape types: rectangles, rounded rectangles, connectors.
- High information density.

### Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Black | `000000` | Body text, dark backgrounds |
| White | `FFFFFF` | Text on dark backgrounds |
| Purple | `7030A0` | Section headers, accent bars |
| Orange | `ED7D31` | Highlights |
| Navy | `1F4E79` | Secondary headers |
| Blue | `2E75B6` | Links, secondary elements |

### Suitable For

- Annual reports.
- Project delivery summaries.
- Customer-facing presentations.
- Evidence-rich technical reviews.

## Template 2: AI Consulting Clean

**File:** `/Users/imac/wiki/经验/总结/模版参考2.pptx`

### Characteristics

- 7 slides, small file, mostly native shapes.
- Clean, minimal structure.
- Rounded rectangles as primary containers.
- Light background with blue-tinted cards.

### Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Dark Charcoal | `1F2937` | Primary text |
| Navy Blue | `214E8A` | Headers, primary accent |
| Medium Blue | `2E75B6` | Secondary elements |
| Light Blue BG | `D6DEE8` | Card backgrounds |
| Near White | `F8FBFF` | Slide backgrounds |
| Gold | `E0B04B` | Accent |
| Green | `56A36C` | Status |

### Suitable For

- Architecture reviews.
- Technical proposals.
- Migration plans.
- Internal team discussions.

## Analyze A New Template

```bash
python3 scripts/analyze_pptx_style.py <template.pptx>
```

Expected output includes slide count, layout hints, colors, fonts, media count, and shape type distribution.
