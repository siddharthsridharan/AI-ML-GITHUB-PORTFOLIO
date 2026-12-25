# Model card: small CNN for PneumoniaMNIST

| Field | Value |
|---|---|
| Intended use | Learning how CNNs work and how to test them fairly |
| Not for | Diagnosis, screening, treatment or any real medical decision |
| Input | One 28 x 28 grayscale image |
| Output | Two scores that add up to 1: normal and pneumonia |
| Size | 7,938 learned values |
| Training data | 4,690 PneumoniaMNIST images |
| Decision rule | Pneumonia if its score is 0.5 or more |

## Results for run 1

| Measure | Validation (516) | Test (624) |
|---|---:|---:|
| Balanced accuracy | 0.956 | 0.813 |
| Pneumonia recognised (sensitivity) | 0.979 | 0.985 |
| Normal recognised (specificity) | 0.933 | 0.641 |
| Precision | 0.976 | 0.821 |
| F1 | 0.978 | 0.895 |
| ROC AUC | 0.994 | 0.938 |

All five runs are in [results.json](results.json).

## Known problems

- It wrongly flags 84 of 234 normal test images, often with a high score.
- It did not beat logistic regression on test balanced accuracy.
- It has been tested only on small images of children from one medical centre.
