.PHONY: install lint test api frontend download-data train

install:
	python -m pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .

test:
	pytest

api:
	flask --app api.main run --port 8000

frontend:
	streamlit run frontend/streamlit_app.py

download-data:
	python scripts/download_data.py

train:
	python scripts/train.py
