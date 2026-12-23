# Methodology

This is the planned approach. No experiments have been run.

1. Work on one condition at a time, starting with heart disease.
2. Create one stratified train, validation and test split with a fixed seed.
3. Fit preprocessing and imbalance handling on training data only.
4. Compare a baseline, Logistic Regression, Decision Tree and Random Forest.
5. Calibrate probabilities and choose a threshold on validation data. Explain the trade-off between missed cases and false alarms.
6. Report recall, precision, F1, ROC-AUC, PR-AUC, Brier score and a confusion matrix.
7. Check results by subgroup and always show each group's size.

The CNN experiment is independent. It has its own data, model card and results, and does not feed the tabular model.
