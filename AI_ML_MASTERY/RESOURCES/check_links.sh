#!/usr/bin/env bash
# Checks every URL in the curriculum markdown files. Usage: bash RESOURCES/check_links.sh  (run from AI_ML_MASTERY/)
# Output: "<status> <url>". 2xx/3xx = OK; 403/429 often means the site blocks bots (verify manually in a browser).
grep -rhoE 'https?://[^ )|>`"]+' --include='*.md' . | sed 's/[.,;]$//' | sort -u | while read -r url; do
  code=$(curl -sL -o /dev/null -w '%{http_code}' --max-time 20 -A 'Mozilla/5.0 (link-check)' "$url")
  echo "$code $url"
done
