#!/bin/sh
set -eu
output=${1:?Provide a new directory for the preview}
template=templates/home.html

# Only plain HTML can be published directly from the Django template.
if grep -Eq '\{(\{|%|#)' "$template"; then
  echo "Render the Django template before publishing it." >&2
  exit 1
fi
grep -Fq '<title>The AI Catalogue</title>' "$template"
mkdir "$output"
cp "$template" "$output/index.html"
