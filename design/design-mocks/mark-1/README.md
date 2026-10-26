# CompilePaths · mark-1

A static prototype of the home page library and one interactive roadmap.

- `index.html`: header, metric pill, the 15-shelf catalog, and the Frontend and Full-Stack roadmaps from Shelf 1. Both use real parent blocks, sub-blocks, checkpoints and permanent IDs from `catalog/id-registry.json`.
- `styles.css`: the full depth system.

Open it through any static server, for example:

```bash
python3 -m http.server 4173 --directory design/design-mocks/mark-1
```

Tick something in Frontend, then switch to Full-Stack: shared IDs (Internet, HTML, Git…) are already ticked. That is the cross-roadmap progress model working on real data. Progress is kept in `localStorage` for the mock only.

## The three optical tiers

| Tier | What | Material | How it is separated |
|---|---|---|---|
| 1 | Roadmap nodes (parents and children) | Frosted glass, tinted | Highest blur, two-layer shadow, luminous edges, top bevel |
| 2 | Buttons, toggle, select, segmented control | Opaque velvet slate | No blur and no glow; rim light plus a short contact shadow |
| 3 | Page canvas, shelf sub-canvases, roadmap backdrop | Matte, low-frequency gradients | No shadows, near-invisible edges, nothing sharp |

### Tier 1: nodes look highest

- **Two-layer occlusion shadow.** A wide, soft, offset shadow fakes ambient occlusion from a high object (`0 34px 70px -18px`). A tight, dark contact shadow (`0 2px 4px`) anchors it. The negative spread keeps the wide shadow under the card instead of leaking out the sides, which is what makes it read as height rather than glow.
- **Light from above.** Every node has a brighter top border (`border-top-color`), a 1px inset bevel (`inset 0 1px 0 rgba(255,255,255,.18)`) and a centred glint on the top edge (`::before`). The eye reads these as one light source above the page.
- **Real refraction.** `backdrop-filter: blur(22px) saturate(140%)` sits over the roadmap backdrop's soft colour fields, so the glass picks up colour instead of looking like a grey overlay.
- **Parent vs child.**

  | | Parent | Child |
  |---|---|---|
  | Size | Larger | Smaller |
  | Tint | Stronger blue-indigo | Lighter blue-violet |
  | Shadow | Longer | About half as far |
  | Edge | Brighter, 0.16 alpha | 0.12 alpha |

  Children sit visibly lower than their parent while still floating above the canvas.
- **Types and states.**
  - Choice blocks are indigo-tinted, checkpoints coral-tinted, and Optional blocks and items use dashed edges with no tint.
  - A done item fills with colour, its edge brightens, and it gains a soft halo. Done parents also light their spine joint and the connector to their children, so the next step stands out.

### Tier 2: controls are tactile, but are not nodes

- Controls are **opaque**, with a vertical slate gradient. Because nothing shows through them, they can never be mistaken for glass nodes.
- **Rim light** (`inset 0 1px 0 rgba(255,255,255,.07)`) over a dark inner bottom edge gives a velvety, pressable look. The outer shadow is short (`0 2px 6px`), so controls sit just above the canvas and clearly below the nodes.
- Pressed and on states go **inward** (inset shadows on the active segment, the toggle track and the progress trough) instead of glowing outward the way done nodes do.
- One primary button (Continue) uses the accent fill. Everything else stays slate, so controls never compete with the roadmap.

### Tier 3: the canvas stays out of the way

- **Base colour.** The canvas is `#090a0e` with two very large, very faint radial washes, all low spatial frequency. There are no noise textures, grid lines or sharp gradients for the eye to catch on.
- **Shelf cards.** These are uniform 4:3 sub-canvases with a 20px radius. They are built only from broad radial "landscape" fields (a glowing ridge, side light and sky haze), plus a blurred dark horizon band. Their edge is a 4.5% white inset line: just enough to define the shape.
- **Roadmap backdrop.** It is darker than the page and is the only place with richer colour fields, because the glass nodes need something behind them to refract.
- **Spine and connectors.** These are 7–9% white lines that only brighten for completed blocks.

## Other rules followed

- **No movement.** There are no animations or transitions anywhere: depth is communicated through static light, blur and shadow only. Continue jumps straight to the next unfinished block.
- **No flat greys.** Child glass uses a cool blue-violet tint instead of neutral white alpha, and every dark surface leans blue.
- **Anchored metadata.** Each shelf card has its name and a smaller description centred below it, outside the rounded edge.
- **Metric pill.** It is the one small frosted element outside the roadmap (`blur(12px)`, `1px rgba(255,255,255,.15)` stroke). It shows topics completed and a ring for the current roadmap's percentage.
- **Narrow screens.** Below 760px the tree becomes a stacked list (parent, then its children) with the spine kept on the left, and there is no horizontal scrolling at 375px.
- **Accessibility.** Every tick is a real checkbox with a label, focus is visible on everything, controls use `aria-pressed` and the progress bar has values. The design works in dark mode only, by intent.

## Not in this mock

- The resource side panel (videos and free certificate courses).
- Sign-in.
- Search.
- The other 84 roadmaps. The data is ready in `catalog/` and `scripts/shelves/`.
