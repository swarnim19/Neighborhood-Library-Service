# Library Management — Flask API

Minimal, staff-facing Library Management REST API (Flask + PostgreSQL). This scaffold includes Redis and Elasticsearch and uses Alembic for migrations.

Quick start (requires Docker)

1. Copy example environment (optional):

```bash
cp .env.example .env
```

2. Start services:

```bash
docker-compose up --build -d
```

3. Run migrations:

```bash
docker-compose exec web bash -c "alembic upgrade head"
```

4. Seed sample data (example):

```bash
docker-compose exec web python -m app.scripts.seed
```

5. Open http://localhost:8000/health

Development notes
- App configuration uses environment variables: DATABASE_URL, REDIS_URL, ELASTICSEARCH_URL, SECRET_KEY.
- To run locally without Docker, create a virtualenv and install `pip install -r requirements.txt`.

Sample client (Python)

See `examples/client_sample.py` for a short script that creates a member, book, copy, borrows and returns.

Tests

Run tests with pytest:

```bash
pytest -q
```

Files of interest
- `app/` - application package (models, schemas, services, api blueprints)
- `migrations/` - alembic migrations
- `docker-compose.yml` - development stack
