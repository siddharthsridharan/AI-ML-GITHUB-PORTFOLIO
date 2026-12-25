# Architecture

| Location | Responsibility |
|---|---|
| `src/health_risk/data` | Download, check and prepare images |
| `src/health_risk/models` | CNN and logistic regression |
| `src/health_risk/evaluation` | Metrics |
| `src/health_risk/inference` | Load a saved CNN and score images |
| `scripts` | Download, train and evaluate |
| `reports` | Training history, results and model card |
| `frontend` | Streamlit dashboard |

## Main decisions

- **Training never uses the test images.** Only `scripts/evaluate.py` scores them.
- **There is no web API.** The dashboard is the only user of the model, so it loads the model directly.
- **Data and trained models stay out of Git.** Both can be recreated with the scripts.
- **Settings are in `configs/config.yaml`.**
