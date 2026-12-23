# Methodology

This is the planned approach. No experiments have been run.

1. Validate the job dataset and remove duplicates.
2. Use simple baselines first: random order and TF-IDF with cosine similarity.
3. Compare TF-IDF with a pretrained sentence-embedding model.
4. Add the hybrid ranker and measure what each part contributes.
5. Tune ranking weights on validation profiles only.
6. Report Recall@K and NDCG@K on held-out profiles, with the number of profiles and jobs.
7. Evaluate feedback separately, using only feedback given before each recommendation.

Embedding models are used as pretrained.
