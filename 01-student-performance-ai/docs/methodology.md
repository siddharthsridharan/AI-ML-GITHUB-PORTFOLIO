# Methodology

1. **Prediction time.** Predictions are made after the first grading period. Later information is blocked in code.
2. **Target.** A final grade below 10 out of 20: 100 of 649 students.
3. **Cross-validation.** Students are split into five groups with a similar share of low grades. Each student is predicted by a model that never saw them.
4. **Methods.** A grade rule is the baseline. Logistic Regression, Random Forest and a neural network with one hidden layer are compared on the same groups.
5. **Settings.** Model settings were chosen before the evaluation and were not tuned. Models flag a student at a score above 0.5.
6. **Scaling.** Scaling is learned from training students only.
7. **Selection.** The trained model with the highest F1 is fitted again on all students and saved.

## Why not accuracy?

A model that flags nobody would be 84.6% accurate and help no one. F1, recall and precision focus on the students who may need support.

## What the results mean

The Random Forest had the highest F1 at 0.729. Across the five groups its F1 ranged from 0.70 to 0.81, so small differences between methods should not be over-interpreted.

Shuffling past failures did not change its F1. The notebook shows why: its decisions are identical to flagging every first grade below 9. In practice, a stricter grade rule would do the same job and be easier to explain. That cutoff was found after seeing the results, so it needs testing on new students.
