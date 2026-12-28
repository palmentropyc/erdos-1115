#!/bin/sh
# Runs the tests. Needs Python 3 with numpy and scipy: PYTHON=/path/to/python sh run_all.sh
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
mkdir -p logs
"$PY" check.py > logs/check.log 2>&1 || { cat logs/check.log; echo "check.py FAILED"; exit 1; }
cat logs/check.log
echo "ALL TESTS PASSED"
