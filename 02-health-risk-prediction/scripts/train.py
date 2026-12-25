"""Train the models and check them on validation images. The test set is not used here."""

import json

import joblib

from health_risk.config import PROJECT_ROOT, load_config
from health_risk.data.load_data import load_splits
from health_risk.evaluation.metrics import evaluate
from health_risk.inference.predict import cnn_path, pneumonia_scores
from health_risk.models.baseline import train_logistic_regression
from health_risk.models.cnn import train_cnn


def main() -> None:
    """Train logistic regression, then one CNN for each seed."""
    config = load_config()
    paths, settings = config["paths"], config["training"]
    splits = load_splits(PROJECT_ROOT / paths["data"], config["dataset"]["sha256"])
    train, val = splits["train"], splits["val"]
    print(f"Training images: {len(train.labels)}, validation images: {len(val.labels)}")
    artifacts = PROJECT_ROOT / paths["artifacts"]
    artifacts.mkdir(exist_ok=True)

    baseline = train_logistic_regression(train)
    joblib.dump(baseline, artifacts / "logistic_regression.joblib")
    scores = baseline.predict_proba(val.images.reshape(len(val.images), -1))[:, 1]
    print("Logistic regression", evaluate(val.labels, scores))

    histories = {}
    for seed in settings["seeds"]:
        model, histories[str(seed)] = train_cnn(train, val, seed, settings)
        model.save(cnn_path(artifacts, seed))
        epochs = len(histories[str(seed)]["training_loss"])
        result = evaluate(val.labels, pneumonia_scores(model, val.images))
        print(f"CNN, seed {seed}, {epochs} epochs", result, flush=True)
    output = PROJECT_ROOT / paths["history"]
    output.write_text(json.dumps(histories, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
