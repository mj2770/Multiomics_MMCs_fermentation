# Plot selection
- Kinetics: actual time spacing; measured points and lines; show replicate trajectories or mean and explicitly labeled SD/CI/SE; never interpolate missing visits silently. Use facets and shared units/scales for comparable treatments.
- Microbiome composition: stacked bars for relative abundance with documented denominator, taxonomy level, normalization and Other rule. Distinguish missing and zero.
- PCoA/NMDS: label axes and explained variance for PCoA only when available; report distance and ordination method, sample grouping and any PERMANOVA/PERMDISP design separately. Ellipses need an explicit definition and adequate sample size.
- Heatmaps: state normalization, transformation, distance/linkage, and scale; distinguish missing values; center diverging scales when appropriate.
- Differential expression and abundance: report effect sizes, uncertainty, exact thresholds and adjusted p-values when used. Avoid claiming significance from a visual alone.
- Box/violin plots: show individual independent observations when practical, define summaries, avoid misleading density with small n.
- Phylogeny: plot the supplied tree, preserve topology and scale, indicate support and rooting when available; never invent branches.
- ML: show held-out performance, calibration, uncertainty, and appropriate baselines; explain cross-validation and prevent leakage. SHAP plots require interpretation and scale.
- Multi-panel: aligned peers, consistent panel letters, shared scales where warranted, caption external; choose figure dimensions before drawing.
