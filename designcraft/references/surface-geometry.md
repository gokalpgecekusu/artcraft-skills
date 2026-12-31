# DesignCraft — Geometry, offsets, pages and guides

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 5. Coordinates, text offsets and page indices

- Points (1/72 in), y down, spread space; page indices for `render_page`/`export_png` are
  0-based; commands that create items take `spread` (body index,
  `{"kind":"parent","index":0}`, or `{"kind":"doc","index":n}`) (`docs/mcp.md`). `pointer`
  events may use `"space": "screen"` (egui points, see `ui_inspect` → `canvasRect`).
- **Binding changes what a spread means:** with `binding: rightToLeft` page 1 is the left page and
  the spread order runs right to left, so on a facing spread the first page starts at `x = 0` and
  the second at `x = page width`. Read `document.inspect` spreads rather than assuming left to right
  (`crates/doc/src/lib.rs` `right_to_left_binding`).
- `guide.*` and `layout.moveColumnGuide` take `page` as the page's index **within its spread**;
  `document.inspect` page `index` is absolute and each spread lists its own `pages` array — map
  between them by position.
- Story text positions are UTF-8 byte offsets (é = 2 bytes; — and は = 3): `anchor`/`focus`,
  `start`/`end`, `pos`, story `length`, overset position; an offset inside a character snaps to
  its start — except in `story.replaceRange`, where it, an `end` past the story, or a crossed
  range is an error that leaves the story unchanged (`docs/mcp.md` "Text offsets").
- `layout.pages.insert` takes `count` 1–9999 and `after` as a 0-based page index (default: the last
  page) (`crates/engine/src/cmd/layout.rs`).
- `layout.pages.delete` and `layout.pages.applyParent` take `pages: [0-based indices]`; an index
  at or past `page_count`, or a list entry that is not a whole number, is an error naming the page
  count. Their replies are `{deleted}` and `{applied}`, counting a repeated index once
  (`crates/engine/src/cmd/layout/registry.rs` `page_indices`, `distinct_pages`).
- **Hyperlink page destinations are 1-based and validated** (`crates/engine/src/cmd/interactive.rs`
  `dest_param`): `page 0`, a page past the end, and a value that would truncate where `usize` is
  32 bits are refused with the page count in the message, instead of becoming page 1 or being
  dropped from the export.

## 6. Guides and custom column guides

### Ruler guides

| Command | Params / result |
|---|---|
| `guide.add` | `{orientation: horizontal\|vertical\|both, position, point?: [x,y], spread?, page?, at?, spreadGuide?, liquid?}` → `{page, index}` or `{guides: [...]}` for `both` |
| `guide.move` | `{spread?, page, index, position}` → null |
| `guide.moveBy` | `{dx?, dy?, guides?: [{spread?, page, index}]}` (default: selected) → `{moved}` |
| `guide.list` | `{spread?}` → `[{page, index, orientation, position, spread, selected}]` |
| `guide.select` | `{page, index}` or `{guides: [...]}`, `add?`, `toggle?` → `{selected}` |
| `guide.selectAll` | `{spread?}` (menu Edit, `Cmd+Alt+G`) → `{selected}`; skips locked/hidden layers |
| `guide.deselect` | `{}` |
| `guide.delete` | `{page, index}` or `{}` for the selection → `{deleted}` |
| `guide.deleteAll` | `{spread?}` → `{deleted}` |
| `layout.createGuides` | `{rows?, columns?, rowGutter?, columnGutter?, fitTo?: margins\|page, removeExisting?, spread?, page?}`; rows/columns 0–1000 |

- Positions are spread coordinates and must be finite, within ±1,000,000 pt. At most 10,000 guides
  per `guide.add`/`layout.createGuides` (`crates/engine/src/cmd/guides.rs`).
- Guides live on a page, on the active layer (`guide.add`). `spreadGuide: true` makes a guide cross
  the pasteboard; `liquid: true` makes a Page-tool liquid guide (page guides only).
- `view.lockGuides {on?: bool}` (UI command, `Cmd+Alt+;`) only blocks pointer dragging and persists
  in `ui.json`; commands still move a guide unless the guide or its layer is locked/hidden
  (`Guide::editable_in`, `crates/doc/src/page.rs`). Put guides on a layer and lock the layer to
  protect them from commands.
- Dragging snaps along the guide's axis to other guides, margins, columns, bleed, page and object
  edges/centres, and the document grid; Shift snaps to ruler ticks, Cmd suspends snapping
  (`crates/ui-egui/src/canvas.rs` `guide_spot`, `crates/tools/src/snap.rs` `Gesture::Guide`).

### Column guides

Column positions are stored per page (`Columns.positions`: 2 × count offsets from the margin box's
left edge) and validated: finite, ascending, first 0, last margin width, ≤ 216 columns
(`crates/doc/src/page.rs` `valid_column_positions`, `MAX_COLUMNS`).

| Command | Params / result |
|---|---|
| `view.lockColumnGuides` | `{on?: bool}` (default: toggle) → `{locked}`; document setting, default **true**, saved in the document and IDML `ColumnGuideLocked` |
| `layout.moveColumnGuide` | `{spread?, parent?, page, gutter, position}` → `{positions, left}`; refuses while column guides are locked |
| `document.inspect` | each page has `columns` (count), `gutter`, `customColumns`, `columnRects` |
| `layout.marginsAndColumns` | keeps custom positions unless `columns` or `gutter` changes; margin-width changes scale them |
| `file.place {autoflow}`, `layout.pages.insert`, `layout.parents.new` | carry custom positions to new pages/parents; pages that cross the spine mirror them |

- `gutter` 0 is the gutter between the first two columns. `position` is the new left edge of that
  gutter in spread x. Both edges move together, keeping the gutter width, clamped to neighbouring
  gutters/margins. The reply's `positions` are offsets from the margin-box left edge; `left` is in
  spread x.
