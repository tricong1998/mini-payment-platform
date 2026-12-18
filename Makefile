.PHONY: up up-all down logs migrate revision dev-api dev-worker lint format typecheck test

up:
	docker compose up -d postgres redis

up-all:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

migrate:
	cd backend && alembic upgrade head

revision:
	cd backend && alembic revision --autogenerate -m "$(m)"

dev-api:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-worker:
	cd backend && arq app.workers.arq_settings.WorkerSettings

lint:
	cd backend && ruff check . && ruff format --check .

format:
	cd backend && ruff check --fix . && ruff format .

typecheck:
	cd backend && mypy app

test:
	cd backend && pytest -v
