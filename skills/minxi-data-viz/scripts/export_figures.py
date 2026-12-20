"""Deterministic six-panel examples using the saved minxi-data-viz style."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.transforms import Bbox
import argparse

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(SKILL/"assets"))
from minxi_style import set_minxi_style, palette, panel_label, reference_axes, save_figure
soft=palette("soft_categorical")
substrate=palette("soft_substrate")
taxa=palette("soft_taxa_example")
nitrogen_fill=palette("soft_nitrogen_fill")
nitrogen_line=palette("soft_nitrogen_line")
titles=["Nitrogen kinetics","Ordination","Gene profiles","Growth rate","Composition","Phylogeny"]
ink="#333333"

def draw(axes, word=False):
    rng=np.random.default_rng(42)
    ax=axes[0]; t=np.array([0,12,24,48,72,96])
    for name,y,marker,style,col,fill in [
      ("Nitrate",2*np.exp(-t/32),"o","-",nitrogen_line["NO3"],nitrogen_fill["NO3"]),
      ("Nitrite",0.85*(t/24)*np.exp(1-t/24),"s","--",nitrogen_line["NO2"],nitrogen_fill["NO2"])]:
        err=.06+.035*y
        ax.errorbar(t,y,yerr=err,color=col,marker=marker,markerfacecolor=fill,markeredgecolor=ink,markeredgewidth=.6,
          linestyle=style,capsize=2,label=name)
        ax.fill_between(t,np.maximum(y-err,0),y+err,color=fill,alpha=.20,lw=0)
    ax.set(xlabel="Time (h)",ylabel="Concentration (mM)",ylim=(0,2.3)); ax.legend(loc="upper right"); reference_axes(ax)
    ax=axes[1]
    for group,x,y,marker in [("Fresh",-.8,.35,"o"),("Recycled",.75,-.4,"s")]:
        points=rng.normal([x,y],[.3,.32],(12,2))
        ax.scatter(*points.T,color=substrate[group],marker=marker,label=group,s=40,edgecolor=ink,linewidth=.65)
    ax.set(xlabel="Coordinate 1",ylabel="Coordinate 2"); ax.legend(loc="upper right"); reference_axes(ax)
    ax=axes[2]; z=rng.normal(size=(6,5))
    im=ax.imshow(z,cmap="RdBu_r",norm=TwoSlopeNorm(vmin=-3,vcenter=0,vmax=3),aspect="auto")
    ax.set(xticks=range(5),xticklabels=[f"S{i+1}" for i in range(5)],yticks=range(6),yticklabels=[f"Gene {i+1}" for i in range(6)])
    ax.figure.colorbar(im,ax=ax,label="Synthetic z-score",shrink=.85,ticks=range(-3,4))
    ax=axes[3]; groups=["Fresh","Recycled","Acetate"]; values=[rng.normal(m,.1,8) for m in [.55,.8,.69]]
    bp=ax.boxplot(values,patch_artist=True,showfliers=False,medianprops={"color":ink,"linewidth":1.2})
    for i,(g,box,v) in enumerate(zip(groups,bp["boxes"],values),1):
        box.set(facecolor=substrate[g],edgecolor=ink,alpha=.6,linewidth=.8)
        ax.scatter(i+rng.uniform(-.09,.09,len(v)),v,color=substrate[g],edgecolor=ink,lw=.55,s=27,zorder=4)
    ax.set(xticks=[1,2,3],xticklabels=groups,ylabel="Growth rate (h$^{-1}$)"); reference_axes(ax,"y")
    ax=axes[4]; fractions=rng.dirichlet([3,2,1],size=4)*100
    for i,(taxon,fill) in enumerate(taxa.items()):
        ax.bar(range(4),fractions[:,i],bottom=fractions[:,:i].sum(axis=1),color=fill,label=taxon,width=.65,edgecolor="white",linewidth=.8)
    ax.set(xticks=range(4),xticklabels=[f"S{i+1}" for i in range(4)],ylabel="Relative abundance (%)",ylim=(0,100))
    ax.legend(loc="lower center",bbox_to_anchor=(.5,1.01),ncol=3,handlelength=.9,handletextpad=.35,columnspacing=.55)
    reference_axes(ax,"y")
    ax=axes[5]
    for x,y in [([0,.2,.2],[2.5,2.5,1.5]),([.2,.2,.55],[1.5,.5,.5]),([.55,.55],[0,1]),([.55,.9],[0,0]),([.55,.8],[1,1]),([.2,.2,.4],[1.5,2.5,2.5]),([.4,.4],[2,3]),([.4,.95],[2,2]),([.4,.85],[3,3])]: ax.plot(x,y,color=ink)
    for i,x in enumerate([.9,.8,.95,.85]): ax.text(x+.03,i,f"Isolate {i+1}",va="center")
    ax.set(xlim=(0,1.4),ylim=(-.5,3.5),yticks=[],xlabel="Illustrative branch length"); ax.spines["left"].set_visible(False)
    for i,ax in enumerate(axes):
        # Raise second row titles above the shared legend in panel e.
        raised=(word and i>=3) or (not word and i in [4,5])
        ax.set_title(titles[i],y=1.19 if raised else 1.02)
        panel_label(ax,chr(97+i))
        ax.texts[-1].set_y(1.20 if raised else 1.04)

def check(fig, axes):
    fig.canvas.draw(); renderer=fig.canvas.get_renderer()
    boxes=[a.get_tightbbox(renderer).transformed(fig.dpi_scale_trans.inverted()) for a in axes]
    if len(fig.axes)>len(axes):
        i=next(i for i,a in enumerate(axes) if a.images)
        boxes[i]=Bbox.union([boxes[i],fig.axes[-1].get_tightbbox(renderer).transformed(fig.dpi_scale_trans.inverted())])
    for b in boxes: assert b.x0>=-.01 and b.y0>=-.01 and b.x1<=fig.get_figwidth()+.01 and b.y1<=fig.get_figheight()+.01
    if len(axes)==6:
        print("Word gaps mm",min((boxes[i+1].x0-boxes[i].x1)*25.4 for i in (0,1,3,4)),min((boxes[i].y0-boxes[i+3].y1)*25.4 for i in range(3)))
    else: print("Slide gap mm",(boxes[1].x0-boxes[0].x1)*25.4)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=SKILL/"build")
    parser.add_argument("--medium", choices=["paper","slides","both"], default="paper")
    parser.add_argument("--no-example-heading", action="store_true", help="Use when an external caption or slide text identifies the synthetic example.")
    args=parser.parse_args()
    if args.medium in ("paper","both"):
        set_minxi_style("paper")
        fig,axes=plt.subplots(2,3,figsize=(12,7.5),layout="constrained")
        draw(list(axes.flat),True)
        if not args.no_example_heading: fig.suptitle("Synthetic examples — not experimental data")
        check(fig,list(axes.flat)); save_figure(fig,args.out/"gallery"); plt.close(fig)
    if args.medium in ("slides","both"):
        set_minxi_style("slides")
        figs=[]; axes=[]
        for _ in range(3):
            fig,a=plt.subplots(1,2,figsize=(12,5.85),layout="constrained"); figs.append(fig); axes.extend(a)
        draw(axes)
        for i,fig in enumerate(figs):
            if not args.no_example_heading: fig.suptitle("Synthetic examples — not experimental data",fontsize=14)
            check(fig,axes[2*i:2*i+2]); save_figure(fig,args.out/f"slide_{i+1}"); plt.close(fig)

if __name__=="__main__":
    main()
