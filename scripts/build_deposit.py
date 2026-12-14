"""Build the Zenodo/OSF deposit of LUMEN's frozen prospective forecasts.
Usage (repo root, full git history needed): python3 -I scripts/build_deposit.py OUT_DIR
Writes OUT_DIR/lumen-frozen-forecasts-<git short hash>.zip and OUT_DIR/zenodo_metadata.json.
The zip holds every file listed in FROZEN-MD5.tsv, the pre-registration and freeze script beside each, FROZEN-MD5.tsv,
the errata file, a provenance table (first commit, its UTC time, md5 now and md5 at that commit) and a README.
It refuses to build if any frozen file's md5 differs from FROZEN-MD5.tsv. Licence and creator fields are left for the author."""
import hashlib, json, os, subprocess, sys, zipfile, glob
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
git = lambda *a: subprocess.check_output(['git', *a], text=True).strip()
head = git('rev-parse', '--short', 'HEAD')
md5 = lambda b: hashlib.md5(b).hexdigest()
TSV = 'experiments/lumen-bench/prospective/FROZEN-MD5.tsv'
frozen = [[x.strip() for x in l.split('\t')[:2]] for l in open(TSV) if l.strip() and not l.startswith('#')]
prov, files = [], {TSV, 'experiments/lumen-bench/prospective/ERRATA.md'}
for path, want in frozen:
    now = md5(open(path, 'rb').read())
    if not now.startswith(want): sys.exit(f'REFUSED: {path} md5 {now} != {want}')
    first = git('log', '--diff-filter=A', '--format=%H %cI', '--', path).splitlines()[-1].split()
    at_first = md5(subprocess.check_output(['git', 'show', f'{first[0]}:{path}']))
    n_commits = len(git('log', '--format=%H', '--', path).splitlines())
    prov.append(dict(file=path, md5=now, first_commit=first[0], first_commit_utc=first[1], md5_at_first_commit=at_first,
                     commits_touching_file=n_commits))
    d = os.path.dirname(path); files.add(path)
    files.update(glob.glob(os.path.join(d, 'PREREG*.md')) + glob.glob(os.path.join(d, 'AMENDMENT*.md'))
                 + glob.glob(os.path.join(d, 'DEVIATIONS*.md')) + glob.glob(os.path.join(d, 'freeze*.py')))
readme = f"""# LUMEN frozen prospective forecasts (lupus nephritis and SLE trials)

Forecasts for lupus trials that had not reported results when each forecast was made, frozen write-once in the public
repository https://github.com/messiah5646/BioModel-for-RLN and deposited here for an outside timestamp.
Built from commit {head} by scripts/build_deposit.py.

- `PROVENANCE.tsv`: for each frozen file, the commit that first added it, that commit's UTC time, the md5 now and at that
  commit, and how many commits touched it (1 means never edited).
- `experiments/lumen-bench/prospective/FROZEN-MD5.tsv`: the md5 register kept in the repository since round 158.
- Beside each frozen file: its pre-registration, any amendment or deviation note, and the script that froze it.
- `ERRATA.md`: append-only corrections; a frozen file is never edited.

Research only. Not clinical or drug-development guidance. Analyses were run by an AI agent under rules written by the
author; see the repository's preprint draft, section 2.0.
"""
tsv = 'file\tmd5\tfirst_commit\tfirst_commit_utc\tmd5_at_first_commit\tcommits_touching_file\n' + ''.join(
    '\t'.join(str(p[k]) for k in ['file', 'md5', 'first_commit', 'first_commit_utc', 'md5_at_first_commit', 'commits_touching_file']) + '\n' for p in prov)
zp = os.path.join(out, f'lumen-frozen-forecasts-{head}.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(files): z.write(f)
    z.writestr('README.md', readme); z.writestr('PROVENANCE.tsv', tsv)
meta = {"metadata": {
    "upload_type": "dataset",
    "title": "LUMEN: frozen prospective forecasts for unreported lupus nephritis and SLE trials",
    "description": "Write-once forecasts for lupus trials that had not posted results when each forecast was made, with md5 register, pre-registrations, freeze scripts and git provenance. Repository: https://github.com/messiah5646/BioModel-for-RLN (commit " + head + "). Research only; not clinical guidance.",
    "creators": [{"name": "[CREATOR: to be filled by T. Raju]"}],
    "license": "[LICENCE: to be chosen by T. Raju]",
    "keywords": ["lupus nephritis", "systemic lupus erythematosus", "clinical trial forecasting", "prospective forecasts", "model-based meta-analysis", "pre-registration"],
    "related_identifiers": [{"identifier": "https://github.com/messiah5646/BioModel-for-RLN", "relation": "isSupplementTo", "scheme": "url"}],
    "version": head}}
json.dump(meta, open(os.path.join(out, 'zenodo_metadata.json'), 'w'), indent=2)
print(f'{zp}: {len(files) + 2} files; {len(prov)} frozen files verified')
print(tsv)
