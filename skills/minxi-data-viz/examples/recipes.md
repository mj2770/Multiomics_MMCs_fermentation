# Usage recipes
From the skill directory:
```python
import sys
sys.path.insert(0, "assets")
from minxi_style import set_minxi_style, palette, reference_axes, save_figure
import matplotlib.pyplot as plt
set_minxi_style("paper")
fig, ax = plt.subplots(figsize=(3.5, 2.6))
ax.plot([0, 24, 48], [2, 1.2, 0.4], color=palette("soft_nitrogen_line")["NO3"], marker="o")
ax.set(xlabel="Time (h)", ylabel="Nitrate (mM)")
reference_axes(ax)
save_figure(fig, "build/nitrate_example")
```
```r
source("assets/minxi_style.R")
pal <- read_minxi_palettes("assets/palettes.yaml")
d <- data.frame(time = c(0, 24, 48), nitrate = c(2, 1.2, 0.4))
p <- ggplot2::ggplot(d, ggplot2::aes(time, nitrate)) + ggplot2::geom_line(colour = pal$soft_nitrogen_line$NO3, linewidth = 1.6/2.845) + ggplot2::geom_point(colour = pal$soft_nitrogen_line$NO3, size = 4/2.845) + ggplot2::labs(x = "Time (h)", y = "Nitrate (mM)") + theme_minxi() + theme_minxi_reference_grid()
save_minxi(p, "build/nitrate_example_r", 3.5, 2.6)
```
The numbers are synthetic. For actual data use source tables, identify independent replicates, explicitly define uncertainty and preserve processing code. Choose medium and final figure size before export.
