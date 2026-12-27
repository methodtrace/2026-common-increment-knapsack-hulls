"""Run every check, compare each output with its reference file, and verify MANIFEST.sha256."""
import hashlib, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

base = Path(__file__).resolve().parent
if not __debug__ or os.getenv('PYTHONOPTIMIZE') or sys.version_info < (3, 9):
    sys.exit("Use Python 3.9 or newer without optimization.")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(script):
    name = script.stem
    env = dict(os.environ, PYTHONHASHSEED='0', PYTHONUTF8='1')
    output = subprocess.check_output([sys.executable, '-B', script.name], cwd=script.parent, env=env)
    expected = base / 'expected' / (name + '.txt')
    output = output.replace(b'\r\n', b'\n')
    if output != expected.read_bytes():
        print(output.decode()[-1600:], flush=True)
        raise ValueError(name + " differs from the reference output")
    print("PASS", name, flush=True)


manifest = {}
for line in (base / 'MANIFEST.sha256').read_text().splitlines():
    value, path = line.split(None, 1)
    manifest[path.strip()] = value
for path, value in manifest.items():
    if digest((base / path).read_bytes()) != value:
        sys.exit(path + " does not match MANIFEST.sha256")
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / 'scripts'
    shutil.copytree(base / 'scripts', work)
    jobs = sorted(work.glob('check_*.py'))
    assert {x.stem for x in jobs} == {x.stem for x in (base / 'expected').glob('*.txt')}
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 1) as pool:
        list(pool.map(check, jobs))
print(len(jobs), "outputs matched.")
print("all results match MANIFEST.sha256 byte for byte")
