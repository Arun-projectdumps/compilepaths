# CompilePaths · mark-2

mark-2 replaces mark-1's look with frosted glass on warm light (see **Visual system** below), and changes two things:

1. **Navigation.** The site opens on the 15 shelves only. Clicking a shelf lists its roadmaps, and clicking a roadmap opens it. Each step has its own URL (`#/`, `#/shelf/7`, `#/roadmap/frontend-development`), so the browser back button and shared links work.
2. **Flowchart layout.** Parent blocks run down one central spine. Each block's topics sit together in one card that branches out to the left or right with a dotted connector, alternating sides from one block to the next. In the normal view only parent blocks can be ticked. Clicking a topic card zooms the camera into it, and its topics become tickable there.

All 86 roadmaps are included. Red Teaming is listed as "Coming soon" because its spec has not been written.

## Files

| File | What it is |
|---|---|
| `index.html` | Markup for the three views, plus the script that renders them and keeps progress |
| `styles.css` | The glass visual system, the spine layout and the navigation styles |
| `data.js` | Every shelf, roadmap, block and topic, with their permanent IDs. Generated; do not edit. |

To regenerate `data.js` after changing roadmap content:

```bash
python3 scripts/generate-shelf-specs.py
```

```bash
python3 scripts/export-mock-data.py design/design-mocks/mark-2/data.js
```

To view the mock:

```bash
python3 -m http.server 4174 --directory design/design-mocks/mark-2
```

## The spine layout

- **One row = left branch | parent | right branch.** It is a three-column grid: `1fr | 240–300px | 1fr`, with a 56px gap. The parent always sits in the middle column, on the spine.
- **The spine** is a single 2px line down the centre of the whole roadmap, drawn behind the parents (`.flow::before`) and fading out at both ends.
- **Topic cards.** Each parent's topics form one glass card, at most 330px wide and pushed toward the spine. Inside it, the topics are plain rows split by hairlines, each with its status dot and shared count. One dotted line joins the card to its parent. The card sits a step lower than the parent: a lighter tint and a shorter shadow.
- **Stage markers** are small glass pills sitting on the spine. They are smaller and darker than the blocks, so they read as labels rather than steps.
- **Done states.** A done block takes an amber tint and edge, its own stretch of the spine turns amber, and so do its dotted connector and its topic card's edge. Nothing animates: state changes are instant.
- **The spine stays in the middle at every width.**
  - 700–1100px uses the same three columns, tighter: a 190–240px parent and a 32px gap.
  - Below 700px (phones) the parent sits on the spine, and its topic list splits into a left card and a right card underneath. Each card is joined to the spine by a short dotted branch.
  - Crossing the 700px line redraws the roadmap, so the lists re-split.
  - There is no sideways scrolling at 375px.

## Moving between pages

Opening a shelf or a roadmap takes you inside the tile you clicked: everything else on the page leaves fast, the tile's frame grows until it fills the screen, and the next page closes in inside it. Going back plays it in reverse, a little faster, into the tile you came from. This, and zooming into a topic card, are the only motion on the site, and both run only when you ask for them (apart from the placeholders' shimmer while a slow page loads, below). Nothing that leaves the screen fades; everything moves.

**Rooms.** The frame's glass stays as the next page's background. A shelf's page sits on its shelf tile's glass at the size of the screen (its two tones, bottom-left and top-right), and a roadmap on its roadmap card's glass. The library has none. The page loaded directly at a URL shows its room the same way, with no motion. In CSS these are `--shelf-glass`, `--branch-glass` and `--page-room`, chosen by `data-room` on `<html>`.

**Opening** (a shelf tile, or a roadmap card). Times are in ms from the click; the timings are `OPEN` in `index.html`.

| Beat | When | What moves | Easing |
|---|---|---|---|
| **1. Part** | 0–220 | The page parts around the tile, like the zoom: everything above it goes up and off the screen as one piece, everything below goes down, and the tiles level with it slide out sideways, each side as one piece. The header and footer go with their side. | `cubic-bezier(0.4, 0, 0.7, 0.2)`, accelerating |
| **1. Labels** | 0–200 | The tile's own chips, glyph and text slide out under its edges: the top ones up, the rest down. | same |
| **2. Fill** | 40–460 | A beat later, the tile's frame grows until it fills the screen and ends 8px past every edge, so its rim and corners are off the screen. Its glass grows with it and becomes the room. | `cubic-bezier(0.55, 0, 0.25, 1)` |
| **3. Close in** | from about 400, 360 long | The next page closes in inside the frame, like the zoom's doors in reverse: its top half comes down from above, its bottom half up from below. It starts so that its first pixels show just as the frame holds the screen. | `cubic-bezier(0.2, 0.7, 0.3, 1)`, decelerating |

