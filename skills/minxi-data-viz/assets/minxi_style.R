# Shared ggplot2 style. Source this file, then call theme_minxi().
# Load palettes with read_minxi_palettes(<skill-dir>/assets/palettes.yaml).
read_minxi_palettes <- function(path) yaml::read_yaml(path)

theme_minxi <- function(medium = "paper", background = "light", font_scale = 1, base_family = "IBM Plex Sans") {
  sizes <- list(paper = c(16, 15, 14, 14), notebook = c(14, 12, 11, 11), slides = c(20, 18, 16, 16))
  if (!medium %in% names(sizes) || !background %in% c("light", "dark") || font_scale <= 0) stop("Invalid medium, background, or font_scale")
  s <- sizes[[medium]] * font_scale
  ink <- if (background == "dark") "#F0F0F0" else "#333333"
  face <- if (background == "dark") "#202124" else "#FFFFFF"
  ggplot2::theme_classic(base_size = s[3], base_family = base_family) + ggplot2::theme(text = ggplot2::element_text(colour = ink, face = "plain"), plot.title = ggplot2::element_text(size = s[1], face = "bold"), strip.text = ggplot2::element_text(size = s[1], face = "bold"), axis.title = ggplot2::element_text(size = s[2], colour = ink), axis.text = ggplot2::element_text(size = s[3], colour = ink), legend.text = ggplot2::element_text(size = s[4]), legend.title = ggplot2::element_text(size = s[4]), axis.line = ggplot2::element_line(colour = ink, linewidth = 0.6 / 2.845), axis.ticks = ggplot2::element_line(colour = ink, linewidth = 0.6 / 2.845), axis.ticks.length = grid::unit(-4, "pt"), axis.text.x = ggplot2::element_text(margin = ggplot2::margin(t = 5)), axis.text.y = ggplot2::element_text(margin = ggplot2::margin(r = 5)), panel.grid = ggplot2::element_blank(), panel.background = ggplot2::element_rect(fill = face, colour = NA), plot.background = ggplot2::element_rect(fill = face, colour = NA), legend.background = ggplot2::element_rect(fill = face, colour = NA), legend.key = ggplot2::element_rect(fill = face, colour = NA), plot.tag = ggplot2::element_text(size = s[1], face = "bold"))
}

minxi_colour <- function(palettes, name = "soft_categorical", ...) ggplot2::scale_colour_manual(values = unlist(palettes[[name]]), ...)
minxi_fill <- function(palettes, name = "soft_categorical", ...) ggplot2::scale_fill_manual(values = unlist(palettes[[name]]), ...)

save_minxi <- function(plot, stem, width, height, dpi = 600) {
  dir.create(dirname(stem), recursive = TRUE, showWarnings = FALSE)
  ggplot2::ggsave(paste0(stem, ".png"), plot, width = width, height = height, units = "in", dpi = dpi, device = ragg::agg_png)
  ggplot2::ggsave(paste0(stem, ".pdf"), plot, width = width, height = height, units = "in", device = grDevices::cairo_pdf)
  ggplot2::ggsave(paste0(stem, ".svg"), plot, width = width, height = height, units = "in", device = svglite::svglite)
}

# Optional reference-style grid and border. Use after theme_minxi().
theme_minxi_reference_grid <- function(background = "light") {
  ink <- if (background == "dark") "#F0F0F0" else "#333333"
  grid <- if (background == "dark") "#555555" else "#E2E2E2"
  ggplot2::theme(panel.grid.major = ggplot2::element_line(colour = grid, linewidth = 0.55 / 2.845),
    panel.grid.minor = ggplot2::element_blank(),
    panel.border = ggplot2::element_rect(colour = ink, fill = NA, linewidth = 0.6 / 2.845),
    axis.line = ggplot2::element_blank())
}
