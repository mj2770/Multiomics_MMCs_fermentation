# Minxi Data Viz
Publication-oriented quantitative figure skill for Python and R. Inspired by Frederik Schulz's [beautiful-data-viz](https://github.com/fmschulz/omics-skills/tree/main/skills/beautiful-data-viz), part of his MIT-licensed omics-skills repository. This implementation is independently written, not a copy of his source code.

Start with [SKILL.md](SKILL.md), use [recipes](examples/recipes.md), and review [QC](references/checklist.md).
Create the environment with `conda env create -f environment.yml`; activate it. Install IBM Plex Sans on the running system for preferred typography; Python falls back to installed sans-serif fonts, and R supports an explicit base_family override. Keep versions recorded for exact reproduction.

Run from this folder:
```sh
python scripts/export_figures.py --out build --medium both
python scripts/validate_figures.py build/gallery
```
The bundled [gallery](examples/gallery/gallery.svg) uses deterministic **synthetic** data; it is not experimental evidence. The demo script exports PNG (600 DPI), PDF and SVG, with one six-panel Word gallery and three two-panel slide figures. The approved default uses muted fills, selective bold panel headings, thin grey grids, dark marker outlines and transparent uncertainty bands. See [visual style](references/visual_style.md) and [palettes](references/palettes.md). Do not commit real private data to this public repository.

This portable folder can be used independently or installed as a personal ChatGPT skill. To use it in another agent, load its SKILL.md and associated files using that agent's skill mechanism, or import the style functions directly.

Gallery panels: (a) synthetic nitrogen kinetics with illustrative error magnitudes (not estimated SD or CI), (b) synthetic coordinate scatter (not a fitted PCoA), (c) simulated standardized heatmap, (d) synthetic individual growth-rate values and boxplots, (e) simulated relative abundances, and (f) illustrative tree geometry (not an inferred phylogeny).
