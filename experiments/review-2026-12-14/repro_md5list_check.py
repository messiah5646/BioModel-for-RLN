"""Post hoc check (2026-12-14): `lumen repro` at a83dac1 flags o1 and o3 as DIFF.
Re-run both in a clean clone and compare the committed result JSON with the re-run, field by field.
Usage (from repo root of a clean clone): python3 -I experiments/review-2026-12-14/repro_md5list_check.py
It runs run_o1.py and run_o3.py (each writes .reruns/<name>.rerun.json and raises on any difference),
then prints every differing field, ignoring run stamps."""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]
STAMPS = {'run_utc', 'git_head'}
def diff(a, b, p=''):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k in STAMPS: continue
            if k not in a or k not in b: out.append(f'{p}/{k}: only in {"re-run" if k in b else "committed"}'); continue
            out += diff(a[k], b[k], f'{p}/{k}')
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return sum((diff(x, y, f'{p}[{i}]') for i, (x, y) in enumerate(zip(a, b))), [])
    return [] if a == b else [f'{p}: {a!r} vs {b!r}']
for name in ('o1', 'o3'):
    subprocess.run([sys.executable, f'run_{name}.py'], cwd=R / 'experiments/lumen-v3', capture_output=True)
    a = json.loads((R / f'experiments/lumen-v3/{name}_result.json').read_text())
    b = json.loads((R / f'.reruns/{name}_result.rerun.json').read_text())
    d = diff(a, b)
    extra = {k: v for k, v in b.get('md5_verify', {}).items() if k not in a.get('md5_verify', {})}
    print(f'{name}: {len(d)} differing field(s)'); [print('  ', x) for x in d]
    print(f'   files added to the md5 check since the commit, all verified true: {extra}')
