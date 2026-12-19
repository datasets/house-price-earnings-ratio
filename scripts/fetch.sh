#!/bin/sh
# Download the ONS workbook "House price to residence-based earnings ratio" (current edition) into archive/aff2.xlsx.
set -eu
cd "$(dirname "$0")/../archive"
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o aff2.xlsx \
  "https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/housing/datasets/ratioofhousepricetoresidencebasedearningslowerquartileandmedian/current/aff2ratioofhousepricetoresidencebasedearnings.xlsx"
