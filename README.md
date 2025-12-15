# Football Agent System

Simple Django project to manage players and dashboard for a football (soccer) agent.

## Project structure

- `manage.py` — Django CLI entry
- `football_agent_system/` — Django project package (settings, urls, wsgi, asgi)
- `core/` — main Django app (models, views, templates)
- `templates/` — project-level templates
- `static/` — static assets (css, js, images)
- `requirements.txt` — Python dependencies

## Prerequisites
- Python 3.10+ (adjust to system Python matching `django==6.0.0`)
- A virtual environment tool (`venv`, `virtualenv`)
- MySQL server (or change `DATABASES` in settings to SQLite for local development)
- OS-specific build tools for `mysqlclient` (on Windows install Microsoft Visual C++ Build Tools)

## Quick start (development)

1. Create and activate a virtual environment:

   Windows (PowerShell):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   Windows (cmd):
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure the database in `football_agent_system/settings.py` or use environment variables:
   - Create a MySQL database (default name in settings: `football_db`) and grant the configured user access.
   - For quick local testing you can switch `DATABASES` to use SQLite:

   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.sqlite3',
           'NAME': BASE_DIR / 'db.sqlite3',
       }
   }
   ```

4. Set a secure `SECRET_KEY` and other production settings by using environment variables or a `.env` file. In development the shipped `settings.py` keeps `DEBUG = True`, but change to `False` for production.

5. Run migrations and create a superuser:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. Run the development server:

   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/` and use the admin interface at `/admin/`.

## Useful notes & troubleshooting

- If you see `ModuleNotFoundError: No module named 'django'` — ensure your virtualenv is activated and `pip install -r requirements.txt` completed successfully.
- On Windows, installing `mysqlclient` may require the Microsoft Visual C++ Build Tools. Alternatively, use `mysql-connector-python` and change `ENGINE` to `django.db.backends.mysql` adapter/connector supported setup.
- If static files are not loading, run `python manage.py collectstatic` (and ensure `STATIC_ROOT` is configured for production).
- The project uses `crispy_forms` with `bootstrap5`; ensure the packages are installed (listed in `requirements.txt`).

## Production checklist

- Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
- Use a strong, secret `SECRET_KEY` from environment variables.
- Use a production-ready database and configure connection settings securely.
- Configure static/media serving (e.g., cloud storage, CDN, or web server + `collectstatic`).
- Configure HTTPS and secure headers (e.g., `SECURE_SSL_REDIRECT`, `CSRF_COOKIE_SECURE`).

## Where to look next

- App code: `core/models.py`, `core/views.py`, `core/forms.py`, `core/templates/core/`.
- Project settings: [football_agent_system/football_agent_system/settings.py](football_agent_system/football_agent_system/settings.py#L1-L200)

If you'd like, you can run an automated python manage.py check
