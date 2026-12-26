# Loan Default Predictive Analytics

**Jiayi Chen · The University of Queensland · BISM7233 A2 · 2026**

Individual academic case study | Power BI · Power Query · RapidMiner

## Project overview

This project investigates loan default using exploratory dashboards and supervised classification, comparing Decision Tree and Naive Bayes.

## Original model results

| Model | Accuracy | Default recall | Classification error |
|---|---:|---:|---:|
| Decision Tree | 89.27% | 3.02% | 10.73% |
| Naive Bayes | 85.44% | 27.14% | 14.56% |

The original analysis preferred Naive Bayes for identifying defaulted loans because it achieved higher default recall despite lower overall accuracy. These are classroom evaluation results.

## My contribution

- Prepared data using Power Query and configured two Power BI dashboard pages.
- Built Decision Tree and Naive Bayes workflows in RapidMiner, with cross-validation on the same prepared input.
- Interpreted the confusion matrices and evaluated accuracy, classification error and default recall.

## Power BI dashboards

### Customer profile

![Original customer profile dashboard](assets/loan-profile.png)

### Financial risk

![Original financial risk dashboard](assets/loan-risk.png)

## RapidMiner modelling

![Original RapidMiner workflow](assets/loan-workflow.png)

The original workflow uses Multiply to evaluate both classifiers through Cross Validation, Apply Model and Performance (Classification). The label is Loan_defaulted; missing or invalid outcomes are excluded and Customer_id is removed from the modelling features.

### Decision Tree

![Original Decision Tree performance](assets/decision-tree-performance.png)

### Naive Bayes

![Original Naive Bayes performance](assets/naive-bayes-performance.png)

## Original evidence

- [Editable RapidMiner source (.rmp)](source/loan_model.rmp)
- [Reported model results](evidence/model_metrics.csv)
- [Confusion matrix counts transcribed from the original screenshots](evidence/confusion_matrices.csv)
- [Source index](docs/EVIDENCE.md)

The original PBIX, full report and row-level course data are retained privately. This repository displays selected original coursework evidence.
