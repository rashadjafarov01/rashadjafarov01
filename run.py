"""Run one study by number or rebuild the entire portfolio."""
import os
import sys
from pathlib import Path

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'

import subprocess
root = Path(__file__).resolve().parent
studies = sorted(root.glob('[0-9][0-9]-*/analysis.py'))
if len(sys.argv) > 1:
    studies = [p for p in studies if p.parent.name.startswith(f'{int(sys.argv[1]):02}-')]
if not studies:
    raise SystemExit('Choose a study from 1 to 10')


for script in studies:
    subprocess.run([sys.executable, str(script)], check=True)
