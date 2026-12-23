# Architecture

This is the planned design. See the README roadmap for what is built.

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

## Components

| Location | Responsibility |
|---|---|
| `src/health_risk/data` | Load, validate and split each condition's dataset |
| `src/health_risk/features` | Preprocess, build features and handle imbalance |
| `src/health_risk/models` | Train, calibrate, choose thresholds and save models |
| `src/health_risk/evaluation` | Metrics, plots, subgroup checks and error analysis |
| `src/health_risk/explainability` | Explain model features |
| `src/health_risk/inference` | Estimate risk with a saved model |
| `src/health_risk/genai` | Optional health information with citations |
| `vision_extension` | Separate optional CNN experiment |
| `api` | HTTP interface |
| `frontend` | Streamlit interface |

## Principles

- Training and inference share the same preprocessing code.
- Settings live in `configs/`, not in the code.
- The interface calls the API, so there is only one inference path.
- Core features run without an LLM.
