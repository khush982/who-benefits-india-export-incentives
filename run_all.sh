#!/usr/bin/env bash
# Rebuild everything: download data, rerun the analysis, check references, build the web page.
# Usage: bash run_all.sh            (needs internet for the UN Comtrade download)
#        bash run_all.sh --no-data  (skip the download; rebuild from the committed outputs)
set -euo pipefail
cd "$(dirname "$0")"

if [[ "${1:-}" != "--no-data" ]]; then
  jupyter nbconvert --to notebook --execute --inplace \
    --ExecutePreprocessor.timeout=600 analysis/01_india_textile_exports.ipynb
fi
python analysis/02_rule_changes.py > /dev/null
python scripts/extract_rodtep_schedule.py
python analysis/03_rodtep_textile_rates.py > /dev/null
python scripts/coding_agreement.py > /dev/null
python scripts/check_references.py
if [[ -f data/author_verification.csv ]]; then python scripts/verification_summary.py; fi
python scripts/build_site.py
echo "Done. Open docs/index.html to view the page."
