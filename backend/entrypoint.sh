#!/bin/sh
set -e

echo "Applying database migrations..."
flask db upgrade

if [ "${SEED_ON_START:-false}" = "true" ]; then
  echo "Seeding sample tasks if database is empty..."
  flask seed-db --if-empty
fi

echo "Starting Gunicorn WSGI server..."
exec gunicorn --bind 0.0.0.0:5000 --workers 2 --access-logfile - --error-logfile - run:app
