# Data, cleaning and reproduction

## Original and reviewed data
The course-supplied CSV contains 14,999 rows, of which 8,937 are labeled fully paid (0), 1,061 defaulted (1), 5,000 have missing labels, and one has an invalid label. A portfolio-added Python audit of the supplied CSV confirmed 9,998 valid labeled records and 9,998 distinct nonblank IDs in that subset. The original RapidMiner matrices have the same class totals. The archived Power BI dashboard and model evaluation use separate record counts (see the dashboard snapshot and audit JSON in the evidence directory). Their filtering difference has not been verified.

## Reproduce the audit (Python 3)
From the repository folder, with the separately supplied private files adjacent:
    python3 analysis/audit_dataset.py ../PRIVATE_SOURCE_FILES/loan_dataset_original.csv
    python3 analysis/verify_metrics.py
    python3 verify.py
These scripts are portfolio-added; they do not retrain the models. The CSV audit only prints aggregate counts and tries UTF-8 and CP1252.

## Power BI Desktop
Open loan_dashboard.pbix from the private file folder. Inspect Power Query transformations and visual filters: check numeric field types; missing categorical values, Loan_Status mapping (0 Fully Paid, 1 Defaulted, missing or invalid Unknown); filtering of Unknown. Check the original data-model row count and report/page/visual filters before comparing counts. The actual PBIX contains embedded DataModel and is not committed. No functioning PBIT or direct Power Query M source was recovered, so no claim is made that a layout export is an editable report. No native refresh was performed.

## RapidMiner / Altair AI Studio 10.3
Open source/loan_model.rmp. Import the authorized dataset into the local repository; reconfigure Retrieve to //Local Repository/Loan_Default_Data (or your own repository path). Set Loan_defaulted as label; original Filter Examples allows 0 or 1; Select Attributes excludes Customer_id; Multiply passes the same data to two 10-fold CVs. Decision Tree uses gain ratio, maximum depth 10; Naive Bayes uses Laplace correction. Each uses Apply Model and Performance (Classification). Review all feature types before re-executing. See evidence/rapidminer_config.json for exact original operator settings.

## Data use
Course-supplied input and student outputs are academic evidence, not verified operational customer data. Do not redistribute record-level data or PBIX publicly without appropriate permission. No personal records are included in the Git candidate. Demographic fields were used in original exploratory analysis; a future deployment would require feature and fairness review. This project is not intended for lending decisions.
