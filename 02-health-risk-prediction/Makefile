.PHONY: install lint test download-data train evaluate frontend

install:
	python -m pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .

test:
	pytest

download-data:
	python scripts/download_data.py

train:
	python scripts/train.py

evaluate:
	python scripts/evaluate.py

frontend:
	streamlit run frontend/streamlit_app.py
