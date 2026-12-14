"""`lumen repro`: clean-clone reproduction harness (capability item C3, round 202).

Each audit (rule 10) re-runs decision results by hand, and four times a load-bearing input existed only on the
author's disk because `*.csv` is git-ignored (resp_table r94, questions.csv A195, extraction_g4.csv and strata_g3.csv
A200). This harness re-runs every offline decision script listed in docs/REPRO.tsv in a FRESH `git worktree` of one
commit (one worktree per entry, removed afterwards), so a file that was never committed fails as MISSING_INPUT.

Status per entry:
  OK                exit 0, output unchanged in git (byte-identical, or write_once wrote a matching .rerun copy)
  OK_OVERWRITE      exit 0, the script overwrote its committed output but the content equals it minus stamps
  OK_FLOAT          as OK/OK_OVERWRITE, but some tracked output differs only by float noise (every number within
                    relative 1e-9; added round 202 after rt2 differed at max rel 6.5e-16 under a newer numpy/BLAS)
  DIFF              output differs minus stamps, or write_once raised ProvenanceError
  MISSING_INPUT     a file the script needs is not in the commit (FileNotFoundError)
  TRACKED_MODIFIED  exit 0 but the script changed a tracked file other than its output
  TIMEOUT / ERROR   ran too long / any other failure
Procedural tool only: no evidence labels, no slot status change, never writes to the source checkout.
"""
from __future__ import annotations
import csv, datetime, json, os, pathlib, re, shlex, shutil, subprocess, sys, tempfile
from . import provenance

REPO = provenance.REPO
SPEC = REPO / "docs" / "REPRO.tsv"
OK_STATUSES = {"OK", "OK_OVERWRITE", "OK_FLOAT"}
REL_TOL = 1e-9
_NUM = re.compile(r"(-?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?)")


def _rel(a: float, b: float) -> float:
    return 0.0 if a == b else abs(a - b) / max(abs(a), abs(b), 1e-300)


def numeric_diff(old: str, new: str):
    """Max relative difference over number tokens if the texts are equal apart from numbers, else None."""
    a, b = _NUM.split(old), _NUM.split(new)
    if len(a) != len(b):
        return None
    worst = 0.0
    for i, (x, y) in enumerate(zip(a, b)):
        if i % 2 == 0:
            if x != y:
                return None
        elif x != y:
            worst = max(worst, _rel(float(x), float(y)))
    return worst


def numeric_close(old: str, new: str, tol: float = REL_TOL) -> bool:
    d = numeric_diff(old, new)
    return d is not None and d <= tol


def load_spec(path=SPEC) -> list:
    rows = []
    with open(path) as fh:
        for r in csv.DictReader((l for l in fh if not l.startswith("#")), delimiter="\t"):
            r["timeout"] = int(r.get("timeout") or 900)
            r["args"] = r.get("args") or ""
            r["aside"] = (r.get("aside") or "").strip().lower() == "yes"
            rows.append(r)
    return rows


def missing_files(stderr: str) -> list:
    return re.findall(r"No such file or directory: '([^']+)'", stderr)


def classify(returncode: int, stderr: str) -> str:
    if returncode == 0:
        return "OK"
    if "ProvenanceError" in stderr:
        return "DIFF"
    if "FileNotFoundError" in stderr or missing_files(stderr):
        return "MISSING_INPUT"
    return "ERROR"


def _git(cwd, *a, check=True) -> str:
    return subprocess.run(["git", *a], cwd=cwd, text=True, capture_output=True, check=check).stdout


def compare(old: str, new: str, name: str):
    """'same' (minus stamps), ('float', max_rel) or 'diff'."""
    if old == new:
        return "same"
    if name.endswith(".json"):
        try:
            a, b = provenance._strip_stamps(json.loads(old)), provenance._strip_stamps(json.loads(new))
        except ValueError:
            a = b = None
        if a is not None:
            if a == b:
                return "same"
            old, new = json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True)
    d = numeric_diff(old, new)
    return ("float", d) if d is not None and d <= REL_TOL else "diff"


