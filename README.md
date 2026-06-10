# super-ppt-skill

Enterprise technical PPT generation skill for AI agents.

## Features

- 7-step human-designer workflow: content first, style last
- Two built-in themes: `enterprise-heavy` and `ai-consulting-clean`
- Native editable PPTX shapes (architecture diagrams, flowcharts, swimlanes, tables, risk matrices)
- Integrates with [arch-diag-skill](https://github.com/junchenghuo/arch-diag-skill) for complex architecture diagrams
- Validation and visual QA pipeline

## Workflow

1. **Analyze Source Content** - Extract claims, facts, architecture, flows, risks
2. **Build Storyline Outline** - Chapters, takeaways, narrative structure
3. **Assign Slide Types** - Match content to visual format
4. **Select Visual Style** - Theme decision tree (after structure is locked)
5. **Generate PPTX** - python-pptx with native shapes
6. **Validate** - Automated checks via `scripts/validate_pptx.py`
7. **Visual QA** - Thumbnail inspection, overlap/truncation check

## Structure

```
super-ppt-skill/
├── SKILL.md                  # Main skill instructions
├── references/
│   ├── storyline-planning.md # Outline-first methodology
│   ├── slide-types.md        # Slide type catalog
│   ├── design-system.md      # Theme specs & timing rules
│   ├── quality-checklist.md  # Red lines & auto-fail conditions
│   ├── technical-diagrams.md # Diagram patterns
│   └── arch-diag-integration.md # Architecture diagram embed modes
├── scripts/
│   ├── validate_pptx.py      # PPTX validator
│   ├── analyze_pptx_style.py # Reference template style extractor
│   ├── quick_outline.py      # PPTX content quick viewer
│   └── register_arch_asset.py
└── assets/
    └── themes/               # Theme JSON definitions
```

## Requirements

- Python 3.9+
- `python-pptx` >= 1.0
- macOS `qlmanage` for preview thumbnails (optional)

## License

MIT
