# Student Performance Prediction

Predict a defined student performance category and explain the factors behind it.

> **Status: project skeleton (Milestone A).** The structure, configuration and health-check endpoint work. Data processing, models, evaluation and GenAI features are not implemented. No model has been trained.

## Problem and intended users

Educators often notice that a student needs help only after results are published. This project aims to estimate a performance category from documented student data and show which factors influenced the estimate. It is intended for educators and students learning about tabular machine learning.

## Planned features

- Documented data checks and leakage-aware splitting
- Simple baseline, Logistic Regression, Random Forest and gradient boosting compared on the same split
- Class-wise metrics, confusion matrix and probability calibration
- Permutation importance and SHAP explanations
- FastAPI service and Streamlit dashboard
- Optional plain-language explanation based only on model outputs

## Architecture

```mermaid
flowchart LR
    A[Raw dataset] --> B[Validate and split]
    B --> C[Preprocess and build features]
    C --> D[Train and calibrate]
    D --> E[Evaluate and explain]
    D --> F[Inference]
    F --> G[FastAPI]
    G --> H[Streamlit dashboard]
    F -.-> I[Optional GenAI explanation]
```

See [docs/architecture.md](docs/architecture.md) for what each part does.

## Data

No data is included. The proposed source is the UCI Student Performance dataset. See [data/README.md](data/README.md).

## Tech stack

- **Data and ML:** pandas, NumPy, scikit-learn
- **Explainability:** SHAP (optional extra)
- **API:** FastAPI, Pydantic
- **Interface:** Streamlit
- **Quality:** pytest, Ruff, GitHub Actions

## Setup

Requires Python 3.12 or newer. Commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

For the exact pinned versions, run `pip install -r requirements-dev.txt` and then `pip install --no-deps -e .`.

Optional extras, only needed for later milestones:

```powershell
pip install -e ".[explain]"   # SHAP explanations
```

## Run

```powershell
# Terminal 1: API at http://localhost:8000/api/health
uvicorn api.main:app --reload

# Terminal 2: interface at http://localhost:8501
streamlit run frontend/streamlit_app.py
```

## Test

```powershell
pytest
ruff check .
```

Skipped tests describe planned behaviour that is not built yet.

## Results

Not yet evaluated. This section will compare each model with the baseline using measured results.

## Screenshots

None yet. They will be added once the interface works.

## Limitations and responsible use

- Predictions must not be used for discipline, admission or grading decisions.
- Patterns from one school system may not apply to another.
- Feature importance shows association, not cause.
- Earlier grades can dominate the prediction and hide other factors.

## Roadmap

- [x] **A:** skeleton, environment and planned data contract
- [ ] **B:** exploratory analysis, preprocessing and baseline
- [ ] **C:** advanced methods, evaluation and explainability
- [ ] **D:** API, interface and optional GenAI feature
- [ ] **E:** full tests, documentation and final review

## License

Code: [MIT](LICENSE). Datasets keep their own licenses.
