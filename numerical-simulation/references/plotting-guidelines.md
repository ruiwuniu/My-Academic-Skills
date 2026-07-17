# Scientific Plotting Guidelines

Use these conventions for Matplotlib and Seaborn outputs from numerical simulations.

## Figure Design

- Match the plot to the claim: line plots for trajectories, scatter or hexbin for relationships, heatmaps for matrices, box/violin plots for distributions, and errorbar/ribbon plots for uncertainty.
- Label axes with variable names and units. Use mathematical notation sparingly and consistently.
- Use `constrained_layout=True` or explicit layout control for multi-panel figures.
- Prefer `figure.dpi >= 150` for drafts and `savefig(..., dpi=300, bbox_inches="tight")` for manuscript figures.
- Use colorblind-safe palettes such as `colorblind`, `viridis`, `mako`, or `crest`.
- Do not hide outliers, smooth curves, truncate axes, or normalize data unless the user requested it or the method is documented.

## Reproducible Plot Exports

Save:

- `.png` for quick review.
- `.pdf` or `.svg` when the figure may enter a manuscript or presentation.
- A `.csv` table containing the plotted data when values are derived from simulation output.

## Common Patterns

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(context="paper", style="whitegrid", palette="colorblind")
fig, ax = plt.subplots(figsize=(6.5, 4.0), constrained_layout=True)
sns.lineplot(data=df, x="time", y="state", hue="condition", errorbar="sd", ax=ax)
ax.set_xlabel("Time (s)")
ax.set_ylabel("State")
fig.savefig(output_dir / "state_trajectory.png", dpi=300, bbox_inches="tight")
fig.savefig(output_dir / "state_trajectory.pdf", bbox_inches="tight")
```

## Validation Before Delivery

- Open or render at least one exported image when practical.
- Check that labels are legible, legends do not cover data, and text does not overlap.
- Compare plotted values against the saved derived table for at least one figure.
- Report any visual compromises, missing units, or assumptions.
