# Methodology

This is the planned approach. No experiments have been run.

1. Define the target categories and record why the thresholds were chosen.
2. Create one stratified train, validation and test split with a fixed seed.
3. Fit preprocessing on training data only.
4. Compare a majority-class baseline, Logistic Regression, Random Forest and gradient boosting.
5. Select models on validation data. Use the test set once, at the end.
6. Report macro F1, class-wise precision and recall, a confusion matrix and calibration.
7. Repeat the evaluation without G1 and G2 to measure how much earlier grades matter.

A neural network is not planned: the proposed dataset is small and tabular, so simpler models are a better starting point.
