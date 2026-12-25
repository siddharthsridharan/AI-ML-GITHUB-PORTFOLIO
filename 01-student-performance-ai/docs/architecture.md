# Architecture

```mermaid
flowchart LR
    A[UCI dataset] --> B[Check columns and file version]
    B --> C[Keep only early information]
    C --> D[Compare 4 methods on 5 folds]
    D --> E[results.json]
    D --> F[Selected model]
    E --> G[Flask API]
    F --> G
    G --> H[Streamlit dashboard]
```

| Location | Responsibility |
|---|---|
| `src/student_performance/data` | Download, load and check the dataset |
| `src/student_performance/features` | Select inputs and block later information |
| `src/student_performance/models` | Define, save and load models |
| `src/student_performance/evaluation` | Cross-validation, metrics and importance |
| `src/student_performance/pipeline.py` | Connect the training steps |
| `src/student_performance/inference` | Predict for one example |
| `api` | Flask API |
| `frontend` | Streamlit dashboard |

## Choices

- **Training is separate from the API.** `scripts/train.py` saves the model and results; the API only reads them.
- **The dashboard uses the API.** There is only one path for predictions.
- **Only totals are shared.** The API never returns individual student records.
- **Settings are in `configs/config.yaml`.** This includes the random seed and all model settings.
