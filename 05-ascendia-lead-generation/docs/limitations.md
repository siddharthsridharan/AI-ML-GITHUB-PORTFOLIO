# Limitations

- The five sample companies are fictional, and the text rules were written with them in mind. Accuracy on real company text has not been measured.
- The rules know only the phrases in `configs/research_terms.yaml`. Other wording is missed.
- Customers and products are recognised from a short list of English words. Some will be missed, and some real providers will be marked as needing evidence.
- A company with real offices in two countries is marked as a conflict.
- Finding a quote shows what a source says. It does not prove the source is correct.
- Duplicates are found by exact domain or cleaned name, and only within one run.
- The optional AI planner adds no value yet. In three live runs with Llama 3.2 3B, it chose the same order as the rules every time and gave the same results, but took about 8 seconds instead of a fraction of a second. Both checks always run, so the order cannot change the result.
- There is no login, so a reviewer's name is not verified. Run it only on your own computer.
