#!/bin/sh
set -eu
output=${1:?Provide a new directory for the preview}
mkdir "$output"
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export PGHOST="$output"
export DJANGO_SETTINGS_MODULE=catalogue.settings
python - "$output" <<'PY'
import sys
from pathlib import Path

import django
from django.template.loader import render_to_string

django.setup()
from catalogue.preview import preview_context

html = render_to_string("preview.html", preview_context())
Path(sys.argv[1], "index.html").write_text(html, encoding="utf-8")
PY
grep -Fq '<title>The AI Catalogue</title>' "$output/index.html"
