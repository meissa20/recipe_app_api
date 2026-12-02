FROM python:3-alpine3.23

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

ARG DEV=false
ARG UID=1000
ARG GID=1000

COPY requirements.txt /tmp/requirements.txt
COPY requirements.dev.txt /tmp/requirements.dev.txt

RUN python -m venv /venv && \
    /venv/bin/pip install --upgrade pip && \
    /venv/bin/pip install -r /tmp/requirements.txt && \
    if [ "$DEV" = "true" ]; then \
        /venv/bin/pip install -r /tmp/requirements.dev.txt; \
    fi && \
    addgroup -g "$GID" django-user && \
    adduser -D -H -u "$UID" -G django-user django-user && \
    rm -rf /tmp

ENV PATH="/venv/bin:$PATH"

WORKDIR /app

USER django-user