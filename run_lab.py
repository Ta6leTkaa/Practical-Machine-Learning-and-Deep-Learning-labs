"""Run one notebook and save outputs directly in its original file."""
import os, sys, time, traceback
from pathlib import Path
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
name = sys.argv[1]
if name == 'lab02' or not (root / name / f'{name}.ipynb').is_file():
    raise SystemExit(f'Notebook unavailable or excluded: {name}')
folder = root / name
os.chdir(folder)
os.environ.setdefault('PYTORCH_ENABLE_MPS_FALLBACK', '1')
os.environ.setdefault('MPLBACKEND', 'Agg')
os.environ.setdefault('YOLO_CONFIG_DIR', str(root / 'logs' / 'ultralytics'))
nb = nbformat.read(f'{name}.ipynb', as_version=4)
output = folder / f'{name}.ipynb'

def save_notebook():
    temporary = folder / f'.{name}.running.ipynb'
    nbformat.write(nb, temporary)
    os.replace(temporary, output)

def started(cell, cell_index, **kwargs):
    if cell.cell_type == 'code':
        print(f'{time.strftime("%F %T")} {name} cell {cell_index}: start', flush=True)

def finished(cell, cell_index, **kwargs):
    if cell.cell_type == 'code':
        print(f'{time.strftime("%F %T")} {name} cell {cell_index}: done', flush=True)

client = NotebookClient(nb, timeout=86400, kernel_name='python3',
                        resources={'metadata': {'path': str(folder)}},
                        on_cell_start=started, on_cell_executed=finished)
try:
    client.execute()
except BaseException:
    save_notebook()
    traceback.print_exc()
    print(f'{name}: FAILED; partial results saved in original notebook', flush=True)
    raise
else:
    save_notebook()
    print(f'{name}: COMPLETED', flush=True)