The next page has landed at about 0.75s. (Every part holds still until 0.82s, then the move ends.)

**Going back** (the browser's back button, a breadcrumb, or the CompilePaths title). The timings are `BACK`.

| Beat | When | What moves | Easing |
|---|---|---|---|
| **1. Part** | 0–200 | The page parts from the middle of the screen: its top half goes up, its bottom half down. | accelerating, as above |
| **2. Shrink** | from about 165, 380 long | The frame shrinks back into the tile you came from. It starts so that its rim comes on the screen just as the page has left it. | `cubic-bezier(0.45, 0, 0.2, 1)` |
| **2. Close in** | same | The page around the tile comes back in step with the frame (same start, length and curve), along the paths it left by. Moving in step means nothing coming back ever reaches the frame before the frame has shrunk past it. | same |
| **2. Labels** | last 180 | The tile's labels slide back in from under its edges as it lands. | decelerating |

The whole back takes about 0.55s.

- **Where you land.** Going back returns the page to where it was scrolled when you left it, with the tile in view (if it would not be, the page scrolls to centre it). The browser's own scroll restoring is switched off, since it would scroll the page you are leaving before it moves.
- **Trackpad swipes.** A two-finger swipe left or right goes back or forward with the same move. Safari would otherwise slide its own picture of the last page across first and then play the move as well, so the page takes the gesture itself: a sideways wheel gesture that nothing under the pointer can scroll counts once it has travelled 120px, once per gesture. The trackpad's momentum keeps sending steps after a swipe, so the next swipe cannot wait for a pause: it is recognised by its direction, or by steps that grow again after nearly stopping (to 2px, or 10% of the last swipe's fastest step). Momentum dies away like that, and a new swipe that cuts it short starts that small; one long swipe speeds up and slows down but does not stop, so it counts once. Pinches (ctrl), shift-scrolling with a mouse and mostly vertical scrolls are left alone. `overscroll-behavior-x: none` keeps Chrome's swipe arrow out of it too.
- **Which moves.** Library → shelf and shelf → roadmap open; the reverse, and roadmap → library (into the shelf's tile), go back. Any other jump, such as an edited address, just shows the page. If the tile is not on the screen, there is no motion.
- **Reduced motion.** With "reduce motion" turned on, every page change is instant.
- **Cut short.** A route change during a move (pressing back mid-way, say) jumps that move to its end at once, then runs the new one.
- **While moving,** the page does not scroll or take clicks.

**Waiting for a slow page.** Every page in the mock is on hand, so pages open at once. A real site may wait on the network; the move does not wait for it. The page parts, the frame fills the screen, and the next page closes in as usual, but as empty glass in its own shapes: the shelf's cards, or a roadmap's toolbars, legend, stage labels, blocks and topic cards. What the tile already told us (the header, breadcrumb and title) is real from the start. Each placeholder runs a shimmer, a soft band of light sweeping across it and resting, cascading down the page.

When the page arrives, it fills the placeholders in place. Each placeholder is paired with the real piece that takes its place (the n-th card with the n-th card, and so on). Inside each one, clipped by its top and bottom edges:
- The bars roll up and out (180ms, accelerating).
- The real content rolls up in, a line at a time (340ms, decelerating, 25ms apart).
- The piece grows to its real height (380ms), and the pieces below make way.

Pieces fill one after another down the page, 20ms apart. Real pieces with no placeholder on screen rise in from below; placeholders with no real piece drop out.

- **To see it,** add `?slow=3000` to the address (for example `http://localhost:4174/?slow=3000`). Every page you open then takes that many milliseconds.
- **Going back** is never slowed, since that page is still on hand. Going back while a page is still loading goes straight back.
- **How it lines up.** The real page is drawn with each paired piece held at its placeholder's height, so at the first frame it lies exactly where the placeholders were. Growing is a change of layout, so it runs on the main thread alongside the compositor's rolling.
- **Placeholders have no blur behind them.** Over the room it shows nothing, and blurring behind many moving panes made them stutter. Their shimmer is painted into each bar (a gradient slid along it) rather than being a layer of its own, for the same reason. It holds still once they fill in.
- The timings are `FILL_IN` (and `FILL` for unpaired pieces) in `index.html`.

**How it is built**

- **Three layers.** While a page moves, the page you come from (or go back to) is lifted out of the flow into a fixed layer, `.page-under`, exactly where it is (or will be) on the screen, with copies of the header and footer. Above it is the frame, `.page-frame`. On top is the real page inside the frame, which can therefore already be scrolled where it belongs. At the end, the outer page goes back into the flow, at the same place on the screen.
- **The frame** is drawn from the tile's own parts: its shadow, its glass (the page background as fixed to the screen, plus the tile's tinted glass) and its rim (the 1px edge, the brighter top edge and the 1px sheen inside it). The glass and the rim are clip paths, so the rim stays one hairline and the corners keep their radius at every size. The colour fields of the glass are laid out at the size of the screen and shown stretched down onto the tile; gradients stretch without loss.
- **One clock.** Every moving part is a compositor animation (transforms, and the frame's clip paths), created paused on its first frame and started once that frame, identical to the page, has been drawn.
- **Nothing finishes early.** Every part holds its end state until the whole move is done. When an animation finishes, Chrome takes its layer apart, which costs frames mid-move, and it stops running clip paths on the compositor for a frame, so the glass would lag behind its rim.
- **Only paths Chrome composites.** Each rim part is the difference of two rounded boxes (`path(evenodd, …)`). Chrome runs that kind of path on the compositor; a single outline with straight cuts at 45° was not run there, and jumped.
- **The roadmap is drawn late.** A roadmap takes a while to draw. Opening one starts the parting and the fill at once, and draws the roadmap only once they are running, hidden above and below the screen, on the same clock. Otherwise the click would wait about 0.3s before anything moved.
- **Sharp text.** Text is only ever moved, never scaled.

**Checked at real speed** with a headless Chrome screencast at 375, 947, 1024 and 1440px, in both themes, for library ↔ shelf, shelf ↔ roadmap and roadmap → library:

- The first frame of the frame matches the tile it replaces, and its last frame matches the page's room.
- A main thread blocked for 250ms mid-move does not stop or tear the frame.
- Frames arrive within 1–2 frame times, the same as the zoom in the same setup.
- The headless setup draws in software. Frames are smoothest by far there with nothing blurred behind, so a real GPU should do at least as well.

**Known small differences**

- The tile's glass also saturates what it sees (by 130%). The frame's copy leaves that out, because filtering the whole background cost frames, so at the first frame the tile is about 1% paler in tone.
- Chrome draws a tile's text on a whole pixel once the tile moves on its own layer, so text can sit up to half a pixel off while it moves. The zoom does the same.

## Zooming into a topic card

Click a topic card, or focus it and press Enter, to zoom in. It only runs when you ask for it. Nothing that leaves the screen fades; everything moves.

The zoom runs in three beats. Times are in ms from the click.

| Beat | When | What moves | Easing |
|---|---|---|---|
| **1. Part** | 0–220 | The page splits in two at the card's centre, background and roadmap panel included, and the halves slide apart like doors. Everything above goes up as one rigid piece, just far enough to clear the top. Everything below goes down. The card's parent block, which is level with it, slides out sideways (on phones, so does the other half of the topic list). The spine and the lit stretch of a done block split at the same line. Behind the page is the zoomed view's backdrop. | `cubic-bezier(0.4, 0, 0.7, 0.2)`, accelerating |
| **1. Travel** | 40–280 | A copy of the card glides, still at its own size, to where its centre will end up. It starts a beat late so the parent block is always ahead of it. | `cubic-bezier(0.55, 0, 0.2, 1)` |
| **2. Grow** | 280–580 | The copy grows around that centre, up to 1.7× (1.45× on phones, less if the list is tall), and its pane gets a little thicker, with a brighter edge and a deeper shadow. | `cubic-bezier(0.3, 0, 0, 1)`, a gentle start and a long settle |
| **3. Make room** | 580–720 | The card widens by a slot on each side and the rows' padding grows by the same amount, so the labels stay exactly where they are. | `cubic-bezier(0.3, 0, 0.1, 1)` |
| **3. Unfold** | from 620, 180 each | Each row's checkbox slides out from under the card's left edge and its dropdown arrow from under the right edge, one row after another (16ms apart, 100ms at most in total). | `cubic-bezier(0.2, 0.8, 0.2, 1)` |
| **3. Labels** | 580–820 | The parent's name rises out of a mask above the card, and the **‹** button slides in from the left edge. | same |

All of it is done within about 0.9s, even for the longest list.

**Zooming out** (the **‹** button, Escape, or a click outside the card) plays the beats backwards, faster, in about 0.7s:

1. 0–190: the controls slide back under the card's edges, from the top row down.
2. 0–160: the heading drops into its mask and the **‹** button slides off the screen.
3. 60–200: the rows close up.
4. 200–440: the card shrinks around its centre. This starts only once the rows have really closed up, so the card never shrinks with its gutters still open.
5. 440–680: the card travels back to its slot while the two halves of the page close around it. Every block returns along the path it left by, slowing as it arrives.

**How the backdrop works**

- Behind the page sits a full-screen room: the page's own lit background under the same faint veil as the roadmap panel, with nothing on it. The gap that opens therefore matches the panel around it, in both themes.
- Over the room lie two sheets. Each is an exact copy of the page background and the roadmap panel, cut at the card's centre. While zoomed, the real panel draws no background of its own, so the sheets take its place without a visible change.
- The sheets move with the content, using the same timing, and each casts a soft shadow onto the room as the gap opens. The panel's edges and colour fields therefore leave with everything else: there is no seam and no left-over panel.

**Keeping the motion smooth and the text sharp**

- **The card's layout.** The copy is laid out at its zoomed size from the start: every size inside it is in `em`, its width included. It is then shown scaled down to exactly the small card's box.
- **One transform.** Travel and growth are a single `transform` (translate, then scale up to 1). The blocks and the page halves move the same way, so everything runs on the browser's own rendering thread, on one clock. Nothing can drift out of step.
  - An earlier version slid with a transform but grew with `left`/`top`/`font-size`. Those two drifted apart while the page was busy, so the card slid, snapped back, grew, then snapped to the middle.
- **Sharp text.** Chrome draws a layer that animates up to scale 1 at full size and shrinks that drawing, so the text stays sharp throughout. At the end it is simply the real layout.
- **Nothing skipped at the start.** The frames that set the zoom up are the expensive ones to draw. So everything is created paused on its first frame, which looks exactly like the page. The clock starts only once that frame has been drawn. Otherwise the start of the motion would be skipped and the card would seem to jump.
- **Measuring at real speed.** This was checked at real speed with a headless Chrome screencast. Every frame arrived within 20ms at 375, 947, 1024 and 1440px, both ways.
- **Main-thread steps.** The rows making room and the controls sliding out change layout, so they run on the main thread together, and only after the card has landed.
- **Line breaks.** Each label keeps the line breaks it had in the small card, so nothing re-wraps and the card's height never jumps.
- **Exiting blocks** only translate.

**Implementation**

- Everything runs on the Web Animations API (the timings are the `ZOOM_IN` and `ZOOM_OUT` tables in `index.html`), so any frame can be paused and inspected.
- With "reduce motion" turned on, every duration is 0 and the zoom goes straight to its end state, both ways.

**While zoomed**

- Each row has a checkbox and a dropdown arrow.
  - The checkboxes work and use the same permanent IDs as everywhere else.
  - The dropdown arrow is a design placeholder for now and is not interactive.
- The rest of the page freezes:
  - The page is `inert` (no clicks, no keyboard focus). This is set only once the card has landed, so restyling the page doesn't add to the cost of the first frames.
  - Scrolling is locked.
  - The page is not painted at all, apart from the backdrop.
  - The roadmap is never re-rendered.
  - A very long list scrolls inside the zoomed view.

## Visual system: frosted glass, light and dark

The site uses one material, frosted glass, over a softly lit background, in two themes. Every colour is a token at the top of `styles.css`; the rules only use tokens, and the two themes differ only in their token values. It deliberately avoids the look of generated sites: no blue-to-violet gradients, no gradient text, no glows.

- **Stone (default, light).** Milky white glass on soft stone (`#e3e1dc`), lit by soft pools of pale stone, sage and teal-grey, with neutral grey shadows. Near-black text. The accent is pine green (`#2f5d4a`).
- **Graphite (dark).** Smoky neutral glass on near-black (`#08090a`), lit by two distinct soft grey pools (top left, bottom right) with dark space between. Depth comes from each glass level being a step lighter, with near-invisible edges and light shadows. Three text greys. The accent is a muted sage (`#8cc4a2`).
- **Switching.** The round sun/moon button in the header switches theme. The choice is saved in `localStorage` (`compilepaths-theme`). A small script in `<head>` applies it before the first paint, so the dark theme never flashes light.
- **Glass.** Every surface is a frosted pane: a tint, `blur(24px)`, a 1px edge that is brighter along the top, and a soft shadow. It comes in three thicknesses:
  - **Thickest:** parent blocks.
  - **Middle:** topic cards, shelf tiles and roadmap cards.
  - **Thinnest:** controls.
  - The roadmap panel is a very faint pane with no blur, so the blocks on it still see the lights behind.
- **Accent.** It is used only for progress and for things that are done: ticks, done blocks with their spine and connectors, the progress bar and ring, and the Continue button.
- **Labels.** These are flat muted tones: Pick one is olive, Project is dusty clay-grey in light and clay in dark, shared counts (↔) are taupe-grey in light and grey in dark. Each shelf is lit by two muted tones of its own, from one stone, slate, sage and teal-grey family (`LOOK` in `index.html`). In the light theme each tint is laid down twice so it does not wash out.

## Progress

- Ticks are stored under one shared key with the permanent IDs from `catalog/id-registry.json`. Ticking Version Control in Frontend therefore shows it done in every other roadmap that uses `block-version-control`: 27 roadmaps.
- The header pill counts topics completed overall. Inside a roadmap, its ring shows that roadmap's percentage.
- Branch cards show each roadmap's progress before you open it.
- Storage is `localStorage`, for the mock only.
