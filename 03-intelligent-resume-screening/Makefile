.PHONY: install lint test api frontend demo evaluate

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

demo:
	python scripts/run_demo.py

evaluate:
	python scripts/evaluate.py
