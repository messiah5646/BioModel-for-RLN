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
- The Winter Open 2026 deadline was **30 Nov 2026**, so the next round we can enter is **Spring Open 2027 (due 28 Feb 2027)**.
- CT Open gives you the trials; you cannot upload your own list. Our 38 trials are type-eligible and none is in their past sets.
1. Open https://ct-open.net in your browser and register / sign up for updates (our cloud shell cannot open that site).
2. Note where the Spring 2027 question set will be posted and in what file format, and paste that into the project chat.
3. When the set is out: `python docs/submission/ct_open/to_ctopen.py <question_set_file> lumen_spring2027` gives the answer
   file plus a report of which of our trials were in it. We can run this for you if you drop the file into the project.
4. Submit the answer file through their site before 28 Feb 2027.
Details, rules and the honest expectation (our forecasts say "no significant win" for every trial): `ct_open/CT-OPEN-NOTES.md`.
