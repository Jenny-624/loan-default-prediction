# Model card — retrospective classroom comparison

**Objective:** compare classifiers for the binary outcome Loan_defaulted on authorized course data. Original coursework used two 10-fold cross-validation branches in a single RapidMiner workflow.

**Reported original outcomes:**
| Model | Accuracy | Default recall | Default precision | Default F1 | FN | FP |
|---|---:|---:|---:|---:|---:|---:|
| Decision Tree | 89.27% | 3.02% | 42.11% | 5.63% | 1,029 | 44 |
| Naive Bayes | 85.44% | 27.14% | 29.66% | 28.35% | 773 | 683 |

Precision, recall and accuracy are independently recomputed from the original screenshot counts. F1 and majority-class baseline are portfolio-added calculations; no model was retrained. An always-fully-paid baseline is 89.39% accurate yet detects no defaults. Naive Bayes detects 256 more actual defaults than the tree in the archived evaluation, with 639 more false positives. Both have low recall; Naive Bayes was more useful for identifying the minority class in this comparison, not suitable for production.

**Limitations:** no external validation, calibration, separate held-out temporal cohort, confidence intervals beyond the original CV display, feature-leakage analysis or subgroup fairness audit. Associations do not establish causality. A future investigation should assess PR-AUC, thresholds, false-positive costs, leakage, subgroup error and data provenance. Do not use the models for lending or eligibility decisions.
