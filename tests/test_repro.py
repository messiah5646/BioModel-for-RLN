"""C3 (round 202): `lumen repro`, the clean-clone reproduction harness. Written and committed BEFORE lumen/repro.py.

The harness re-runs offline decision scripts in a FRESH `git worktree` of a commit, so an input that exists only on
the author's disk (git-ignored, never committed: resp_table r94, questions.csv A195, extraction_g4.csv and
strata_g3.csv A200) fails as MISSING_INPUT instead of silently passing. It compares each output with the committed
one minus provenance stamps, and flags any other tracked file the script modified. No network in these tests:
everything runs on a throwaway synthetic git repository."""
import json, pathlib, subprocess, sys
import pytest
from lumen import provenance, repro

REPO = provenance.REPO


def _git(cwd, *a):
    return subprocess.check_output(["git", *a], cwd=cwd, text=True)


@pytest.fixture
def toy(tmp_path):
    """A tiny repo: committed outputs + scripts; one input exists on disk but is git-ignored (never committed)."""
    r = tmp_path / "toy"
    r.mkdir()
    _git(r, "init", "-q")
    _git(r, "config", "user.email", "t@t"); _git(r, "config", "user.name", "t")
    (r / ".gitignore").write_text("*.csv\n.reruns/\n")
    (r / "out_ok.json").write_text(json.dumps({"a": 1, "run_utc": "2026-01-01T00:00:00Z", "git_head": "x"}))
    (r / "out_same.txt").write_text("same\n")
    (r / "out_diff.json").write_text(json.dumps({"a": 1}))
    (r / "out_miss.json").write_text(json.dumps({"n": 2}))
    (r / "other.txt").write_text("keep\n")
    (r / "ok.py").write_text("import json,datetime\n"
                             "json.dump({'a':1,'run_utc':datetime.datetime.utcnow().isoformat(),'git_head':'y'},"
                             "open('out_ok.json','w'))\n")
    (r / "same.py").write_text("open('out_same.txt','w').write('same\\n')\n")
    (r / "diff.py").write_text("import json; json.dump({'a': 2}, open('out_diff.json','w'))\n")
    (r / "miss.py").write_text("import json; rows=open('inputs.csv').read().split()\n"
                               "json.dump({'n': len(rows)}, open('out_miss.json','w'))\n")
    (r / "slow.py").write_text("import time; time.sleep(30)\n")
    (r / "touch.py").write_text("open('other.txt','w').write('changed\\n'); open('out_same.txt','w').write('same\\n')\n")
    (r / "prov.py").write_text("import sys; sys.stderr.write('lumen.provenance.ProvenanceError: x.json: re-run "
                               "forecasts differ from the committed freeze\\n'); sys.exit(1)\n")
    _git(r, "add", "-A"); _git(r, "commit", "-qm", "toy")
    (r / "inputs.csv").write_text("a\nb\n")          # on disk only: git-ignored, never committed
    return r


def _entry(script, output, timeout=20, args=""):
    return {"id": script, "cwd": ".", "script": script, "args": args, "output": output, "timeout": timeout}


def test_the_missing_input_really_runs_in_place(toy):
    """Control: in the author's checkout the script works, which is exactly why the loss went unnoticed."""
    subprocess.check_call([sys.executable, "miss.py"], cwd=toy)


def test_statuses_in_a_fresh_worktree(toy):
    spec = [_entry("ok.py", "out_ok.json"), _entry("same.py", "out_same.txt"), _entry("diff.py", "out_diff.json"),
            _entry("miss.py", "out_miss.json"), _entry("slow.py", "out_same.txt", timeout=1),
            _entry("touch.py", "out_same.txt"), _entry("prov.py", "out_same.txt")]
    rep = repro.report(spec, repo=toy, ref="HEAD")
    st = {e["id"]: e["status"] for e in rep["entries"]}
    assert st == {"ok.py": "OK_OVERWRITE", "same.py": "OK", "diff.py": "DIFF", "miss.py": "MISSING_INPUT",
                  "slow.py": "TIMEOUT", "touch.py": "TRACKED_MODIFIED", "prov.py": "DIFF"}
    miss = next(e for e in rep["entries"] if e["id"] == "miss.py")
    assert "inputs.csv" in miss["missing"]
    touch = next(e for e in rep["entries"] if e["id"] == "touch.py")
    assert touch["tracked_modified"] == ["other.txt"]
    assert rep["n_ok"] == 2 and rep["n_fail"] == 5
    assert rep["ref"] == _git(toy, "rev-parse", "HEAD").strip()


def test_worktree_is_removed_and_source_checkout_untouched(toy):
    before = _git(toy, "status", "--porcelain")
    repro.report([_entry("diff.py", "out_diff.json"), _entry("touch.py", "out_same.txt")], repo=toy, ref="HEAD")
    assert _git(toy, "worktree", "list").strip().count("\n") == 0      # only the main checkout is left
    assert _git(toy, "status", "--porcelain") == before
    assert json.loads((toy / "out_diff.json").read_text()) == {"a": 1}


def test_entries_run_independently(toy):
    """A script that dirties the worktree must not change the verdict of the next one."""
    rep = repro.report([_entry("touch.py", "out_same.txt"), _entry("same.py", "out_same.txt")], repo=toy, ref="HEAD")
    assert [e["status"] for e in rep["entries"]] == ["TRACKED_MODIFIED", "OK"]


