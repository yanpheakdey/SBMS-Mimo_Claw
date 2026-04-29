"""
Local development settings — SQLite, no Redis, no S3.
"""
from datetime import timedelta
from sbms.settings import *  # noqa
from decouple import config

# Override database to SQLite
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Disable Celery (not available locally)
CELERY_BROKER_URL = "memory://"
CELERY_RESULT_BACKEND = "cache+memory://"

# Allow all origins in dev
CORS_ALLOW_ALL_ORIGINS = True

# Simpler JWT for dev
SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"] = timedelta(hours=1)

# Media files
MEDIA_ROOT = BASE_DIR / "media"
MEDIA_URL = "/media/"