def run_entry(repo, sha: str, e: dict) -> dict:
    j = lambda a, b: str(pathlib.PurePosixPath(a) / b)
    rel_out = j(e["cwd"], e["output"])
    out = {"id": e["id"], "script": j(e["cwd"], e["script"]), "output": rel_out}
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="lumen-repro-"))
    wt = tmp / "wt"
    _git(repo, "worktree", "add", "--detach", "-q", str(wt), sha)
    try:
        cwd = wt / e["cwd"]
        if e.get("aside") in (True, "yes") and (wt / rel_out).exists():
            # the script refuses to overwrite its committed output (run_g2/run_g4): move it out of the worktree
            shutil.move(str(wt / rel_out), str(tmp / "aside_committed_output"))
            out["aside"] = True
        env = dict(os.environ, PYTHONPATH=str(wt), PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg")
        t0 = datetime.datetime.now(datetime.timezone.utc)
        try:
            p = subprocess.run([sys.executable, e["script"], *shlex.split(e["args"])], cwd=cwd, env=env, text=True,
                               capture_output=True, timeout=e["timeout"])
            rc, err = p.returncode, p.stderr
        except subprocess.TimeoutExpired:
            out.update(status="TIMEOUT", seconds=e["timeout"])
            return out
        out["seconds"] = round((datetime.datetime.now(datetime.timezone.utc) - t0).total_seconds(), 1)
        status = classify(rc, err)
        if status != "OK":
            out.update(status=status, stderr_tail=err.strip().splitlines()[-3:])
            if status == "MISSING_INPUT":
                out["missing"] = missing_files(err)
            return out
        changed = [l[3:] for l in _git(wt, "status", "--porcelain", "--untracked-files=no").splitlines()]
        noise, worst, other = [], 0.0, []
        if not (wt / rel_out).exists():
            out.update(status="ERROR", stderr_tail=["output not produced"])
            return out
        for c in sorted(changed):
            if not (wt / c).exists():
                other.append(c); continue
            res = compare(_git(wt, "show", f"{sha}:{c}"), (wt / c).read_text(), c)
            if res == "same":          # overwritten, equal minus stamps (output or a tracked side file)
                status = "OK_OVERWRITE" if status == "OK" else status
            elif isinstance(res, tuple):
                noise.append(c); worst = max(worst, res[1])
            elif c == rel_out:
                status = "DIFF"
            else:
                other.append(c)
        if noise and status in OK_STATUSES:
            status = "OK_FLOAT"
        if other and status in OK_STATUSES:
            status = "TRACKED_MODIFIED"
        if noise:
            out.update(float_noise=noise, max_rel_diff=worst)
        out["status"] = status
        if other:
            out["tracked_modified"] = other
        return out
    finally:
        _git(repo, "worktree", "remove", "--force", str(wt), check=False)
        _git(repo, "worktree", "prune", check=False)
        shutil.rmtree(tmp, ignore_errors=True)   # this run's own temp dir only


def report(spec=None, repo=REPO, ref="HEAD", only=None) -> dict:
    spec = load_spec() if spec is None else spec
    if only:
        spec = [e for e in spec if e["id"] in only]
    sha = _git(repo, "rev-parse", ref).strip()
    entries = [run_entry(repo, sha, e) for e in spec]
    n_ok = sum(e["status"] in OK_STATUSES for e in entries)
    return {"tool": "lumen repro (C3, round 202)", "ref": sha,
            "checked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "n_entries": len(entries), "n_ok": n_ok, "n_fail": len(entries) - n_ok, "entries": entries}


def text(rep: dict) -> str:
    lines = [f"lumen repro at {rep['ref'][:7]} ({rep['checked_utc']}): {rep['n_ok']}/{rep['n_entries']} reproduce "
             f"in a fresh worktree"]
    for e in rep["entries"]:
        extra = ""
        if e.get("missing"):
            extra = " missing: " + ", ".join(e["missing"])
        elif e.get("tracked_modified"):
            extra = " modified: " + ", ".join(e["tracked_modified"])
        elif e["status"] not in OK_STATUSES and e.get("stderr_tail"):
            extra = " | " + e["stderr_tail"][-1][:160]
        lines.append(f"  [{e['status']:<16}] {e['id']:<12} {e.get('seconds', '-')}s {e['output']}{extra}")
    return "\n".join(lines)
