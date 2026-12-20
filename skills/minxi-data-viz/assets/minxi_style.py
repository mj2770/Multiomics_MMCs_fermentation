"""Shared Matplotlib style for quantitative scientific figures."""
from pathlib import Path
import matplotlib as mpl
from cycler import cycler
import yaml

PALETTES = yaml.safe_load(Path(__file__).with_name("palettes.yaml").read_text())
SIZES = {"paper": (16, 15, 14, 14), "notebook": (14, 12, 11, 11), "slides": (20, 18, 16, 16)}
FONT_STACK = ["IBM Plex Sans", "Liberation Sans", "DejaVu Sans", "Arial", "sans-serif"]
EXPORT_DPI = 600

def set_minxi_style(medium="paper", background="light", font_scale=1.0):
    """Apply shared rcParams; call after seaborn.set_theme if used."""
    if medium not in SIZES or background not in {"light", "dark"} or font_scale <= 0:
        raise ValueError("Use paper/notebook/slides, light/dark, and positive font_scale")
    title, label, tick, legend = [x * font_scale for x in SIZES[medium]]
    dark = background == "dark"
    face, ink = ("#202124", "#F0F0F0") if dark else ("#FFFFFF", "#333333")
    colors = ["#56B4E9", "#E69F00", "#00BFA0", "#CC79A7", "#F0E442", "#BBBBBB"] if dark else PALETTES["soft_categorical"]
    mpl.rcParams.update({"font.family": "sans-serif", "font.sans-serif": FONT_STACK, "font.size": tick, "font.weight": "normal", "axes.titleweight": "bold", "figure.titleweight": "bold", "axes.labelweight": "normal", "axes.titlesize": title, "figure.titlesize": title, "axes.labelsize": label, "xtick.labelsize": tick, "ytick.labelsize": tick, "legend.fontsize": legend, "legend.title_fontsize": legend, "figure.dpi": 150, "savefig.dpi": EXPORT_DPI, "figure.facecolor": face, "axes.facecolor": face, "savefig.facecolor": face, "text.color": ink, "axes.labelcolor": ink, "axes.edgecolor": ink, "xtick.color": ink, "ytick.color": ink, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6, "axes.grid": False, "axes.axisbelow": True, "lines.linewidth": 1.6, "lines.markersize": 4, "xtick.direction": "in", "ytick.direction": "in", "xtick.major.size": 4, "ytick.major.size": 4, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False, "axes.prop_cycle": cycler(color=colors), "axes.xmargin": 0.02, "axes.ymargin": 0.04, "figure.constrained_layout.use": True, "figure.constrained_layout.w_pad": 0.10, "figure.constrained_layout.h_pad": 0.10, "figure.constrained_layout.wspace": 0.12, "figure.constrained_layout.hspace": 0.14, "savefig.pad_inches": 0.02, "pdf.fonttype": 42, "svg.fonttype": "none"})
    return {"medium": medium, "background": background, "font_scale": font_scale, "export_dpi": EXPORT_DPI}

def palette(name="soft_categorical"):
    """Return a copy of a named list or semantic mapping."""
    return PALETTES[name].copy()

def panel_label(ax, label):
    ax.text(-0.12, 1.04, label, transform=ax.transAxes, fontsize=mpl.rcParams["axes.titlesize"], fontweight="bold", ha="left", va="bottom", clip_on=False)

def reference_axes(ax, grid_axis="both"):
    """Optional reference-style pale grid and dark frame for quantitative plots."""
    ink = mpl.rcParams["axes.edgecolor"]
    grid = "#555555" if mpl.rcParams["axes.facecolor"] == "#202124" else "#E2E2E2"
    ax.set_axisbelow(True)
    ax.grid(True, axis=grid_axis, color=grid, linewidth=0.55)
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color(ink)
        spine.set_linewidth(0.6)
    return ax

def save_figure(fig, stem, dpi=EXPORT_DPI):
    """Export without tight cropping, preserving the requested canvas size."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    paths = [Path(f"{stem}.{ext}") for ext in ("png", "pdf", "svg")]
    for path in paths:
        fig.savefig(path, dpi=dpi)
    return paths
