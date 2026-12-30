import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

from .hosting import neon_database, vercel_hosts

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = False
TIME_ZONE = "Asia/Kolkata"
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
WSGI_APPLICATION = "catalogue.wsgi.application"
HOSTED = os.environ.get("VERCEL") == "1"
if HOSTED:
    ALLOWED_HOSTS = vercel_hosts(os.environ)
    if len(SECRET_KEY) < 50:
        raise ImproperlyConfigured("Set a strong DJANGO_SECRET_KEY on Vercel.")
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = True

ROOT_URLCONF = "catalogue.urls"
INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "catalogue",
]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
_validators = "django.contrib.auth.password_validation"
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": f"{_validators}.UserAttributeSimilarityValidator"},
    {
        "NAME": f"{_validators}.MinimumLengthValidator",
        "OPTIONS": {"min_length": 12},
    },
    {"NAME": f"{_validators}.CommonPasswordValidator"},
    {"NAME": f"{_validators}.NumericPasswordValidator"},
]
LOGIN_URL = "editor-login"
LOGIN_REDIRECT_URL = "editor"
LOGOUT_REDIRECT_URL = "home"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_SECURE = HOSTED or os.environ.get("DJANGO_SECURE_COOKIES") == "1"
CSRF_COOKIE_SECURE = SESSION_COOKIE_SECURE
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "OPTIONS": {
            "context_processors": ["django.contrib.auth.context_processors.auth"]
        },
    }
]
DATABASES: dict[str, dict[str, object]] = {}
if HOSTED:
    DATABASES["default"] = neon_database(os.environ.get("DATABASE_URL", ""))
else:
    DATABASES["default"] = {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("PGDATABASE", "catalogue"),
        "HOST": os.environ["PGHOST"],
        "USER": os.environ.get("PGUSER", ""),
        "PASSWORD": os.environ.get("PGPASSWORD", ""),
    }
