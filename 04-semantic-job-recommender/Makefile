.PHONY: install lint test api frontend recommend evaluate

install:
	python -m pip install -e ".[dev]"
	cd frontend && npm ci

lint:
	ruff check .
	ruff format --check .

test:
	pytest

api:
	flask --app api.main run --port 8000

frontend:
	cd frontend && npm run dev

recommend:
	python scripts/recommend.py

evaluate:
	python scripts/evaluate.py
