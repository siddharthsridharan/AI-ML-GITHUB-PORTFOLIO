# Model Card: Student Performance Prediction

| Field | Value |
|---|---|
| Model | Random Forest, scikit-learn, 300 trees |
| Inputs | First-period grade and past class failures |
| Output | Suggested check-in and a score from 0 to 1 |
| Intended use | Learning, and showing how to compare models for early support |
| Out-of-scope use | Grading, admission, discipline or automated decisions |
| Data | UCI Student Performance, Portuguese course, 649 students, CC BY 4.0 |
| Evaluation | 5-fold stratified cross-validation, seed 42 |
| F1 / recall / precision | 0.729 / 0.70 / 0.76 for students below 10 |
| Known failures | Misses 30 of 100 students below 10; flags 22 who finished at 10 or above |

The saved model is trained on all 649 students after evaluation.

## Limitations

- The data covers one course at two Portuguese schools. Results may not apply elsewhere.
- Only 100 students finished below 10, so small differences between models may be chance.
- The best model was chosen with the same folds used to report results, so its score may be slightly optimistic.
- No separate, later group of students was available for a final test.
- The model score has not been checked for calibration. Do not read it as an exact probability.
- Fairness across groups of students has not been measured.
- Results must not be used for grades, admission or discipline.
