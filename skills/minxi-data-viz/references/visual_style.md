# Visual hierarchy and physical layout
Use IBM Plex Sans (or the specified venue font). Keep black/dark text on white by default.
 
| Role | Word/manuscript draft | PowerPoint | Weight |
|---|---:|---:|---|
| Figure/subplot/facet title | 16 pt | 20 pt | Bold |
| Panel letters | 16 pt | 20 pt | Bold |
| Axis titles | 15 pt | 18 pt | Regular |
| Tick labels | 14 pt | 16 pt | Regular |
| Legend title and text | 14 pt | 16 pt | Regular |
| Annotations | 14 pt | 16 pt | Regular |

Bold only meaningful emphasis in annotations (e.g. a key process quantity); never use bold/color to imply an unsupported result. Use lowercase bold panel letters in consistent top-left positions outside plot data. Keep facet titles bold but avoid redundant titles; manuscript caption remains external. Make legend keys and labels consistent across related panels; share the legend where useful. Journal requirements override these draft values. Notebook sizes remain 14/12/11/11 pt. A PowerPoint slide heading outside the plot is a separate element (e.g. 28 pt).

- Word six-panel reference canvas: 12 x 7.5 inches. Matplotlib constrained layout: w_pad = h_pad = 0.10 inches, wspace = 0.12, hspace = 0.14. These relative spacing settings are not physical distances; verify decorated bounding boxes including colorbars and legends. The reference six-panel layout had approximately 12 mm horizontal and 13 mm vertical clearance at source size; adapt for other layouts and preserve readability. In R, use facets/patchwork/cowplot with appropriate plot margins and explicit final dimensions; check physical clearance rather than assuming Matplotlib parameters transfer exactly.
- At most two independent plot panels per PowerPoint slide (one for complex plots). Prefer 16:9, plot area roughly 12 x 5.85 inches with room for the slide heading. Replot at final slide size rather than shrinking a composite.
- For Word, check the inserted image at final page dimensions: a 12-inch source reduced to 6.27 inches scales text by 0.523. For final publication use actual target dimensions and journal typography instead of scaling large draft figures.
- Use the approved muted style as the default for new figures. For scatter, bar, box and time-series plots where gridlines aid comparison, explicitly apply reference_axes(ax) in Python or theme_minxi_reference_grid() in R: thin pale grey major gridlines behind data, thin dark frame. Use horizontal grids only for bars/boxes if sufficient; keep minimalist axes on heatmaps and trees unless gridlines carry meaning. Use thin dark outlines for pale point/bar fills (around 0.6–1 pt); use thin white separators in stacked bars. Use black/dark dashed reference lines, clearly labeled. Keep reference/uncertainty marks subordinate (uncertainty bands roughly 15–25% opacity; define uncertainty). Align shared axes and labels; omit repeated x labels when common across stacked facets.
