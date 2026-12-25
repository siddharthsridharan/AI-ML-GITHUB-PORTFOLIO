"""Score the saved models on validation and test images, then save the results.

Every choice was made with validation images. The test images only check the finished models.
"""

import json

import joblib
import numpy as np

from health_risk.config import PROJECT_ROOT, load_config
from health_risk.data.load_data import load_splits
from health_risk.evaluation.metrics import evaluate
from health_risk.inference.predict import load_cnn, pneumonia_scores


def main() -> None:
    """Compare a constant guess, logistic regression and every CNN."""
    config = load_config()
    paths, seeds = config["paths"], config["training"]["seeds"]
    splits = load_splits(PROJECT_ROOT / paths["data"], config["dataset"]["sha256"])
    artifacts = PROJECT_ROOT / paths["artifacts"]
    cnns = {seed: load_cnn(artifacts, seed) for seed in seeds}
    baseline = joblib.load(artifacts / "logistic_regression.joblib")

    results = {
        "images": {name: np.bincount(split.labels).tolist() for name, split in splits.items()},
        "dashboard_seed": seeds[0],
    }
    for name in ("val", "test"):
        images, labels = splits[name]
        flat = images.reshape(len(images), -1)
        results[name] = {
            "always_pneumonia": evaluate(labels, np.ones(len(labels))),
            "logistic_regression": evaluate(labels, baseline.predict_proba(flat)[:, 1]),
            "cnn": {
                str(seed): evaluate(labels, pneumonia_scores(model, images))
                for seed, model in cnns.items()
            },
        }
        print(f"\n{name}: {len(labels)} images")
        rows = {k: v for k, v in results[name].items() if k != "cnn"}
        rows |= {f"cnn, seed {seed}": row for seed, row in results[name]["cnn"].items()}
        for model, row in rows.items():
            print(
                f"{model:<22} balanced accuracy {row['balanced_accuracy']:.3f}  "
                f"sensitivity {row['sensitivity']:.3f}  specificity {row['specificity']:.3f}  "
                f"missed {row['missed_pneumonia']:>3}  false alarms {row['false_alarms']:>3}"
            )
    output = PROJECT_ROOT / paths["results"]
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
