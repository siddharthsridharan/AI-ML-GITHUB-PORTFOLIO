"""Download the UCI Student Performance dataset (CC BY 4.0)."""

from student_performance.config import PROJECT_ROOT, load_config
from student_performance.data.load_data import download


def main() -> None:
    """Download the configured file and check its contents."""
    config = load_config()
    source = config["dataset"]
    path = PROJECT_ROOT / config["paths"]["data"]
    download(source["url"], source["file"], source["sha256"], path)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
