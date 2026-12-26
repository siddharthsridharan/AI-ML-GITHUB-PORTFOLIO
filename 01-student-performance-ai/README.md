# Student Performance Prediction

Compare four ways to spot students who may need academic support, using public data.

> **Status: working demo.** It runs locally and has not been deployed or used with real students.
>
> Based on internship work at Edufyi Tech Solutions. This is a new version built with public data. It contains no company data, and its results are separate from the internship.

![Model comparison page](reports/figures/model_comparison.png)

## Problem

Teachers have limited time for extra check-ins. After the first grading period, can a student's grade and past failures show who may finish the year **below 10 out of 20**? This project compares a simple rule with three trained models. Teachers always make the decision.

## Results

All methods were tested with the same 5-fold cross-validation on 649 students, 100 of whom finished below 10.

| Method | F1 | Recall | Precision | Students flagged | Correctly flagged |
|---|---:|---:|---:|---:|---:|
| Grade rule (first grade below 10) | 0.685 | **0.88** | 0.56 | 157 | **88** |
| Logistic Regression | 0.663 | 0.58 | **0.77** | 75 | 58 |
| Random Forest | **0.729** | 0.70 | 0.76 | 92 | 70 |
| Neural network (8 hidden units) | 0.724 | 0.71 | 0.74 | 96 | 71 |

- **The best method depends on time.** The simple rule finds 18 more students than the Random Forest, but needs 65 more check-ins.
- **The Random Forest learned a simple rule.** Its decisions are identical to "first grade below 9". Past failures change its score but not its decisions.
- **The top two models are close.** The neural network's F1 is only 0.005 lower, which is too small a gap to call a winner.

## Features

- Checks the data and blocks columns that would reveal later results
- Compares all four methods on the same students
- Shows which inputs the selected model uses
- Provides a Flask API and a Streamlit dashboard
- Lets you try made-up examples and download the results

## How it works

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

More detail: [architecture](docs/architecture.md), [methodology](docs/methodology.md) and [data exploration](notebooks/01_student_eda.ipynb).

## Tech stack

- **Data and models:** pandas, NumPy, scikit-learn
- **API:** Flask, Pydantic
- **Dashboard:** Streamlit, Plotly
- **Quality:** pytest, Ruff, GitHub Actions

## Set up

Requires Python 3.12 or newer. These commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pip install --no-deps -e .
python scripts/download_data.py
python scripts/train.py
```

## Run

```powershell
# Terminal 1: API
flask --app api.main run --port 8000

# Terminal 2: dashboard at http://localhost:8501
streamlit run frontend/streamlit_app.py
```

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Check that the service is running |
| `POST /api/data/validate` | Check a CSV without saving it |
| `GET /api/analytics/summary` | Get totals for the dataset |
| `GET /api/models/compare` | Get measured results |
| `GET /api/models/importance` | See what the model uses |
| `POST /api/predict` | Try one example |
| `GET /api/reports/export` | Download results as CSV |

## Test

```powershell
pytest
ruff check .
```

## Limitations

- The data covers one course at two Portuguese schools. Results may not apply elsewhere.
- Only 100 students finished below 10, so small differences between models may be chance.
- The best model was chosen with the same folds used to report results, so its score may be slightly optimistic.
- No separate, later group of students was available for a final test.
- The model score has not been checked for calibration. Do not read it as an exact probability.
- Fairness across groups of students has not been measured.
- Results must not be used for grades, admission or discipline.

## Next steps

- Test on a later group of students
- Check results across groups of students
- Compare methods for a fixed number of check-ins

## Data and license

Data: P. Cortez (2008), [Student Performance](https://doi.org/10.24432/C5TG7T), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data is downloaded, not included. See [data/README.md](data/README.md).

Code: [MIT](LICENSE).
