# Methodology

This is the planned approach. No experiments have been run.

1. Check that each source is permitted before processing it.
2. Keep original values beside normalized values.
3. Compare exact-name matching with fuzzy entity resolution on labelled pairs.
4. Compare a keyword baseline with TF-IDF and Logistic Regression for industry classification.
5. Split labelled data by company so duplicates do not cross train and test sets.
6. Report macro F1 for classification, and precision, recall and F1 for duplicate matching.
7. Send low-confidence records to human review. Export only approved records.

Deep learning is not planned unless simple text models prove insufficient on labelled data.
