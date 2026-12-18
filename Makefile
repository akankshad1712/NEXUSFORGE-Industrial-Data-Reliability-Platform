.PHONY: install test lint run infra-up infra-down
install:
	pip install -e ".[dev]"
test:
	pytest -q
lint:
	ruff check src tests
run:
	uvicorn nexusforge.main:app --reload
infra-up:
	docker compose up -d postgres redpanda minio
infra-down:
	docker compose down
