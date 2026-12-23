# Architecture

This is the planned design. See the README roadmap for what is built.

```mermaid
flowchart LR
    A[Job dataset] --> B[Validate and clean]
    B --> C[TF-IDF and embedding indexes]
    U[User profile] --> D[Retrieve jobs]
    C --> D
    D --> E[Hybrid ranking]
    E --> F[Grounded reasons]
    F --> G[Flask API]
    G --> H[React interface]
    H --> I[Feedback]
    I --> E
```

## Components

| Location | Responsibility |
|---|---|
| `src/job_recommender/ingestion` | Load and validate job data |
| `src/job_recommender/profiles` | Build user profiles |
| `src/job_recommender/nlp` | Clean text and standardize skills |
| `src/job_recommender/features` | Build preference features |
| `src/job_recommender/retrieval` | Find candidate jobs |
| `src/job_recommender/ranking` | Combine scores and explain them |
| `src/job_recommender/feedback` | Store and apply feedback |
| `src/job_recommender/evaluation` | Measure recommendation quality |
| `src/job_recommender/genai` | Optional grounded career assistant |
| `api` | Flask API |
| `frontend` | React interface |

## Principles

- Training and inference share the same preprocessing code.
- Settings live in `configs/`, not in the code.
- The interface calls the API, so there is only one inference path.
- Core features run without an LLM.
