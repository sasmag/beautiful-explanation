---
title: "Navigable chart structures: Zong et al. 2022 'Rich Screen Reader Experiences for Accessible Data Visualization' (Olli), the Olli repository, and Data Navigator"
author: Jonathan Zong, Crystal Lee, Alan Lundgard, JiWoong Jang, Daniel Hajas, Arvind Satyanarayan (MIT Visualization Group); Olli maintainers (umwelt-data); Frank Elavsky, Lucas Nadolskis, Dominik Moritz (CMU Data Interaction Group)
year: 2022 (Zong et al., Computer Graphics Forum / EuroVis, Best Paper Honorable Mention); 2023 (Data Navigator, IEEE TVCG); repositories current
url: https://vis.mit.edu/pubs/rich-screen-reader-vis-experiences/ ; https://github.com/umwelt-data/olli ; https://dig.cmu.edu/data-navigator/
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Three related sources read together. (1) Zong et al. 2022, HTML version on the MIT Visualization Group page: read
abstract, introduction, the three design dimensions (section 3) and parts of the study findings and discussion;
the study protocol was skimmed. (2) Olli's README (the mitvis/olli repository now points to umwelt-data/olli).
(3) Data Navigator's project homepage (not the paper). Correction to the brief that set this strand: Data Navigator
comes from Carnegie Mellon's Data Interaction Group, not the MIT Visualization Group.

## Key points
Zong et al. 2022:
- Status quo: alt text plus a data table, or ARIA labels on each mark that screen readers linearise into a list.
  Alt text "requires blind readers to accept the author's interpretation"; tables "undo the benefits of
  abstraction" by forcing sequential reading. Cited prior work: screen-reader users spend 211% more time and are
  61% less accurate extracting information from charts.
- Co-designed with Daniel Hajas, a blind researcher; evaluated with 13 blind and visually impaired readers in
  90-minute remote sessions.
- Three design dimensions:
  - **Structure**: form (list, table/grid, tree) and entities (data slices, encodings such as axes and legend,
    or **annotations**). Trees let users read a summary at the root and descend for details on demand. A binary
    tree over the x-domain lets a user binary-search a line chart.
  - **Navigation**: *structural* (up/down a level, sideways between siblings, *lateral* to the equivalent node in
    a neighbouring facet), *spatial* (move in screen directions, e.g. to the grid cell below), *targeted* (jump to a
    named place without traversing). Known start points (Home/End) reduce disorientation.
  - **Description**: content (which semantic level), composition (order: e.g. say the tree level first, but only
    when the level changes) and verbosity.
- Placing an encoding tree and an annotation tree as sibling branches lets a reader either follow the author's
  narrative or interpret the data first (agency; cf. Lundgard and Satyanarayan).
- Findings: hierarchical and segmented presentation, cursors and "roadmaps" for orientation; preferences for
  verbosity, speed and order varied widely and did not track education or data experience - so customisation matters.
Olli repository (current):
- "Olli is a library for converting data representations into accessible text structures for screen reader
  users", with a hypergraph core supporting visualisations and arbitrary diagrams.
- Adapters for Vega, Vega-Lite, Observable Plot and Bluefish; renders an accessible ARIA tree view; packages for
  a visualisation domain (tokens, dialogs, keybindings) and a diagram domain (direct hyperedge authoring).
Data Navigator (homepage):
- "A JavaScript library that enables keyboard, screen reader, and multi-modal navigation of data structures and
  visualizations." Graph-based (nodes and edges), so list, tree, spatial or network structures can all be built;
  navigation rules are abstracted as "commands" so keyboard, touch, voice and gesture map to the same moves.
- Renders a **semantic HTML layer on top of any graphic** (SVG, canvas, raster, WebGL), so interactive elements can
  be real `button` elements; framework- and chart-library-agnostic (D3, Vega-Lite, Bokeh named).
- Motivation listed: navigable structure is hard to build and usually ignored; only mouse input is treated well;
  charts render as semantics-less SVG or raster.

## Short quotes (optional, each < 40 words)
- Hajas: "I want to see the global trend, which is why sighted people rely on visualization."
- Hajas on spatial navigation: he "would not give up [spatial navigation] because it makes me believe I'm actually interacting with a visualization."

## Why it matters for this wiki
An explanation generator already has the structure these tools need: the chart spec (Vega-Lite) and, for diagrams,
the node/edge graph (Mermaid, D2, Bluefish). Emitting that structure as a navigable tree is cheap and is a far better
non-visual experience than one alt string. The annotation branch maps onto this wiki's
[annotation layer](../../wiki/concepts/annotation-layer.md). Used in
[Olli and Data Navigator](../../wiki/entities/olli-and-data-navigator.md) and
[accessible interactive figures](../../wiki/concepts/accessible-interactive-figures.md).
