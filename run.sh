#!/usr/bin/env bash
set -e
export FLASK_APP=run:app
export FLASK_ENV=development
if [ "$1" = "migrate" ]; then
  alembic upgrade head
  exit 0
fi
exec gunicorn -b 0.0.0.0:8000 run:app
