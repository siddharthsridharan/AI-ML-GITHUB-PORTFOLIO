# Architecture

This is the planned design. See the README roadmap for what is built.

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

## Components

| Location | Responsibility |
|---|---|
| `src/student_performance/data` | Load, validate and split the dataset |
| `src/student_performance/features` | Preprocess, build and select features |
| `src/student_performance/models` | Train, calibrate and save models |
| `src/student_performance/evaluation` | Metrics, plots, explanations and error analysis |
| `src/student_performance/inference` | Load a saved model and predict |
| `src/student_performance/genai` | Optional grounded explanations |
| `api` | HTTP interface |
| `frontend` | Streamlit dashboard |

## Principles

- Training and inference share the same preprocessing code.
- Settings live in `configs/`, not in the code.
- The interface calls the API, so there is only one inference path.
- Core features run without an LLM.
