---
name: super-ppt
description: Enterprise technical PPT generation skill for architecture diagrams, flowcharts, state machines, swimlanes, risk matrices, project handoffs, annual summaries, and architecture reviews. Use when creating or improving technical presentations that require native editable PPTX shapes, structured diagrams, formal enterprise themes, visual QA, and PowerPoint validation.
---

# SuperPPT - Enterprise Technical PPT Skill

## Quick Reference

| Task | Guide |
|------|-------|
| Build outline and storyline | Read [references/storyline-planning.md](references/storyline-planning.md) |
| Select slide types | Read [references/slide-types.md](references/slide-types.md) |
| Build technical diagrams | Read [references/technical-diagrams.md](references/technical-diagrams.md) |
| Build architecture diagrams | Use adjacent Skill `../arch-diag-skill/` first |
| Extract/apply visual style | Read [references/design-system.md](references/design-system.md) |
| Run quality checks | Read [references/quality-checklist.md](references/quality-checklist.md) |
| Analyze reference template | `python3 scripts/analyze_pptx_style.py <file.pptx>` |
| Validate output | `python3 scripts/validate_pptx.py <output.pptx>` |
| Register architecture asset | `python3 scripts/register_arch_asset.py <diagram.html> --manifest <manifest.json>` |

## Core Workflow

Follow the same order a human presentation designer would use: content first, structure second, visual style last. Do not start from a template or theme before the storyline and slide plan are clear.

### Step 1: Analyze Source Content

1. Read the user's source document, outline, Markdown, or existing deck.
2. Identify audience, purpose, decision context, core message, constraints, and expected depth.
3. Extract raw material into reusable content blocks: claims, facts, architecture, flows, risks, metrics, decisions, examples, and conclusions.

### Step 2: Build Storyline Outline

Create a deck-level storyline before choosing styles:

1. Define the one-sentence main message.
2. Group source material into chapters.
3. Give each chapter a clear narrative role: context, problem, architecture, implementation, risk/control, roadmap, conclusion.
4. Draft the slide list with one key takeaway per slide.
5. If the chapter structure is uncertain or the deck is high-stakes, ask the user to confirm the outline before generating slides.

Read [references/storyline-planning.md](references/storyline-planning.md) for the required outline format.

### Step 3: Assign Slide Types and Visual Evidence

Assign each slide to a slide type from [references/slide-types.md](references/slide-types.md):

- Architecture content → Architecture Diagram
- Sequential process → Flow/Pipeline
- State transitions → State Machine
- Multi-actor process → Swimlane
- Risk/defense layers → Risk Matrix
- Before/After or options → Comparison
- Metrics → Stats Callout
- Summary/Action items → Conclusion

For every slide, decide the primary visual object before deciding the final theme: architecture image, native diagram, table, comparison, timeline, screenshot, chart, or cards.

If any section requires a complex enterprise architecture diagram, use `../arch-diag-skill/` before building the slide. SuperPPT is responsible for the deck; `arch-diag-skill` is responsible for architecture diagram layout quality.

### Step 4: Extract or Select Visual Style

Only after the outline, chapter structure, and slide types are fixed, choose or extract the visual style.

If user provides a reference `.pptx`, run `python3 scripts/analyze_pptx_style.py <ref.pptx>` to extract slide count, colors, fonts, shape types, and media usage. Use the result as a style reference, not as the source of content structure.

If no reference deck is provided, select one built-in theme:

| Theme | When to Use |
|-------|------------|
| `enterprise-heavy` | Screenshots/evidence, formal report, annual summary, leadership/customer audience |
| `ai-consulting-clean` | Pure text/markdown input, architecture review, technical proposal, migration plan |

Theme JSON files live in `assets/themes/`.

### Step 5: Generate PPTX

Use `pptxgenjs` and keep diagrams native-editable.

For architecture slides:

1. Use `../arch-diag-skill/` to design and validate the architecture diagram as `HTML + SVG`.
2. Inspect the diagram preview for flow direction, spacing, icon/text collisions, and grid alignment.
3. If the user requires fully editable PPT content, recreate the diagram with native PPT shapes using the architecture diagram as the blueprint.
4. If the user prioritizes visual fidelity or time, export the architecture diagram to PNG and embed it as an image, but clearly mention that the embedded architecture diagram itself is not native-editable.
5. Do not invent a separate architecture layout inside SuperPPT when `arch-diag-skill` can handle it.
6. Use `scripts/register_arch_asset.py` to record architecture diagram source files that must travel with the PPT.

Hard rules:

- All diagrams must be editable PPT shapes: `rect`, `roundRect`, `ellipse`, `line`, arrows.
- Do not paste screenshots of diagrams unless the user explicitly asks for image-only output.
- At least 60% of content slides should contain structured graphics.
- Never repeat the same layout 3 times consecutively.
- Use the selected theme's fonts, colors, and spacing.

### Step 6: Validate

Run:

```bash
python3 scripts/validate_pptx.py <output.pptx>
```

Checks include:

- Slide count and placeholder text
- Basic theme and font consistency
- Slide dimensions
- Presence of native shapes
- Empty or suspicious text

### Step 7: Visual QA

Generate thumbnails and inspect visually:

```bash
qlmanage -t -s 1920 -o /tmp/super-ppt-preview/ <output.pptx>
```

Fix overlaps, text truncation, crowded diagrams, inconsistent spacing, and poor visual hierarchy before reporting completion.

## Quality Red Lines

- No bullet-only architecture slides.
- No image-only diagrams when native PPT shapes are expected.
- No same-layout repetition 3+ times in a row.
- No text overflow or clipped labels.
- No unvalidated output.
- No `oval` shape in pptxgenjs; use `ellipse`.
- No theme-first generation: never choose a template and then force content into it before outline and slide-type planning.

## Dependencies

- `pptxgenjs` for PPTX generation.
- `python3` standard library for included validation scripts.
- Optional: `python-pptx` for richer analysis if available.
- Optional: `markitdown` for extracting text from decks.
- macOS `qlmanage` for preview thumbnails.
- Adjacent Skill: `/Users/imac/midCreate/agentSys/V1/Skill/arch-diag-skill/` for enterprise architecture diagrams.

## File Locations

- Skill home: `/Users/imac/midCreate/agentSys/V1/Skill/super-ppt-skill/`
- Architecture diagram Skill: `/Users/imac/midCreate/agentSys/V1/Skill/arch-diag-skill/`
- Recommended temp workdir: `/var/folders/kc/npm3sryx38sc7sg3kdgtfp780000gn/T/opencode/`
- Recommended output dir: `/tmp/super-ppt-output/`
