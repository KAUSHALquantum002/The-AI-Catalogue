#!/bin/sh
set -eu
sh scripts/check-docs.sh
python -m pip check
python -m ruff format --check manage.py catalogue tests
python -m ruff check manage.py catalogue tests
python -m mypy
python manage.py check
python manage.py test
python -m compileall -q manage.py catalogue tests
