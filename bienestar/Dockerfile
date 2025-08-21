# syntax=docker/dockerfile:1
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1 \
	PIP_DISABLE_PIP_VERSION_CHECK=on \
	PIP_NO_CACHE_DIR=off

WORKDIR /app

# System dependencies
RUN apt-get update \
	&& apt-get install -y --no-install-recommends build-essential libpq-dev \
	&& rm -rf /var/lib/apt/lists/*

# Install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy project
COPY . /app

# Static collection at build time (optional)
RUN python /app/manage.py collectstatic --noinput || true

EXPOSE 8000
CMD ["gunicorn", "bienestar.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]