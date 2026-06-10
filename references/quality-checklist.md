# SuperPPT Quality Checklist

## Pre-Generation

- Source content analyzed and categorized.
- Deck purpose, audience, and main message are defined.
- Chapter outline is created before theme selection.
- Every planned slide has one clear takeaway.
- Slide types assigned to sections.
- Primary visual object is assigned for every content slide.
- Theme selected after outline and slide-type planning, with rationale.
- Diagram density calculated.
- Layout variation planned.

## Structure

- Slide count matches plan within one slide.
- Cover slide exists.
- Section dividers exist for major sections.
- Conclusion/recommendation slide exists.
- No orphan one-slide section unless intentional.
- Chapter order follows a narrative arc, not template page order.

## Text

- No empty placeholders.
- No `xxxx`, `lorem`, `TBD`, `TODO`.
- No truncated sentences.
- Fonts are consistent.
- Title text is at least 24pt.
- Body text is at least 11pt.
- Text stays within slide boundaries.

## Geometry

- No accidental overlapping shapes.
- All shapes stay within slide boundaries.
- Minimum slide margin is approximately `0.5"`.
- Arrows connect to correct shapes.
- Repeated elements use consistent spacing.
- Shape colors match theme palette.

## Visual QA

Generate thumbnails:

```bash
qlmanage -t -s 1920 -o /tmp/super-ppt-preview/ output.pptx
```

Check:

- No text overflow or cut-off.
- Diagrams are legible at presentation size.
- Color contrast is sufficient.
- Visual weight is consistent.
- Deck looks professional, not like clipart or plain bullets.

## Diagram Checks

### Architecture

- Layers are distinct.
- Arrows have clear direction.
- Component labels are visible.
- Diagram is not bullet-only.

### Flow/Pipeline

- Direction is consistent.
- Start and end are clear.
- Steps are labeled.

### State Machine

- Start and end states exist.
- All transitions are labeled.
- No unreachable state.

### Swimlane

- Lanes are labeled.
- Flow direction is consistent.
- Handoff arrows are visible.

### Risk Matrix

- Legend exists.
- Color coding is consistent.
- Axes or categories are labeled.

## Auto-Fail Conditions

1. Architecture content rendered as bullets only.
2. Diagram density below target.
3. Same layout repeated 3+ times.
4. Native diagram expected but rendered as image.
5. More than two off-palette colors.
6. Validation script reports failure.
7. Visual review finds text overflow.
8. Theme/template selected before storyline and slide plan are defined.

## Validation Commands

```bash
python3 scripts/validate_pptx.py output.pptx
python3 scripts/quick_outline.py output.pptx
python3 scripts/analyze_pptx_style.py reference.pptx
```
