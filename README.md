# VitiPred v2.0

## Explainable AI-Based Bioinformatics Platform
for Immune Signature Analysis in Vitiligo

### Research platform

VitiPred integrates three public GEO datasets,
differential expression analysis, functional
enrichment, independent replication assessment,
machine learning and explainable AI.

### Datasets

- GSE90880: Peripheral blood
- GSE75819: Discovery skin cohort
- GSE65127: External skin cohort

### Key findings

- 84 biological samples
- 25 matched skin patient pairs
- 7,320 common genes
- 13 machine-learning configurations
- Best discovery CV accuracy: 96%
- External balanced accuracy: 50%
- Exploratory pathway model ROC-AUC: 0.82
- External matched-patient ranking: 80%

### Installation

pip install -r requirements.txt

### Run locally

streamlit run app.py

### Academic affiliation

Mohd Ubaidullah

M.Sc. Computational & Systems Biology
and Bioinformatics

Jamia Hamdard, New Delhi

### Research disclaimer

This application is intended exclusively
for exploratory computational research.

The primary immune signature did not replicate
statistically in the external cohort.

No Hallmark pathway was significant in CAMERA.

The external cohort informed pathway selection,
so pathway-model performance is exploratory.

VitiPred is not a validated clinical diagnostic
system and must not guide patient treatment.
