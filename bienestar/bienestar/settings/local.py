from .base import *  # noqa

DEBUG = True
ALLOWED_HOSTS = ["*"]
CORS_ALLOW_ALL_ORIGINS = True

# Local database defaults to SQLite (already from env in base)

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'