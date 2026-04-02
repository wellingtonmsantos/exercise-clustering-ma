# Clustering Exercise Interventions in Older Adults
### Unsupervised ML on Inflammatory & Metabolic Biomarkers — Meta-Analysis Support

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![pandas](https://img.shields.io/badge/pandas-2.3-lightgrey?logo=pandas)
![scikit--learn](https://img.shields.io/badge/scikit--learn-1.7-orange)
![plotly](https://img.shields.io/badge/plotly-6.2-purple)
![License](https://img.shields.io/badge/License-MIT-green)

> **Context:** Analysis developed in support of a peer-reviewed scientific article on exercise interventions and health outcomes in older adults.
> Raw data is confidential and not included in this repository.
> Aggregated results (34 interactive visualizations) are available in [`results/interactive/`](results/interactive/).

---

## Problem Statement

Systematic reviews on exercise in older adults compile hundreds of study records spanning different training modalities (aerobic, resistance, HIIT, combined), health profiles, and outcome biomarkers. The challenge: **which combinations of exercise characteristics are associated with positive effects on specific metabolic and inflammatory markers?**

Classical statistical approaches test one variable at a time. This project instead applies unsupervised clustering to group exercise protocols by their full categorical profile, then examines which clusters produce meaningful biomarker changes — enabling a multivariate, pattern-based view of the evidence.

---

## Dataset

| Property | Details |
|---|---|
| Source | Published systematic review / meta-analysis |
| Study type | Randomized controlled trials with exercise interventions |
| Population | Older adults |
| Outcomes | 22 biomarkers across 5 health domains |
| Variables | 12 categorical features per study (intervention type, frequency, duration, health status, etc.) |
| Privacy | Raw data confidential — not committed to this repository |

> **Note for reproducibility:** A synthetic schema sample is planned for `data/sample/` to allow pipeline execution without the original data.

---

## Analysis Pipeline

```
Raw Excel (multi-sheet)
        │
        ▼
[01] Data Loading & Wrangling ──► column standardization, missing data audit
        │
        ▼
[02] Exploratory Data Analysis ──► distributions, category frequencies, correlations
        │
        ▼
[03] ANCOR / Chi² ──► pairwise associations between categorical exercise variables
        │
        ▼
[04] MCA (Multiple Correspondence Analysis) ──► dimensionality reduction on categorical space
        │
        ├──► [05] K-Modes ──────────────── purely categorical clustering
        ├──► [06] K-Prototype ──────────── mixed categorical + continuous
        ├──► [07] K-Means ───────────────── continuous biomarker outcomes
        └──► [09] HDBSCAN ───────────────── density-based, noise-aware clustering
        │
        ▼
[08] K-Modes per Biomarker ──► main analysis: cluster profiles for each of 22 biomarkers
        │
        ▼
34 interactive Plotly visualizations (results/interactive/)
```

---

## Algorithms Applied

| Algorithm | Purpose | Key Library | Notebook |
|---|---|---|---|
| **Chi² / ANCOR** | Association strength between categorical exercise variables | `scipy`, `prince` | `03-ancor.ipynb` |
| **MCA** (Multiple Correspondence Analysis) | Dimensionality reduction for categorical data | `prince` | `04-acm-mca.ipynb` |
| **K-Modes** | Clustering studies with purely categorical features | `kmodes` | `05-kmodes.ipynb` |
| **K-Prototype** | Clustering mixed categorical + numerical features | `kmodes` | `06-kprototype.ipynb` |
| **K-Means** | Clustering continuous biomarker outcome distributions | `scikit-learn` | `07-kmeans.ipynb` |
| **K-Modes per biomarker** | Final analysis: cluster profiles within each biomarker subgroup | `kmodes` | `08-kmodes-per-biomarker.ipynb` |
| **HDBSCAN** | Density-based clustering with automatic noise detection | `scikit-learn` | `09-hdbscan.ipynb` |

> **Why K-Modes instead of K-Means?** Most features in this dataset are categorical (exercise type, frequency category, health status). K-Means minimizes Euclidean distance, which is meaningless for nominal variables. K-Modes uses modal dissimilarity, making it the appropriate choice for this data structure.

---

## Results

34 interactive HTML charts are available in [`results/interactive/`](results/interactive/), organized by biomarker. Each chart shows how the distribution of exercise characteristics (intervention type, frequency, duration, population profile) differs across cluster assignments for a specific outcome variable.

**Biomarkers analyzed:**

| Domain | Biomarkers |
|---|---|
| Body Composition | Body mass, Fat mass, Muscle mass, BMI |
| Glucose Metabolism | Glucose, Insulin, HOMA-IR, HbA1c |
| Lipid Metabolism | HDL-C, LDL-C, Total Cholesterol, Triglycerides |
| Inflammatory Markers | CRP, IL-6, IL-1β, TNF-α |
| Other Systemic | Adiponectin, Leptin, IGF-1, VO₂max |

> Interactive charts are rendered via [GitHub Pages](../../) — see the gallery at `docs/index.html`.

---

## Repository Structure

```
exercise-clustering-ma/
├── notebooks/
│   ├── 01-load_data.ipynb              # Data ingestion & column standardization
│   ├── 02-data-exploration.ipynb       # EDA: distributions, missing data, frequencies
│   ├── 03-ancor.ipynb                  # Chi² associations between categorical variables
│   ├── 04-acm-mca.ipynb                # Multiple Correspondence Analysis
│   ├── 05-kmodes.ipynb                 # K-Modes clustering
│   ├── 06-kprototype.ipynb             # K-Prototype (mixed data)
│   ├── 07-kmeans.ipynb                 # K-Means on continuous outcomes
│   ├── 08-kmodes-per-biomarker.ipynb   # Main analysis: clusters per biomarker
│   ├── 09-hdbscan.ipynb                # HDBSCAN density-based clustering
│   └── utils.py                        # Shared utilities (data loading, missing data summary)
│
├── results/
│   ├── interactive/                    # 34 Plotly HTML visualizations
│   └── figures/                        # Static PNG exports
│
├── data/                               # Confidential — not committed
│   ├── raw/                            # Original Excel files from systematic review
│   ├── processed/                      # Cleaned & transformed datasets
│   └── database_from_raw/              # Intermediate merged datasets
│
├── docs/                               # GitHub Pages gallery
│   └── index.html
│
├── requirements.txt
└── LICENSE
```

---

## Tech Stack

```
Data Processing    pandas 2.3 · numpy 2.3 · openpyxl 3.1 · scipy 1.16
Machine Learning   scikit-learn 1.7 · kmodes · prince 0.16 · statsmodels 0.14
Visualization      plotly 6.2 · seaborn 0.13 · matplotlib 3.10 · altair 5.5
Environment        Python 3.11 · JupyterLab 4.4
```

---

## Setup

```bash
# Clone
git clone https://github.com/<your-username>/exercise-clustering-ma.git
cd exercise-clustering-ma

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Launch JupyterLab
jupyter lab
```

> **Data note:** Raw data files are not included (confidential). Notebooks will require access to the original dataset or a compatible synthetic replacement in `data/`.

---

## Citation

<!-- TODO: Add full citation of the published article -->
> **[Article Title]**
> Authors et al. *Journal Name*, Year. DOI: [https://doi.org/...]()

---

## Author

**Wellington Santos**
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://linkedin.com/in/wellington-santos)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?logo=github)](https://github.com/wellington-santos)
