# Multiomics Analysis Pipeline for Mixed-Culture Fermentation
---
* Author: Minxi Jiang
* Version: 2.0
* Date: lastly updated on 11/12/2025
---

## Overview
This repository provides an integrated multi-omics analysis pipeline tailored for mixed-culture fermentation microbiome studies. The workflow supports 16S rRNA gene, metagenomic, and metatranscriptomic data, enabling comprehensive taxonomic, functional, and metabolic profiling.

The 16S module performs quality control, denoising (via DADA2 or QIIME2), OTU/ASV table generation, taxonomic annotation, and diversity analysis—including alpha diversity (Shannon, evenness), beta diversity (Bray–Curtis dissimilarity), and PCoA visualization. It also supports redundancy and relative abundance analyses for community composition comparison.

The metagenome and metatranscriptome modules include quality filtering, rRNA read removal, assembly (MEGAHIT, SPAdes), binning (metaWRAP), and MAG quality assessment (CheckM). Downstream analyses cover gene prediction and translation (Prodigal, Prokka), taxonomic and functional annotation (GTDB-Tk, KEGG, eggNOG, CAZy), pangenomic and domain analyses (Anvi’o, InterProScan, dbCAN3), and functional prediction (AlphaFold2).

Finally, expression levels and reconstructed metabolic pathways are visualized using KEGG mapping and custom Python/R workflows, integrating multi-omics layers to link microbial functions with fermentation performance and environmental parameters (e.g., via RDA).

---
<img width="2006" height="868" alt="image" src="https://github.com/user-attachments/assets/50f76557-0492-4270-ac42-fe145364b2cf" />

<img width="1594" height="750" alt="image" src="https://github.com/user-attachments/assets/6e233204-68b4-487b-b60e-13d538b7d592" />


## Key Features
- **16S rRNA Analysis**: Community-level alpha and beta diversity, PCoA plots.
- **Metagenomics Analysis**:
  - **Read-based classification**: Dominant genus identification and functional potential.
  - **Optional assembly-based method**.
- **Metatranscriptomics Analysis**:
  - **Global functional analysis**: Using eggNOG functional categories.
  - **Acidification pathway analysis**: Custom curated database for acidification metabolic pathways.


## Publications
This pipeline has been applied in the following two studies:
1. [Paper Title 1](https://www.sciencedirect.com/science/article/pii/S0960852423014979?via%3Dihub)
2. [Paper Title 2](10.1101/2023.05.23.541846)



