---
name: minxi-data-viz
description: Create, restyle, or review reproducible publication-quality quantitative figures using Python Matplotlib/Seaborn or R ggplot2, especially microbial ecology, multi-omics, fermentation, growth and denitrification kinetics, ordination, differential abundance, heatmaps, phylogeny, and machine learning results.
---

# Minxi Data Viz

## Workflow
1. Identify the scientific question, source table, independent replicate unit, groups, units, estimator, uncertainty, intended medium and final figure size. Ask only about unresolved choices that change interpretation.
2. Choose chart type using [plot rules](references/plot_rules.md). Never invent measurements, hide missing data, silently smooth, or claim significance without an appropriate analysis. Preserve source data and processing code.
3. Apply the shared style from `assets/minxi_style.py` (Python) or `assets/minxi_style.R` (R). Default to the approved muted style for new figures; retain established project-specific mappings. Use the same palette assignments from `assets/palettes.yaml` throughout a manuscript; consult [palettes](references/palettes.md). Prefer neutral context and purposeful category colors over decorative colors. Record project-specific mappings. Apply [visual hierarchy and layout rules](references/visual_style.md), including bold titles and panel letters, regular axis and legend text, medium-specific typography and spacing.
4. Use manuscript/Word mode unless another medium is requested. Apply pale major gridlines and thin dark frames to ordinary quantitative panels, dark outlines to pastel marks, and minimal axes to heatmaps and trees. Use at most two independent plot panels per PowerPoint slide; split larger figures across slides. Verify journal-specific requirements from official current instructions; see [journal formats](references/journal_formats.md). Explicit user requirements supersede defaults. Keep code compact as practical, and avoid unnecessarily splitting short statements.
5. Execute the plotting script and export PNG at 600 DPI plus PDF and SVG. Retain editable text in vector outputs where possible. Preserve the plotting script, source-data path and transformations. Use the [recipes](examples/recipes.md) for examples.
6. Inspect every rendered figure at final size and apply [checklist](references/checklist.md). Fix clipping, overlaps, ambiguous encodings, inaccessible contrasts, and data mismatches. Use `scripts/validate_figures.py` for file-level checks; it does not certify scientific correctness. Disclose unresolved issues and synthetic examples.

Quantitative figures must be generated from data, not image-generation tools.
