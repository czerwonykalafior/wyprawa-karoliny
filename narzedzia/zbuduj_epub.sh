#!/usr/bin/env bash
# Skleja rozdziały (pliki z numerem na początku nazwy) w wyprawa-karoliny.epub.
set -euo pipefail
cd "$(dirname "$0")/.."

# Data w tytule pozwala odróżnić na Kindle kolejne wersje książki.
pandoc ksiazka/rozdzialy/[0-9]*.md \
  --from markdown-smart \
  --to epub3 \
  --resource-path ksiazka/rozdzialy \
  --toc --toc-depth 1 \
  --metadata title="Wyprawa Karoliny do Japonii ($(TZ=Europe/Warsaw date +%d.%m.%Y))" \
  --metadata lang=pl \
  --output wyprawa-karoliny.epub
