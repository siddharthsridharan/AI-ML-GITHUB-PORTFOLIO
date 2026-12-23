# Architecture

This is the planned design. See the README roadmap for what is built.

```mermaid
flowchart LR
    A[PDF or DOCX] --> B[Check and parse]
    B --> C[Redact personal details]
    C --> D[Extract skills and experience]
    J[Job description] --> E
    D --> E[TF-IDF or embedding match]
    E --> F[Rank and explain]
    F --> G[Flask API]
    G --> H[React interface]
    H --> I[Human review]
```

## Components

| Location | Responsibility |
|---|---|
| `src/resume_screening/ingestion` | Check and load uploaded files |
| `src/resume_screening/parsing` | Extract text and sections |
| `src/resume_screening/nlp` | Clean text, extract skills and redact personal details |
| `src/resume_screening/features` | Build match features |
| `src/resume_screening/matching` | TF-IDF and embedding similarity |
| `src/resume_screening/ranking` | Combine scores and explain them |
| `src/resume_screening/evaluation` | Measure ranking quality |
| `src/resume_screening/fairness` | Audit for bias |
| `src/resume_screening/llm` | Optional structured extraction |
| `src/resume_screening/review` | Record human decisions |
| `api` | Flask API |
| `frontend` | React interface |

## Principles

- Training and inference share the same preprocessing code.
- Settings live in `configs/`, not in the code.
- The interface calls the API, so there is only one inference path.
- Core features run without an LLM.
