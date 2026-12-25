# Runs the API only.
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt pyproject.toml README.md ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
COPY api ./api
COPY configs ./configs
COPY data/sample ./data/sample
RUN pip install --no-cache-dir --no-deps -e .
RUN useradd --create-home appuser && mkdir -p data/processed && chown appuser data/processed
USER appuser
EXPOSE 8000
CMD ["python", "-m", "waitress", "--listen=0.0.0.0:8000", "api.main:app"]
