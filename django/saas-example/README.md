# Django & SaaS Example

A small SaaS-style backend built with Django and Django REST
Framework: clients create prediction requests through the API,
and a Celery worker processes them asynchronously.

- `POST /api/prediction-requests/` stores the request and queues
  the prediction task; `GET` lists requests with their status
  (`pending` / `done` / `failed`) and prediction.
- `GET /health/` returns `{"status": "ok"}`.
- PostgreSQL and Redis run via Docker Compose; for local tests
  the app falls back to SQLite with Celery eager mode.

## Local (SQLite, eager tasks)

```bash
cd django/saas-example
pip install -r requirements.txt
CELERY_TASK_ALWAYS_EAGER=1 python manage.py test
python manage.py migrate
CELERY_TASK_ALWAYS_EAGER=1 python manage.py runserver
```

```bash
curl -X POST http://localhost:8000/api/prediction-requests/ \
  -H "Content-Type: application/json" \
  -d '{"features": {"a": 2.0, "b": 4.0}}'
curl http://localhost:8000/health/
```

## Docker Compose (PostgreSQL + Redis + worker)

```bash
cd django/saas-example
docker compose up --build
```

This starts the web service (gunicorn on port 8000), a Celery
worker, PostgreSQL and Redis.

## Notes

- The demo prediction is the mean of the feature values; replace
  `api/tasks.py` with a real model call (for example the
  end-to-end MLOps API) to turn this into a prediction service.
- Settings are environment-driven (`POSTGRES_*`,
  `CELERY_BROKER_URL`, `DJANGO_SECRET_KEY`, ...); see
  `config/settings.py`.
