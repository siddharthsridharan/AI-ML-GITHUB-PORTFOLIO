"""Compare the models, save the results and save the selected model."""

import json

from student_performance.config import PROJECT_ROOT, load_config
from student_performance.data.load_data import load_raw
from student_performance.models.registry import save_model
from student_performance.pipeline import run_training


def main() -> None:
    """Run the full training workflow."""
    config = load_config()
    paths = config["paths"]
    frame = load_raw(PROJECT_ROOT / paths["data"], config["dataset"]["sha256"])
    model, results = run_training(frame, config)

    output = PROJECT_ROOT / paths["results"]
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8", newline="\n")
    metadata = {key: results[key] for key in ("selected_model", "features", "pass_mark", "method")}
    save_model(model, metadata, PROJECT_ROOT / paths["artifacts"])

    print(f"{results['method']}\n")
    print(f"{'Model':<22}{'F1':>8}{'Recall':>8}{'Precision':>11}{'Flagged':>9}{'Correct':>9}")
    for row in results["models"]:
        print(
            f"{row['model']:<22}{row['f1']:>8.4f}{row['recall']:>8.2f}{row['precision']:>11.2f}"
            f"{row['students_flagged']:>9}{row['correctly_flagged']:>9}"
        )
    print(f"\nSelected model: {results['selected_model']}")


if __name__ == "__main__":
    main()
