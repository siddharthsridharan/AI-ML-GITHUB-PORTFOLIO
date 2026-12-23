# Methodology

This is the planned approach. No experiments have been run.

1. Parse files and report anything that could not be read.
2. Redact personal details before matching.
3. Use TF-IDF with cosine similarity as the baseline.
4. Compare it with a pretrained sentence-embedding model on the same labelled pairs.
5. Split evaluation data by job so that tuning jobs do not appear in the test set.
6. Report Precision@K, Recall@K and NDCG@K with the number of jobs and resumes.
7. Swap details such as names and check whether scores change.

Embedding models are used as pretrained. No deep-learning model will be described as trained by this project unless that happens.
