---
name: python-scientific-plotting
description: Create and validate publication-ready and interactive scientific plots in Python with Matplotlib, Seaborn, Plotly, Cartopy, Basemap, and PyVista. Use for 2D or 3D charts, statistical graphics, maps, geospatial data, meshes or volumes, figure export, and visual-quality review, including requests for 科学绘图、统计图、地图 or 三维可视化.
---

# Python Scientific Plotting

Create scientifically honest, reproducible figures with clear units, explicit uncertainty, appropriate scales, and a format matched to the delivery context.

## Choose the library

| Need | Default |
| --- | --- |
| Publication-quality static 2D/3D figure or complete control | Matplotlib |
| Statistical distributions, categories, correlations, heatmaps | Seaborn on a Matplotlib axis |
| Browser interaction, hover, zoom, dashboards, exploratory 3D | Plotly |
| New geographic / meteorological map | Cartopy |
| Reproduce or maintain an existing legacy map | Basemap |
| Mesh, point cloud, surface, volume, engineering simulation | PyVista |

Prefer Cartopy over Basemap for new work. Combine Seaborn with Matplotlib rather than treating it as a separate rendering system. Use Plotly for interaction; use Matplotlib first when a journal-quality static export is the primary deliverable.

## Workflow

1. Inspect the data and establish what each axis, color, size, or vector encodes. Preserve units, coordinate reference system (CRS), uncertainty, missing-data treatment, and intended audience.
2. Select the smallest library stack that meets the goal. Do not mix plotting backends without a clear reason.
3. Build a minimal correct figure before styling. Use Matplotlib's object-oriented API: create a figure and axes, plot through the axes, and retain the figure object for export.
4. Add labels with units, a descriptive legend, scale choices justified by the data, and error bars / confidence intervals when relevant. Never hide exclusions, smoothing, clipping, or log transforms.
5. Apply restrained styling: colorblind-safe categorical colors, perceptually uniform sequential maps, readable type, and no redundant 3D decoration.
6. Export and inspect the actual artifact. Use SVG/PDF for vector line art; use PNG for raster output at the requested size and normally at least 300 dpi for publication. Save interactive Plotly figures as standalone HTML.

## Reliable patterns

Use a local Matplotlib context or explicit figure parameters rather than changing global settings for an unrelated project.

    fig, ax = plt.subplots(figsize=(6.5, 4), constrained_layout=True)
    ax.plot(x, y, label="measurement")
    ax.set(xlabel="Time (s)", ylabel="Signal (mV)")
    ax.legend(frameon=False)
    fig.savefig("figure.pdf", bbox_inches="tight")

Pass an existing ax argument to Seaborn functions when composing a figure. Make aggregations and confidence intervals explicit rather than accepting defaults blindly.

For Cartopy, create an axis with a declared projection and supply transform=ccrs.PlateCarree() (or the source CRS) for longitude/latitude data. Do not draw coordinates in one CRS as though they belong to another.

For PyVista in non-interactive or CI contexts, use an off-screen plotter, save a screenshot, and close it:

    plotter = pv.Plotter(off_screen=True)
    plotter.add_mesh(mesh, scalars="value")
    plotter.screenshot("mesh.png")
    plotter.close()

Use Plotly's write_html for portable interactive output. Do not assume static Plotly image export is available unless Kaleido is installed.

## Quality checks

- Check shapes, units, sort order, duplicate coordinates, NaN/Inf handling, and whether aggregation changes the scientific claim.
- Use a colorbar only for a quantitative color encoding; label it with units.
- Avoid rainbow colormaps for ordered data and avoid 3D charts when a 2D view communicates the relationship more clearly.
- Ensure that color is not the sole carrier of essential meaning; use markers, line styles, labels, or facets too.
- Render headlessly before handoff when possible. Run scripts/verify_environment.py --render-smoke to check these six libraries and a Matplotlib export path.

## Deliverables

Save code and data transformations needed to reproduce the figure. State the output path, file format, dimensions, and any visual encoding or filtering decision that materially affects interpretation.
