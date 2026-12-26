# Loan Default Predictive Analytics

**Jiayi Chen · The University of Queensland · BISM7233 A2 · Individual academic project (2026)**

This business analytics project combines Power BI exploratory analysis and RapidMiner supervised classification to investigate loan defaults and evaluate how class imbalance can affect model performance.

| Original data rows | Power BI dashboards | Cross-validation | Naive Bayes default recall |
| ---: | ---: | ---: | ---: |
| 14,999 | 2 | 10-fold | 27.14% |

## Project approach

CSV data → Power Query preparation → Power BI dashboards → RapidMiner feature selection → 10-fold cross-validation → comparative evaluation.

### Exploratory analysis in Power BI

- Designed a customer-profile dashboard and a financial-risk dashboard.
- Compared loan outcomes across customer segments, loan purposes, financial indicators and credit history.
- Applied data preparation and categorical outcome mapping in Power Query.
- The original dashboard reports a 10.6% default rate; group counts do not establish individual risk.

### Predictive modelling in RapidMiner

- Set the binary loan-default outcome as the target, filtered valid labels and excluded the customer identifier.
- Used a shared prepared input to compare a gain-ratio Decision Tree and Naive Bayes with Laplace correction.
- Evaluated both models with 10-fold cross-validation and classification performance metrics.

## Model results

| Model | Accuracy | Default recall | Default precision | Default F1 |
| --- | ---: | ---: | ---: | ---: |
| Decision Tree | 89.27% | 3.02% | 42.11% | 5.63% |
| Naive Bayes | 85.44% | 27.14% | 29.66% | 28.35% |

Naive Bayes detected more defaults in the archived comparison (288 versus 32), at the cost of more false positives. The comparison illustrates why accuracy alone is insufficient on an imbalanced dataset. A majority-only baseline would be 89.39% accurate while detecting no defaults.

## My contribution

I individually prepared the dataset, created the Power BI visualisations, built the RapidMiner classification workflow and interpreted the resulting performance measures. The supplementary portfolio verification recomputes metrics from archived confusion matrices rather than retraining the models.

## Technical evidence and limitations

Tools: Power BI, Power Query, RapidMiner, Python (portfolio-added verification).

Dashboard and model statistics are reported separately. This is an academic investigation, not a production credit decision system. Original row-level data and the embedded Power BI data model are not publicly distributed. Additional project artefacts are being prepared for this repository.
