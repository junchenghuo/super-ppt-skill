# SuperPPT Technical Diagrams - pptxgenjs Patterns

For complex enterprise architecture diagrams, first use adjacent `../arch-diag-skill/` to design and validate the diagram. Then either recreate it as native PPT shapes or embed the exported PNG according to `references/arch-diag-integration.md`.

## Common Setup

```javascript
const pptxgen = require("pptxgenjs");
const pres = new pptxgen();

pres.defineLayout({ name: "WIDE", width: 13.33, height: 7.5 });
pres.layout = "WIDE";
```

## Architecture Diagram

```javascript
function addArchitectureSlide(pres, config) {
  const slide = pres.addSlide();
  const { title, layers, theme } = config;

  slide.addText(title, {
    x: 0.5, y: 0.3, w: 12, h: 0.6,
    fontSize: 28, fontFace: theme.fonts.title,
    color: theme.colors.primary, bold: true
  });

  const startY = 1.2;
  const layerH = 1.1;
  const layerGap = 0.15;
  const marginX = 0.8;
  const totalW = 11.5;

  layers.forEach((layer, li) => {
    const y = startY + li * (layerH + layerGap);

    slide.addShape("rect", {
      x: marginX, y, w: totalW, h: layerH,
      fill: { color: theme.colors.background },
      line: { color: theme.colors.secondary, width: 1 }
    });

    slide.addText(layer.name, {
      x: marginX + 0.1, y: y + 0.1, w: 1.8, h: 0.9,
      fontSize: 12, fontFace: theme.fonts.body,
      color: theme.colors.text, valign: "middle", bold: true
    });

    const compStartX = marginX + 2.0;
    const compW = (totalW - 2.3) / layer.components.length - 0.1;
    layer.components.forEach((comp, ci) => {
      const x = compStartX + ci * (compW + 0.1);
      slide.addShape("roundRect", {
        x, y: y + 0.2, w: compW, h: 0.7,
        fill: { color: theme.colors.secondary },
        line: { color: theme.colors.primary, width: 0.5 },
        rectRadius: 0.05
      });
      slide.addText(comp, {
        x, y: y + 0.2, w: compW, h: 0.7,
        fontSize: 11, fontFace: theme.fonts.body,
        color: "FFFFFF", align: "center", valign: "middle"
      });
    });

    if (li < layers.length - 1) {
      slide.addShape("line", {
        x: marginX + totalW / 2, y: y + layerH,
        w: 0, h: layerGap,
        line: { color: theme.colors.muted, width: 1.5, endArrowType: "triangle" }
      });
    }
  });
}
```

## Flow/Pipeline

```javascript
function addFlowSlide(pres, config) {
  const slide = pres.addSlide();
  const { title, steps, theme } = config;

  slide.addText(title, {
    x: 0.5, y: 0.3, w: 12, h: 0.6,
    fontSize: 28, fontFace: theme.fonts.title,
    color: theme.colors.primary, bold: true
  });

  const startX = 0.8;
  const startY = 2.5;
  const stepW = 1.8;
  const stepH = 1.0;
  const arrowW = 0.5;

  steps.forEach((step, i) => {
    const x = startX + i * (stepW + arrowW);
    slide.addShape("roundRect", {
      x, y: startY, w: stepW, h: stepH,
      fill: { color: i === 0 ? theme.colors.primary : theme.colors.secondary },
      rectRadius: 0.08
    });
    slide.addText(step.label, {
      x, y: startY, w: stepW, h: stepH,
      fontSize: 12, fontFace: theme.fonts.body,
      color: "FFFFFF", align: "center", valign: "middle", bold: true
    });
    if (i < steps.length - 1) {
      slide.addShape("line", {
        x: x + stepW, y: startY + stepH / 2,
        w: arrowW, h: 0,
        line: { color: theme.colors.accent, width: 2, endArrowType: "triangle" }
      });
    }
  });
}
```

## Shape Type Reference

| pptxgenjs Shape | Use For |
|----------------|---------|
| `rect` | Layers, lanes, grid cells, backgrounds |
| `roundRect` | Components, steps, states, cards |
| `ellipse` | Start/end nodes, milestones, indicators |
| `line` | Arrows, connectors, timelines, separators |
| `triangle` | Decision indicators, hierarchy |

Important: do not use `oval`; use `ellipse`.

## Arrow Patterns

```javascript
// Straight arrow
{ line: { endArrowType: "triangle", width: 1.5 } }

// Bidirectional
{ line: { beginArrowType: "triangle", endArrowType: "triangle" } }

// Dashed connector
{ line: { dashType: "dash", width: 1 } }
```
