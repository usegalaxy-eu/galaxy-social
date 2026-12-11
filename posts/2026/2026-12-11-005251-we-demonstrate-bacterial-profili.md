---
media:
- linkedin-galaxyproject
---

We demonstrate bacterial profiling with eggNOG-mapper and Eggsplorer in an introductory Galaxy Training Materials tutorial by Vesselin Baev. Eggsplorer summarizes orthology annotations in one report with completeness scores, a cell diagram, nitrogen and sulfur cycle diagrams, and gene-level evidence.

Using the Pseudomonas aeruginosa PAO1 proteome, the one-hour tutorial covers three steps:

1. Retrieve PAO1 proteins from NCBI via NCBI Datasets Genomes.
2. Annotate them with eggNOG-mapper for functional categories, gene names, and KEGG orthologs (KOs).
3. Build the Eggsplorer report: annotation coverage, a cell diagram of cellular components (respiration, uptake, secretion, motility), cycle diagrams, transporter, enzyme, carbohydrate-active enzyme, and domain counts—and a searchable gene table.

In PAO1, 5,163 of 5,479 proteins (about 94%) are annotated, and 2,790 unique KOs are assigned to 3,455 proteins. Four denitrification steps, assimilatory sulfate reduction, and sulfide oxidation score 1.00, supporting predictions of complete pathways, while nitrogen fixation scores 0 with no required nitrogenase KOs assigned. Scores reflect genomic potential, and the searchable gene table links summaries to individual proteins.

Run this workflow on Bakta or Prokka predictions for any bacterial genome. We host this free, open tutorial on Galaxy Europe and Galaxy Belgium, and the report opens offline.

Tutorial: https://training.galaxyproject.org/training-material/topics/genome-annotation/tutorials/eggsplorer/tutorial.html

#UseGalaxy #MicrobialGenomics #Bioinformatics

![Diderm bacterial cell diagram summarizing metabolic completeness and membrane systems. Labels show full respiratory and uptake modules, secretion and export, transporters with motility, and central carbon, amino acid, and sulfur scores.](https://raw.githubusercontent.com/usegalaxy-eu/galaxy-social/ca64e5553a763ddafd11b451877d5be20d07712f/posts/images/2026-12-11-005251-we-demonstrate-bacterial-profili-pao1_cell_overview.png)
![Two pathway diagrams titled Nitrogen and Sulfur mark complete (1.00) metabolic steps in green and absent ones in dashed gray. Complete pathways include denitrification, nitrite assimilation, assimilatory sulfate reduction, and sulfide oxidation.](https://raw.githubusercontent.com/usegalaxy-eu/galaxy-social/567e7a951305cb117cbda83926a012bc48083440/posts/images/2026-12-11-005251-we-demonstrate-bacterial-profili-pao1_cycles.png)
