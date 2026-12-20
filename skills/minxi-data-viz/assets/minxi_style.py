"""Shared Matplotlib style for quantitative scientific figures."""
from pathlib import Path
import matplotlib as mpl
from cycler import cycler
import yaml

PALETTES = yaml.safe_load(Path(__file__).with_name("palettes.yaml").read_text())
SIZES = {"paper": (11, 10, 9, 9), "notebook": (14, 12, 11, 11), "slides": (19, 15, 13, 13)}
FONT_STACK = ["IBM Plex Sans", "Liberation Sans", "DejaVu Sans", "Arial", "sans-serif"]
EXPORT_DPI = 600

def set_minxi_style(medium="paper", background="light", font_scale=1.0):
    """Apply shared rcParams; call after seaborn.set_theme if used."""
    if medium not in SIZES or background not in {"light", "dark"} or font_scale <= 0:
        raise ValueError("Use paper/notebook/slides, light/dark, and positive font_scale")
    title, label, tick, legend = [x * font_scale for x in SIZES[medium]]
    dark = background == "dark"
    face, ink = ("#202124", "#F0F0F0") if dark else ("#FFFFFF", "#333333")
    colors = ["#56B4E9", "#E69F00", "#00BFA0", "#CC79A7", "#F0E442", "#BBBBBB"] if dark else PALETTES["categorical"]
    mpl.rcParams.update({"font.family": "sans-serif", "font.sans-serif": FONT_STACK, "font.size": label, "axes.titlesize": title, "axes.labelsize": label, "xtick.labelsize": tick, "ytick.labelsize": tick, "legend.fontsize": legend, "legend.title_fontsize": legend, "figure.dpi": 150, "savefig.dpi": EXPORT_DPI, "figure.facecolor": face, "axes.facecolor": face, "savefig.facecolor": face, "text.color": ink, "axes.labelcolor": ink, "axes.edgecolor": ink, "xtick.color": ink, "ytick.color": ink, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6, "axes.grid": False, "axes.axisbelow": True, "lines.linewidth": 1.6, "lines.markersize": 4, "xtick.direction": "in", "ytick.direction": "in", "xtick.major.size": 4, "ytick.major.size": 4, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False, "axes.prop_cycle": cycler(color=colors), "axes.xmargin": 0.02, "axes.ymargin": 0.04, "figure.constrained_layout.use": True, "savefig.pad_inches": 0.02, "pdf.fonttype": 42, "svg.fonttype": "none"})
    return {"medium": medium, "background": background, "font_scale": font_scale, "export_dpi": EXPORT_DPI}

def palette(name="categorical"):
    """Return a copy of a named list or semantic mapping."""
    return PALETTES[name].copy()

def panel_label(ax, label):
    ax.text(-0.12, 1.04, label, transform=ax.transAxes, fontweight="bold", ha="left", va="bottom", clip_on=False)

def save_figure(fig, stem, dpi=EXPORT_DPI):
    """Export without tight cropping, preserving the requested canvas size."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    paths = [Path(f"{stem}.{ext}") for ext in ("png", "pdf", "svg")]
    for path in paths:
        fig.savefig(path, dpi=dpi)
    return paths
