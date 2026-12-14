#!/usr/bin/env bash
# Rebuild the numbers in docs/PREPRINT-draft-LN-forecasting.md that an outside reviewer is most likely to check.
# Run from the repository root: bash scripts/reproduce_paper.sh
# Needs Python 3 with numpy and pandas; `lumen verify` and `lumen repro` also need scipy (pip install -e .).
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== 1. Frozen forecasts unchanged (md5 against FROZEN-MD5.tsv)"
fail=0
while IFS=$'\t' read -r path md5 _; do
  case "$path" in ''|\#*|path) continue;; esac
  got=$(md5sum "$path" | cut -d' ' -f1)
  if [[ "$got" == "$md5"* ]]; then echo "ok   $path"; else echo "FAIL $path"; fail=1; fi
done < experiments/lumen-bench/prospective/FROZEN-MD5.tsv
echo "== 2. Headline confidence intervals (trial-level bootstrap)"
python3 -I experiments/review-2026-12-12/tf_check.py experiments/lumen-bench/timeforward/rt1_predictions.csv
echo "== 3. Headline robustness (drop one trial, drop one molecule, trials needed)"
python3 -I experiments/review-2026-12-12/robustness.py experiments/lumen-bench/timeforward/rt1_predictions.csv
echo "== 3b. Independent re-implementation of the headline, with refitted influence checks"
python3 -I experiments/review-2026-12-14/independent_rt1.py
echo "== 3c. RT5 journal-augmented headline: every number against its quote, then the scored run (about 80 s)"
python3 -I experiments/lumen-bench/pubaug/run_rt5.py | grep -A9 '"primary_combined"'
echo "== 3d. RT6 track-record shrinkage vs the plain pooled forecast (rewrites calib/rt6_result.json with identical numbers)"
python3 -I experiments/lumen-bench/calib/run_rt6.py | grep -A6 '"primary_M4_over_M1"'
echo "== 3e. Post hoc split by publication status (descriptive)"
python3 -I experiments/review-2026-12-14/pubdir_check.py | tail -12
echo "== 4. Test ledger matches docs/TEST-LEDGER.md (needs full git history: git fetch --unshallow)"
if python3 -I scripts/build_ledger.py . | diff -q - docs/TEST-LEDGER.md >/dev/null; then echo "ok   ledger"; else echo "DIFF ledger (new PREREGs since it was built, or a shallow clone)"; fi
echo "== 5. Package checks (need scipy)"
if python3 -c "import scipy" 2>/dev/null; then lumen verify && lumen repro; else echo "skipped: scipy not installed"; fi
exit $fail
