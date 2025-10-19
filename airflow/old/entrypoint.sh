#!/usr/bin/env bash
set -euo pipefail

echo "Running DB migrations..."
airflow db migrate

# Create admin if it doesn't exist (Airflow 3: use FAB)
if ! airflow users list >/dev/null 2>&1; then
  # Airflow 3 no longer exposes `airflow users create`, but `airflow fab` is available:
  echo "Creating admin user via FAB..."
  airflow fab create-admin \
    --username admin \
    --firstname Admin \
    --lastname User \
    --email admin@example.com \
    --password admin || true
fi

echo "Starting: airflow $*"
exec airflow "$@"
