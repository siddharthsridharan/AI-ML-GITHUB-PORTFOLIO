"""Download PneumoniaMNIST (CC BY 4.0)."""

from health_risk.config import PROJECT_ROOT, load_config
from health_risk.data.load_data import download


def main() -> None:
    """Download the configured file and check its contents."""
    config = load_config()
    path = PROJECT_ROOT / config["paths"]["data"]
    download(config["dataset"]["url"], config["dataset"]["sha256"], path)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
