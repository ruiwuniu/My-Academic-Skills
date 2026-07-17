# Scientific Figure Design Rules

## Figure Contract

Complete this compact specification before drawing:

| Field | Required content |
|---|---|
| Scientific claim | One sentence that the figure must communicate without the main text |
| Evidence class | Exact data/geometry/topology, conceptual mechanism, or a labeled mixture |
| Target | Venue, single/double column, final width and height |
| Panel map | Panel purpose and left-to-right/top-to-bottom reading order |
| Invariants | Values, graph edges, directions, equations, symbols, units, and labels that cannot change |
| Encodings | Meaning of every color, line style, marker, enclosure, arrow, and size difference |
| Provenance | Data, code, model, manuscript equations, and any external assets |
| QA | Final-size, grayscale, clipping, overlap, and caption checks |

If the figure cannot be summarized in one sentence, split it or demote secondary material.

## IEEE-Oriented Geometry

- Use the actual target size while designing. Typical starting widths are approximately `3.5 in` for a single column and `7.16 in` for a double column; verify the target journal template.
- Prefer 7--9 pt final-size text. Keep essential node labels and equations at or above about 7.2 pt when space permits.
- Use line widths of at least 0.8 pt at final size; make principal curves or edges 1.0--1.4 pt.
- Keep panel letters bold, aligned, and consistent. Short panel titles should describe roles, not restate the caption.
- Reserve margins explicitly. Do not allow external arrows, legends, or panel letters to sit on the canvas boundary.

## Hierarchy and Color

- Use neutral charcoal for structure and at most two main semantic hues unless the science requires more classes.
- Start from a color-vision-safe palette such as Okabe--Ito. Useful anchors are blue `#0072B2`, orange `#D55E00`, green `#009E73`, sky `#56B4E9`, vermilion `#D55E00`, and purple `#CC79A7`.
- Never encode a scientific distinction by hue alone. Pair color with line style, shape, marker, label, or enclosure.
- Use light tints for regions and strong colors for the boundary or emphasized mechanism.
- Check a grayscale rendering. The reading order and emphasized mechanism should survive.

## Multi-Panel Figures

- Assign one job to each panel: system, transformation, mechanism, evidence, or design implication.
- Use arrows between panels only for a real causal, computational, or logical relation.
- Avoid giving every box equal weight. The novel physical law should have the strongest contrast or largest type.
- Keep equations sparse. One central equation per panel is a good default; move derivations to the manuscript.
- Use a shared baseline, aligned titles, and consistent internal padding.

## Directed Networks and Flow Schematics

- Use explicit coordinates for small semantic networks. Automatic layouts may change the scientific reading order or hide reciprocal edges.
- Draw open-system injections and withdrawals across the system boundary, not merely as text beside nodes.
- Separate ordinary transport from return, rework, or feedback using both color and line style.
- For reciprocal edges, use different curvature values or straight-plus-curved routing so both arrowheads remain visible.
- Enclose a feedback SCC with a light region and a labeled boundary. Keep its internal directed cycle visible.
- Put stock variables inside or directly under nodes; avoid repeated floating labels.
- Label a representative edge when all edges share the same variable class. Do not repeat identical symbols on every edge.
- Explain edge width only when it is quantitatively mapped to weight. Otherwise use uniform width.
- Keep arrowheads away from node boundaries with connection shrink or explicit endpoint geometry.

## Exactness Gate

Use deterministic Python when the figure contains any of the following:

- quantitative axes, values, error bars, confidence intervals, or fitted curves;
- exact network topology, arrow direction, SCC membership, or weighted edges;
- equations, mathematical symbols, or state-transition logic;
- geometric relations whose placement carries meaning;
- images derived from measured or simulated data.

Conceptual illustration can simplify physical appearance, but label the simplification and preserve causal direction. Never invent evidence or use generated decoration in a way that could be mistaken for observed data.

## Export and QA Checklist

1. Save source code and derived data separately from originals.
2. Export PDF and SVG from the same figure object.
3. Export PNG at 300 dpi minimum; use 600 dpi for line-heavy diagrams when practical.
4. Embed TrueType fonts in PDF (`pdf.fonttype = 42`) and avoid Type-3 fonts.
5. Confirm the PDF media box equals the intended final size.
6. Inspect the rendered PDF, not only the interactive Matplotlib window.
7. Verify panel labels, mathematical symbols, units, arrow direction, and caption terminology.
8. Inspect at 100% final size and at a small thumbnail.
9. Inspect grayscale and color-vision-deficiency behavior.
10. Check that no text, arrowhead, curve, or enclosure is clipped or overlapping.
