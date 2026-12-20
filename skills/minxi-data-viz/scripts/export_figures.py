"""Generate a deterministic, explicitly synthetic six-panel example gallery."""
import argparse
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "assets"))
from minxi_style import set_minxi_style, palette, panel_label, save_figure

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    set_minxi_style("paper")
    rng = np.random.default_rng(42)
    c = palette("substrate")
    n = palette("nitrogen")
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 6.5), layout="constrained")
    ax = axes[0, 0]
    t = np.array([0, 12, 24, 48, 72, 96])
    for name, y, marker, style in [("Nitrate", 2*np.exp(-t/32), "o", "-"), ("Nitrite", 0.85*(t/24)*np.exp(1-t/24), "s", "--")]:
        err = 0.06 + 0.035*y
        ax.errorbar(t, y, yerr=err, color=n["NO3" if name=="Nitrate" else "NO2"], marker=marker, linestyle=style, capsize=2, label=name)
    ax.set(xlabel="Time (h)", ylabel="Concentration (mM)", ylim=(0, 2.3))
    ax.legend(loc="upper right")
    ax = axes[0, 1]
    for group, x, y, marker in [("Fresh", -0.8, 0.35, "o"), ("Recycled", 0.75, -0.4, "s")]:
        points = rng.normal([x, y], [0.3, 0.32], (12, 2))
        ax.scatter(*points.T, color=c[group], marker=marker, label=group, s=24, edgecolor="white", linewidth=0.4)
    ax.set(xlabel="Coordinate 1", ylabel="Coordinate 2")
    ax.legend(loc="upper right")
    ax = axes[0, 2]
    z = rng.normal(size=(6, 5))
    im = ax.imshow(z, cmap="RdBu_r", norm=TwoSlopeNorm(vmin=-3, vcenter=0, vmax=3), aspect="auto")
    ax.set(xticks=range(5), xticklabels=["S1","S2","S3","S4","S5"], yticks=range(6), yticklabels=[f"Gene {i+1}" for i in range(6)])
    fig.colorbar(im, ax=ax, label="Synthetic z-score", shrink=0.85)
    ax = axes[1, 0]
    groups = ["Fresh", "Recycled", "Acetate"]
    values = [rng.normal(m, 0.1, 8) for m in [0.55, 0.8, 0.69]]
    bp = ax.boxplot(values, patch_artist=True, showfliers=False)
    for i, (group, box, v) in enumerate(zip(groups, bp["boxes"], values), 1):
        box.set(facecolor=c[group], alpha=0.40)
        ax.scatter(i+rng.uniform(-0.09, 0.09, len(v)), v, color=c[group], edgecolor="white", linewidth=0.35, s=19, zorder=4)
    ax.set(xticks=[1,2,3], xticklabels=groups, ylabel="Growth rate (h$^{-1}$)")
    ax = axes[1, 1]
    fractions = rng.dirichlet([3, 2, 1], size=4)*100
    for i, taxon in enumerate(["Taxon A", "Taxon B", "Taxon C"]):
        ax.bar(range(4), fractions[:, i], bottom=fractions[:, :i].sum(axis=1), color=palette("editorial")[i], label=taxon, width=0.65, edgecolor="white", linewidth=0.4)
    ax.set(xticks=range(4), xticklabels=["S1","S2","S3","S4"], ylabel="Relative abundance (%)", ylim=(0,100))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=3, fontsize=8)
    ax = axes[1, 2]
    # Illustrative fixed tree geometry, not sequence-derived topology.
    ax.plot([0,0.2,0.2],[2.5,2.5,1.5], color="#333333")
    ax.plot([0.2,0.2,0.55],[1.5,0.5,0.5], color="#333333")
    ax.plot([0.55,0.55],[0,1], color="#333333")
    ax.plot([0.55,0.9],[0,0], color="#333333")
    ax.plot([0.55,0.8],[1,1], color="#333333")
    ax.plot([0.2,0.2,0.4],[1.5,2.5,2.5], color="#333333")
    ax.plot([0.4,0.4],[2,3], color="#333333")
    ax.plot([0.4,0.95],[2,2], color="#333333")
    ax.plot([0.4,0.85],[3,3], color="#333333")
    for i,x in enumerate([0.9,0.8,0.95,0.85]):
        ax.text(x+0.03, i, f"Isolate {i+1}", va="center", fontsize=9)
    ax.set(xlim=(0,1.4), ylim=(-0.5,3.5), yticks=[], xlabel="Illustrative branch length")
    ax.spines["left"].set_visible(False)
    for i, ax in enumerate(axes.flat):
        panel_label(ax, chr(97+i))
    fig.suptitle("Synthetic examples — not experimental data", fontweight="bold")
    files = save_figure(fig, args.out/"gallery")
    plt.close(fig)
    print("\n".join(str(p) for p in files))

if __name__ == "__main__":
    main()
