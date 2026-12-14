# Depositing the frozen forecasts (Thomas's step)

The deposit gives the frozen forecasts an outside timestamp and a DOI, so a reader does not have to trust this repository's git history. It should happen before any of the 38 frozen trials posts results.

1. Build the package from the repository root (needs the full git history): `python3 -I scripts/build_deposit.py OUT_DIR`. It refuses to build if any frozen file has changed. It writes `lumen-frozen-forecasts-<commit>.zip` and `zenodo_metadata.json`.
2. Choose a licence (CC BY 4.0 is the usual choice for data on Zenodo) and fill the creator name in `zenodo_metadata.json`.
3. Sign in at zenodo.org, choose New upload, upload the zip, and copy the title, description, keywords and related link from `zenodo_metadata.json`. Resource type: Dataset.
4. Publish. Zenodo then shows the DOI and the date.
5. Put the DOI in `experiments/lumen-bench/prospective/FROZEN-MD5.tsv` (as a comment line), the preprint (§3.3 and §6) and `docs/REVIEWER-PACK-LUMEN.md`, replacing "[DOI once deposited]".

Each later freeze batch can be added as a new version of the same Zenodo record, so all versions share one concept DOI.