@pytest.mark.parametrize("stderr,want", [
    ("FileNotFoundError: [Errno 2] No such file or directory: 'strata_g3.csv'", "MISSING_INPUT"),
    ("lumen.provenance.ProvenanceError: g4_result.json: re-run forecasts differ", "DIFF"),
    ("ZeroDivisionError: division by zero", "ERROR"),
])
def test_classify_failures(stderr, want):
    assert repro.classify(1, stderr) == want


def test_missing_names_are_extracted():
    err = "FileNotFoundError: [Errno 2] No such file or directory: 'experiments/g3-ifn/strata_g3.csv'"
    assert repro.missing_files(err) == ["experiments/g3-ifn/strata_g3.csv"]


def test_spec_covers_offline_decision_results():
    spec = repro.load_spec(REPO / "docs/REPRO.tsv")
    tracked = set(_git(REPO, "ls-files").split("\n"))
    ids = [e["id"] for e in spec]
    assert len(ids) == len(set(ids)) >= 15
    for e in spec:
        base = pathlib.PurePosixPath(e["cwd"])
        assert str(base / e["script"]) in tracked, e["id"]
        assert str(base / e["output"]) in tracked, e["id"]
        src = (REPO / e["cwd"] / e["script"]).read_text()
        assert "urlopen" not in src and "requests." not in src, e["id"]   # offline only
    must = {"rt1", "rt2", "cal1", "o1", "o2", "o3", "pow1", "g2", "g3_power", "g4", "g1_power"}
    assert must <= set(ids)


def test_float_noise_is_reported_not_failed(tmp_path):
    """Added in round 202 after the first live run (rt2 differed only in the 16th-17th digit, max rel 6.5e-16,
    from a newer numpy/BLAS): last-digit float noise (rel <= 1e-9) is OK_FLOAT; a real change is still DIFF.
    Committed before the tolerance code."""
    r = tmp_path / "f"; r.mkdir(); _git(r, "init", "-q")
    _git(r, "config", "user.email", "t@t"); _git(r, "config", "user.name", "t")
    (r / "o.json").write_text(json.dumps({"x": 0.20976031838290138, "s": "a"}))
    (r / "p.csv").write_text("id,v\nA,1.7504180213797298\n")
    (r / "noise.py").write_text("import json; json.dump({'x': 0.20976031838290135, 's': 'a'}, open('o.json','w'))\n"
                                "open('p.csv','w').write('id,v\\nA,1.7504180213797302\\n')\n")
    (r / "real.py").write_text("import json; json.dump({'x': 0.2097604, 's': 'a'}, open('o.json','w'))\n")
    (r / "csvreal.py").write_text("open('p.csv','w').write('id,v\\nA,1.75042\\n')\n")
    _git(r, "add", "-A"); _git(r, "commit", "-qm", "f")
    spec = [_entry("noise.py", "o.json"), _entry("real.py", "o.json"), _entry("csvreal.py", "o.json")]
    rep = repro.report(spec, repo=r, ref="HEAD")
    st = {e["id"]: e["status"] for e in rep["entries"]}
    assert st == {"noise.py": "OK_FLOAT", "real.py": "DIFF", "csvreal.py": "TRACKED_MODIFIED"}
    noise = rep["entries"][0]
    assert noise["float_noise"] == ["o.json", "p.csv"] and noise["max_rel_diff"] < 1e-9
    assert rep["n_ok"] == 1


def test_numeric_compare():
    assert repro.numeric_close("a,1.0000000000000002,b", "a,1.0,b")
    assert not repro.numeric_close("a,1.0,b", "a,1.001,b")
    assert not repro.numeric_close("a,1.0,b", "a,1.0,c")


def test_aside_mode_for_scripts_that_refuse_to_overwrite(tmp_path):
    """Added round 202 after the first live run: run_g2.py / run_g4.py stop with 'write-once: <out> exists'
    (audit r200 moved g4_result.json aside by hand). With aside=yes the harness moves the committed output out of
    the worktree before the run and compares the regenerated file with the commit. Committed before the code."""
    r = tmp_path / "a"; r.mkdir(); _git(r, "init", "-q")
    _git(r, "config", "user.email", "t@t"); _git(r, "config", "user.name", "t")
    (r / "g.json").write_text(json.dumps({"v": 1, "run_utc": "old"}))
    (r / "guard.py").write_text("import os, sys, json\n"
                                "if os.path.exists('g.json'): sys.exit('write-once: g.json exists')\n"
                                "json.dump({'v': 1, 'run_utc': 'new'}, open('g.json', 'w'))\n")
    (r / "silent.py").write_text("pass\n")
    _git(r, "add", "-A"); _git(r, "commit", "-qm", "a")
    plain = _entry("guard.py", "g.json")
    aside = dict(_entry("guard.py", "g.json"), id="guard-aside", aside="yes")
    none = dict(_entry("silent.py", "g.json"), aside="yes")
    st = {e["id"]: e["status"] for e in repro.report([plain, aside, none], repo=r, ref="HEAD")["entries"]}
    assert st == {"guard.py": "ERROR", "guard-aside": "OK_OVERWRITE", "silent.py": "ERROR"}
