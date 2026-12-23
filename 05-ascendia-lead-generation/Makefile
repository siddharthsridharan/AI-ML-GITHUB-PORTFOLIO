.PHONY: install lint test api frontend run-pipeline train-classifier evaluate

install:
	python -m pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .

test:
	pytest

api:
	uvicorn api.main:app --reload

frontend:
	streamlit run frontend/streamlit_app.py

run-pipeline:
	python scripts/run_pipeline.py

train-classifier:
	python scripts/train_classifier.py

evaluate:
	python scripts/evaluate.py
