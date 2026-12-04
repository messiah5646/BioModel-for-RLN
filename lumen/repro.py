"""`lumen repro`: clean-clone reproduction harness (capability item C3, round 202).

Each audit (rule 10) re-runs decision results by hand, and four times a load-bearing input existed only on the
author's disk because `*.csv` is git-ignored (resp_table r94, questions.csv A195, extraction_g4.csv and strata_g3.csv
A200). This harness re-runs every offline decision script listed in docs/REPRO.tsv in a FRESH `git worktree` of one
commit (one worktree per entry, removed afterwards), so a file that was never committed fails as MISSING_INPUT.

Status per entry:
  OK                exit 0, output unchanged in git (byte-identical, or write_once wrote a matching .rerun copy)
  OK_OVERWRITE      exit 0, the script overwrote its committed output but the content equals it minus stamps
  DIFF              output differs minus stamps, or write_once raised ProvenanceError
  MISSING_INPUT     a file the script needs is not in the commit (FileNotFoundError)
  TRACKED_MODIFIED  exit 0 but the script changed a tracked file other than its output
  TIMEOUT / ERROR   ran too long / any other failure
Procedural tool only: no evidence labels, no slot status change, never writes to the source checkout.
"""
from __future__ import annotations
import csv, datetime, json, os, pathlib, re, shlex, subprocess, sys, tempfile
from . import provenance

REPO = provenance.REPO
SPEC = REPO / "docs" / "REPRO.tsv"
OK_STATUSES = {"OK", "OK_OVERWRITE"}


def load_spec(path=SPEC) -> list:
    rows = []
    with open(path) as fh:
        for r in csv.DictReader((l for l in fh if not l.startswith("#")), delimiter="\t"):
            r["timeout"] = int(r.get("timeout") or 900)
            r["args"] = r.get("args") or ""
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


def _same_minus_stamps(old: str, new: str, name: str) -> bool:
    if old == new:
        return True
    if name.endswith(".json"):
        try:
            return provenance._strip_stamps(json.loads(old)) == provenance._strip_stamps(json.loads(new))
        except ValueError:
            return False
    return False


def run_entry(repo, sha: str, e: dict) -> dict:
    out = {"id": e["id"], "script": f'{e["cwd"]}/{e["script"]}', "output": f'{e["cwd"]}/{e["output"]}'}
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="lumen-repro-"))
    wt = tmp / "wt"
    _git(repo, "worktree", "add", "--detach", "-q", str(wt), sha)
    try:
        cwd = wt / e["cwd"]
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
        rel_out = str(pathlib.PurePosixPath(e["cwd"]) / e["output"]) if e["cwd"] != "." else e["output"]
        other = sorted(c for c in changed if c != rel_out)
        if rel_out in changed:
            old = _git(wt, "show", f"{sha}:{rel_out}")
            new = (wt / rel_out).read_text()
            status = "OK_OVERWRITE" if _same_minus_stamps(old, new, rel_out) else "DIFF"
        if other and status in OK_STATUSES:
            status = "TRACKED_MODIFIED"
        out["status"] = status
        if other:
            out["tracked_modified"] = other
        return out
    finally:
        _git(repo, "worktree", "remove", "--force", str(wt), check=False)
        _git(repo, "worktree", "prune", check=False)
        try:
            tmp.rmdir()
        except OSError:
            pass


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
