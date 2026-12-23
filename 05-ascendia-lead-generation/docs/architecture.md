# Architecture

This is the planned design. See the README roadmap for what is built.

```mermaid
flowchart LR
    A[Supplied CSV or permitted source] --> B[Check source policy]
    B --> C[Extract and normalize]
    C --> D[Validate formats]
    D --> E[Remove duplicates]
    E --> F[Classify industry]
    F --> G[Score lead]
    G --> H[Human review]
    H --> I[Excel export]
```

## Components

| Location | Responsibility |
|---|---|
| `src/leadgen/discovery` | Load CSV files and enforce the source policy |
| `src/leadgen/extraction` | Extract company and business contact fields |
| `src/leadgen/normalization` | Standardize names and locations |
| `src/leadgen/validation` | Check email and phone formats |
| `src/leadgen/deduplication` | Find likely duplicate companies |
| `src/leadgen/enrichment` | Combine permitted company details |
| `src/leadgen/features` | Build text and pair features |
| `src/leadgen/nlp` | Classify industries and tag descriptions |
| `src/leadgen/scoring` | Score completeness and confidence |
| `src/leadgen/evaluation` | Measure classification and matching |
| `src/leadgen/genai` | Optional grounded company summary |
| `src/leadgen/review` | Queue uncertain records for people |
| `src/leadgen/export` | Export approved records |
| `api` | HTTP interface |
| `frontend` | Streamlit interface |

## Principles

- Training and inference share the same preprocessing code.
- Settings live in `configs/`, not in the code.
- The interface calls the API, so there is only one inference path.
- Core features run without an LLM.
