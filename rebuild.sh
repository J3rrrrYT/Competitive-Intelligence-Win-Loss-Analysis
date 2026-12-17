#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export MPLCONFIGDIR="$PWD/.cache/mpl"
export IPYTHONDIR="$PWD/.cache/ipython"
export JUPYTER_RUNTIME_DIR="$PWD/.cache/jupyter"
mkdir -p .cache/jupyter
for module in data_generation data_cleaning analysis workbook reports notebook; do
  python "python/$module.py"
done
python -m pytest -q
