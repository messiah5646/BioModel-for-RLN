"""Build the DOI upload bundle (Zenodo/OSF) for LUMEN's write-once prospective forecasts.

Run from repo root:  python docs/submission/make_bundle.py [OUT_DIR]
Writes OUT_DIR/LUMEN-frozen-forecasts-<commit>.zip, OUT_DIR/SHA256SUMS.txt and docs/submission/BUNDLE-MANIFEST.tsv.
Checks every frozen file against FROZEN-MD5.tsv (first-commit md5, append-only) and refuses to build on any mismatch.
The zip is deterministic (fixed timestamps, sorted order) so the same commit gives the same zip hash.
"""
import hashlib, os, subprocess, sys, zipfile

FROZEN_MD5 = "experiments/lumen-bench/prospective/FROZEN-MD5.tsv"
GROUPS = {
    "frozen": [  # the write-once forecasts themselves (from FROZEN-MD5.tsv)
    ],
    "preregistration": [
        "experiments/lumen-bench/prospective/w1/PREREG-W1-2026-11-21.md",
        "experiments/lumen-bench/prospective/w1-sle/PREREG-W1-SLE.md",
        "experiments/lumen-bench/prospective/w1-sle/DISCLOSURE-run2-timing.md",
        "experiments/lumen-v3/PREREG-O1.md", "experiments/lumen-v3/PREREG-O2.md", "experiments/lumen-v3/PREREG-O3.md",
        "experiments/lumen-v3/PREREG-REC1.md",
        "experiments/lumen-bench/prospective/w3/PREREG-W3.md",
        "experiments/lumen-bench/prospective/w3/AMENDMENT-W3-assurance.md",
        "experiments/lumen-bench/prospective/w3/AMENDMENT-W3-batchK.md",
        "experiments/g1-reasoning/PREREG-G1.md", "experiments/g1-reasoning/DEVIATIONS-G1-freeze.md",
    ],
    "inputs_and_code": [
        "experiments/lumen-bench/lumen_forecast.py",
        "experiments/lumen-bench/resp_table.csv",
        "experiments/lumen-bench/sle/sri4_table.csv", "experiments/lumen-bench/sle/bicla_table.csv",
        "experiments/lumen-v3/cal1_units.csv", "experiments/lumen-v3/freeze_rec1.py",
        "experiments/lumen-v3/run_o1.py", "experiments/lumen-v3/run_o2.py", "experiments/lumen-v3/run_o3.py",
        "experiments/lumen-bench/prospective/w1-sle/freeze_w1sle.py",
        "experiments/lumen-bench/prospective/w3/freeze_w3.py", "experiments/lumen-bench/prospective/w3/w3_targets.csv",
        "experiments/lumen-bench/prospective/w3/sources/MANIFEST.tsv",
        "experiments/lumen-bench/prospective/rec1/sources/MANIFEST.tsv",
        "experiments/g1-reasoning/freeze_g1.py", "experiments/g1-reasoning/PROMPT-L.txt", "experiments/g1-reasoning/PROMPT-LP.txt",
        "experiments/g1-reasoning/CARDS-MD5.tsv",
    ],
    "paper": [
        "docs/PREPRINT-draft-LN-forecasting.md", "docs/PREPRINT-supplement-patient-level-and-reset.md",
        "docs/PREPRINT-changelog.md", "docs/REVIEWER-PACK-LUMEN.md",
    ],
    "submission": [
        "docs/submission/BUNDLE-README.md",
        "docs/submission/ct_open/lumen_ctopen_forecasts.csv",
        "docs/submission/ct_open/build_ctopen_table.py", "docs/submission/ct_open/to_ctopen.py",
    ],
}
DIRS = ["experiments/g1-reasoning/raw", "experiments/g1-reasoning/cards",
        "experiments/lumen-bench/prospective/w3/sources", "experiments/lumen-bench/prospective/rec1/sources"]


def sh(*a):
    return subprocess.check_output(a, text=True).strip()


def digest(p, algo):
    h = hashlib.new(algo)
    h.update(open(p, "rb").read())
    return h.hexdigest()


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "dist"
    os.makedirs(out_dir, exist_ok=True)
    head = sh("git", "rev-parse", "--short", "HEAD")
    frozen = []
    for line in open(FROZEN_MD5):
        if line.startswith("#") or not line.strip():
            continue
        p, m = line.rstrip("\n").split("\t")
        got = digest(p, "md5")
        if got != m:
            sys.exit(f"REFUSE: {p} md5 {got} != first-commit md5 {m}")
        frozen.append(p)
    GROUPS["frozen"] = frozen + [FROZEN_MD5]
    files = []
    for g, ps in GROUPS.items():
        for p in ps:
            if not os.path.exists(p):
                sys.exit(f"missing {p}")
            files.append((g, p))
    seen = {p for _, p in files}
    for d in DIRS:
        for p in sorted(sh("git", "ls-files", d).splitlines()):
            if p not in seen:
                files.append(("raw_evidence", p)); seen.add(p)
    rows = []
    for g, p in files:
        first = sh("git", "log", "--diff-filter=A", "--format=%h %cI", "--", p).splitlines()
        first = first[-1] if first else "uncommitted"
        rows.append((g, p, os.path.getsize(p), digest(p, "md5"), digest(p, "sha256"), first))
    man = "docs/submission/BUNDLE-MANIFEST.tsv"
    with open(man, "w") as fh:
        fh.write("# LUMEN frozen-forecast bundle manifest. The zip name carries the repo commit. first_commit = commit that first added the file.\n")
        fh.write("group\tpath\tbytes\tmd5\tsha256\tfirst_commit\n")
        for r in rows:
            fh.write("\t".join(map(str, r)) + "\n")
    name = f"LUMEN-frozen-forecasts-{head}.zip"
    zp = os.path.join(out_dir, name)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted([r[1] for r in rows] + [man]):
            zi = zipfile.ZipInfo(p, date_time=(2026, 12, 8, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, open(p, "rb").read())
        zi = zipfile.ZipInfo("README.md", date_time=(2026, 12, 8, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(zi, open("docs/submission/BUNDLE-README.md", "rb").read())
    with open(os.path.join(out_dir, "SHA256SUMS.txt"), "w") as fh:
        fh.write(f"{digest(zp, 'sha256')}  {name}\n")
    print(f"{zp}: {len(rows)} files, sha256 {digest(zp, 'sha256')}; frozen files verified {len(frozen)}/{len(frozen)}")


if __name__ == "__main__":
    main()
