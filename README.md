# AfriDeploy Django Starter

Minimal Django project, wired up to read `DATABASE_URL` (set automatically
when you attach an AfriDeploy Postgres database to this project) via
`dj-database-url`. Falls back to a local sqlite file if none is attached.

## Local development

```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8080
```

## Routes

- `GET /` — hello-world JSON response
- `GET /health` — health check
