# Health Risk Prediction

An educational prototype for estimating health risk from documented tabular data.

> **Status: project skeleton (Milestone A).** The structure, configuration and health-check endpoint work. Data processing, models, evaluation and GenAI features are not implemented. No model has been trained.

> **Medical notice:** This is an educational prototype. It is not a medical device, does not diagnose disease and does not give treatment advice. See [docs/medical_disclaimer.md](docs/medical_disclaimer.md).

## Problem and intended users

Accuracy alone can hide serious problems in health models, such as missed cases, poor calibration or uneven results across groups. This project aims to show how to evaluate a risk model responsibly, one documented condition at a time. It is intended for students and reviewers of machine learning work, not for patients or clinicians.

## Planned features

- One configuration file per condition
- Logistic Regression, Decision Tree and Random Forest compared with a baseline
- Class imbalance handling, calibration and threshold selection
- Recall, precision, F1, ROC-AUC, PR-AUC and subgroup checks
- Optional health information explainer that cites approved sources
- Separate optional CNN experiment, only if a suitable licensed image dataset is found

## Architecture

```mermaid
flowchart LR
    A[Condition dataset] --> B[Validate and split]
    B --> C[Preprocess and handle imbalance]
    C --> D[Train and calibrate]
    D --> E[Metrics and subgroup checks]
    D --> F[Risk predictor]
    F --> G[FastAPI]
    G --> H[Streamlit]
    K[Approved documents] -.-> R[Optional cited RAG]
    R -.-> G
```

See [docs/architecture.md](docs/architecture.md) for what each part does.

## Data

No data is included. The proposed first dataset is UCI Heart Disease. See [data/README.md](data/README.md).

## Tech stack

- **Data and ML:** pandas, NumPy, scikit-learn
- **Explainability:** SHAP (optional extra)
- **Deep learning:** TensorFlow (optional, only for the separate image experiment)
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
pip install -e ".[vision]"   # separate CNN experiment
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

- This is an educational prototype. It is not a medical device, does not diagnose disease and does not give treatment advice.
- Public datasets may be old, small and unrepresentative of today's patients.
- Subgroup results can be unreliable when groups are small.
- A risk score describes patterns in a dataset, not an individual's true risk.

## Roadmap

- [x] **A:** skeleton, environment and planned data contract
- [ ] **B:** exploratory analysis, preprocessing and baseline
- [ ] **C:** advanced methods, evaluation and explainability
- [ ] **D:** API, interface and optional GenAI feature
- [ ] **E:** full tests, documentation and final review

## License

Code: [MIT](LICENSE). Datasets keep their own licenses.
