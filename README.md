# Loan Default Predictive Analytics

**Jiayi Chen · University of Queensland · BISM7233 A2 · Individual academic project (2026)**

A business analytics study combining **Power BI** exploratory dashboards and **RapidMiner** supervised classification to investigate loan default, and evaluate why minority-class recall matters more than accuracy alone.

| Original data rows | Dashboards | Cross-validation | Naive Bayes default recall |
|---:|---:|---:|---:|
| 14,999 | 2 | 10-fold | 27.14% |

![Model comparison calculated from original results](assets/model-comparison.png)

## 1. Business problem and approach
How can exploratory analytics and predictive models identify loan default patterns while avoiding misleading accuracy on imbalanced data?

CSV → Power Query preparation → Power BI dashboards → RapidMiner label/filter/feature selection → 10-fold cross-validation → comparative evaluation.

**My contribution:** individually prepared the dataset, designed borrower-profile and financial-risk dashboards, configured Decision Tree and Naive Bayes models in RapidMiner, evaluated the confusion matrices and interpreted the trade-offs.

## 2. Power BI: exploratory analysis

### Customer profile
![Original Power BI customer profile dashboard](assets/loan-profile.png)

The submitted profile dashboard reports a 10.6% default rate. It compares outcome counts by gender, education, marital status and occupation. Counts reflect the size of each group and do not establish individual risk.

### Financial risk
![Original Power BI financial risk dashboard](assets/loan-risk.png)

The second dashboard compares loan purpose, financial characteristics and credit history. I used cards and comparative charts to communicate the distributions. Both original pages are available in the private PBIX; a [layout extract](evidence/loan_powerbi_layout.json) provides machine-readable page/visual structure.

## 3. RapidMiner: original modelling workflow

![Original RapidMiner modelling process](assets/loan-workflow.png)

- Retrieved the course data, set Loan_defaulted as the label, filtered valid outcomes and excluded Customer_id.
- Used Multiply to compare Decision Tree and Naive Bayes on the same prepared input.
- Each branch used 10-fold Cross Validation, Apply Model and Performance (Classification).
- Original model settings: gain-ratio Decision Tree (depth 10) and Naive Bayes with Laplace correction.

[Original editable RapidMiner RMP](source/loan_model.rmp) · [Extracted operator configuration](evidence/rapidminer_config.json)

## 4. Model evaluation

| Original model | Accuracy | Default recall | Default precision | Default F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 89.27% | 3.02% | 42.11% | 5.63% |
| Naive Bayes | 85.44% | 27.14% | 29.66% | 28.35% |

**Insight:** a majority-only baseline reaches 89.39% accuracy but misses every default. Naive Bayes identifies 288 defaults in the original evaluation, versus 32 for the tree, while increasing false positives. Neither model is ready for real lending decisions. F1 and baseline are portfolio-added arithmetic checks; no models were retrained.

<details>
<summary>Original Decision Tree confusion matrix — Figure 8</summary>

![Original Decision Tree performance](assets/decision-tree-performance.png)

</details>

<details>
<summary>Original Naive Bayes confusion matrix — Figure 9</summary>

![Original Naive Bayes performance](assets/naive-bayes-performance.png)

</details>

[Original matrix counts](evidence/confusion_matrices.csv) · [Recomputed metrics](evidence/verified_metrics.json) · [Model card](docs/MODEL_CARD.md)

### Interactive evaluation demo

Download and open [demo/index.html](demo/index.html) in a browser to explore the original aggregate confusion matrices and the majority-class baseline. This offline demonstration was added during portfolio preparation; it is not a live loan classifier.

## 5. Technical evidence and reproduction

| Artifact | Location |
|---|---|
| Original RapidMiner XML source | [loan_model.rmp](source/loan_model.rmp) |
| Original Power BI report | Private source vault: loan_dashboard.pbix |
| Original report and dataset | Private source vault (not committed) |
| Recompute evaluation metrics (Python 3) | [verify_metrics.py](analysis/verify_metrics.py) |
| CSV audit (Python 3) | [audit_dataset.py](analysis/audit_dataset.py) |
| Native tool setup and limitations | [DATA_AND_REPRODUCTION.md](docs/DATA_AND_REPRODUCTION.md) |
| File evidence index | [EVIDENCE.md](docs/EVIDENCE.md) |

Run the numeric check:

    python3 analysis/verify_metrics.py
    python3 -m unittest discover -s tests -v

With the private source vault next to the repository, optionally audit the original input:

    python3 analysis/audit_dataset.py ../PRIVATE_SOURCE_FILES/loan_dataset_original.csv

The Python checks are portfolio-added and were executed on the inputs. Dashboard and model statistics are reported separately; see the data notes for scope. Original model and dashboard software were not rerun. See [review checklist](docs/REVIEW.md) before sharing any case material. No production deployment, demonstrated commercial impact or open-source licence is claimed.
