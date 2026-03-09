# backend/config/settings/local.py

from .base import *

DEBUG = True

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if host.strip()
]

DB_ENGINE = os.getenv("DB_ENGINE", "sqlite")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": str(BASE_DIR / "db.sqlite3"),
    }
}

CSRF_TRUSTED_ORIGINS = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://10.24.44.173:5173",
]

CORS_ALLOWED_ORIGINS = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://10.24.44.173:5173",
]

CORS_ALLOW_CREDENTIALS = True

BACKEND_BASE_URL = "http://127.0.0.1:8000"
FRONTEND_BASE_URL = "http://127.0.0.1:5173"




SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_SSL_REDIRECT = False