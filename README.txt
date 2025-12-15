Football Agent System

Overview:
Simple Django project to manage players and a dashboard for a football (soccer) agent.

Quick setup (development):
1. Create virtualenv: python -m venv venv
2. Activate it: venv\Scripts\activate (Windows)
3. Install deps: pip install -r requirements.txt
4. Configure DB in football_agent_system/settings.py or switch to SQLite for local testing
5. Run migrations: python manage.py migrate
6. Create superuser: python manage.py createsuperuser
7. Run server: python manage.py runserver

Notes:
- If you get "No module named 'django'", activate venv and install requirements.
- Windows may require C++ build tools to install mysqlclient.
- Set DEBUG=False and configure ALLOWED_HOSTS and SECRET_KEY for production.

Contact:
Ask the maintainer for DB credentials or further assistance.
