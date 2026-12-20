# Shared ggplot2 style. Source this file, then call theme_minxi().
# Load palettes with read_minxi_palettes(<skill-dir>/assets/palettes.yaml).
read_minxi_palettes <- function(path) yaml::read_yaml(path)

theme_minxi <- function(medium = "paper", background = "light", font_scale = 1, base_family = "IBM Plex Sans") {
  sizes <- list(paper = c(11, 10, 9, 9), notebook = c(14, 12, 11, 11), slides = c(19, 15, 13, 13))
  if (!medium %in% names(sizes) || !background %in% c("light", "dark") || font_scale <= 0) stop("Invalid medium, background, or font_scale")
  s <- sizes[[medium]] * font_scale
  ink <- if (background == "dark") "#F0F0F0" else "#333333"
  face <- if (background == "dark") "#202124" else "#FFFFFF"
  ggplot2::theme_classic(base_size = s[2], base_family = base_family) + ggplot2::theme(text = ggplot2::element_text(colour = ink), plot.title = ggplot2::element_text(size = s[1]), axis.title = ggplot2::element_text(size = s[2], colour = ink), axis.text = ggplot2::element_text(size = s[3], colour = ink), legend.text = ggplot2::element_text(size = s[4]), legend.title = ggplot2::element_text(size = s[4]), axis.line = ggplot2::element_line(colour = ink, linewidth = 0.6 / 2.845), axis.ticks = ggplot2::element_line(colour = ink, linewidth = 0.6 / 2.845), axis.ticks.length = grid::unit(-4, "pt"), axis.text.x = ggplot2::element_text(margin = ggplot2::margin(t = 5)), axis.text.y = ggplot2::element_text(margin = ggplot2::margin(r = 5)), panel.grid = ggplot2::element_blank(), panel.background = ggplot2::element_rect(fill = face, colour = NA), plot.background = ggplot2::element_rect(fill = face, colour = NA), legend.background = ggplot2::element_rect(fill = face, colour = NA), legend.key = ggplot2::element_rect(fill = face, colour = NA), plot.tag = ggplot2::element_text(face = "bold"))
}

minxi_colour <- function(palettes, name = "categorical", ...) ggplot2::scale_colour_manual(values = unlist(palettes[[name]]), ...)
minxi_fill <- function(palettes, name = "categorical", ...) ggplot2::scale_fill_manual(values = unlist(palettes[[name]]), ...)

save_minxi <- function(plot, stem, width, height, dpi = 600) {
  dir.create(dirname(stem), recursive = TRUE, showWarnings = FALSE)
  ggplot2::ggsave(paste0(stem, ".png"), plot, width = width, height = height, units = "in", dpi = dpi, device = ragg::agg_png)
  ggplot2::ggsave(paste0(stem, ".pdf"), plot, width = width, height = height, units = "in", device = grDevices::cairo_pdf)
  ggplot2::ggsave(paste0(stem, ".svg"), plot, width = width, height = height, units = "in", device = svglite::svglite)
}
