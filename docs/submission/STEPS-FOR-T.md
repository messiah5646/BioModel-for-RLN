# Tonight: DOI for the frozen forecasts, then CT Open (prepared 2026-12-08; nothing has been uploaded or submitted)

## A. Get a DOI on Zenodo (about 10 minutes, do this first: the DOI date is what proves "frozen before results")
1. Download the bundle: `knowledge/claude/submission/LUMEN-frozen-forecasts-<commit>.zip` (also `SHA256SUMS.txt` beside it).
2. Go to https://zenodo.org, log in (GitHub or ORCID login works), click **New upload**.
3. Drag in the zip. Do not unzip it: one file keeps the hash checkable.
4. Fill the form from `docs/submission/zenodo-metadata.json`:
   - Resource type: **Dataset**. Title, Description, Keywords: copy as written.
   - Creators: **your name** (and ORCID if you have one). This is the only field we could not fill.
   - Licence: **Creative Commons Attribution 4.0** (recommended; pick another if you prefer).
   - Related works: `https://github.com/messiah5646/BioModel-for-RLN/tree/rounds-70-72` as "Is supplement to"; `arXiv:2604.16742` as "References".
   - Version: the commit in the zip file name.
5. Click **Reserve DOI** if you want to see it first, then **Publish**. Publishing cannot be undone (files are frozen; metadata can be edited later).
6. Paste the DOI back in the project chat. We then add it to the preprint, the reviewer pack and FROZEN-MD5.tsv.

OSF instead? Create a project at https://osf.io, upload the same zip, then **Create DOI** in project settings. Zenodo is quicker.

## B. CT Open (nothing to submit tonight)
- Checked on the live site 2026-12-10: the last round (Winter 2027) closed **1 Dec 2026**. No round is open now; the next one
  is not listed yet (expect a deadline around late Feb 2027). Every question in a round must be answered (JSON, letters a/b/c).
- CT Open gives you the trials; you cannot upload your own list. Our 38 trials are type-eligible and none is in their past sets.
1. Create an account at https://ct-open.net/register and verify your email (needed before any upload).
2. When a new round appears on the Benchmarks page, download its question file and drop it into the project.
3. We run `to_ctopen.py` on it: it writes `*_ctopen_submission.json` (the upload file) and a report.
4. Upload that JSON on the round's page before its deadline.
Details, rules and the honest expectation (our forecasts say "no significant win" for every trial): `ct_open/CT-OPEN-NOTES.md`.
