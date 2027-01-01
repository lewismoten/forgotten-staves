"""Run the original scripts from their expected working directory."""
import csv
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
out = root / 'out'
out.mkdir(exist_ok=True)
for script in ('play.py', 'render.py', 'report.py'):
    print('Running', script, flush=True)
    subprocess.run([sys.executable, '-B', '-X', 'utf8', script], cwd=root, check=True)

score = ET.parse(out / 'Argus-Galop.musicxml')
bars = score.findall('part/measure')
with (out / 'measure-audit.csv').open(encoding='utf8', newline='') as f:
    rows = list(csv.DictReader(f))
if len(bars) != 111 or len(rows) != len(bars):
    raise RuntimeError('Unexpected score length or missing comparison rows')
print('Verified 111 segments. Open', out / 'Reading-desk.html')
