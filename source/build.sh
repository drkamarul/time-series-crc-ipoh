#!/usr/bin/env bash
# Builds the site into _site/, ready for Netlify. Needs Quarto and Python 3 (no R).
# Slides, hands-on pages and data are copied as they are from materials/.
set -e
cd "$(dirname "$0")"
python3 make_downloads.py
quarto render
cp _headers _site/_headers
rm -rf _site/materials/*/data _site/materials/*/*.qmd _site/materials/check-setup.R
