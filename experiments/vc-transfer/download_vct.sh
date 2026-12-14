#!/bin/bash
# VC-T downloads (rule 12b: run only >= 1 h after AMENDMENT-VCT-A1, e7723c4 at 11:15:17Z). Manifest committed with the data commit.
set -euo pipefail
cd "$(dirname "$0")"; F=../../scripts/provenance/fetch.sh; MAN=MANIFEST-vct.tsv
mkdir -p data/gse316688 data/a319 data/gse263931 data/gse304878 data/gse290722 data/gse324824
for u in f3d8a246-5608-493d-9859-564cc808ebe1:Bcells 5aea78fc-3b9d-481e-b218-53f70fb642c7:LDG \
         e50cf20c-e9e1-4160-b85a-0cfe355308c5:Monocytes 60b09f14-c439-4cd2-881f-74b72b385762:Tcells \
         5713a9d0-622c-40f5-8f44-08ddb7834c39:Myeloid; do
  id=${u%%:*}; n=${u##*:}; bash $F https://datasets.cellxgene.cziscience.com/$id.h5ad data/a319/CD3xCD19_$n.h5ad $MAN
done
for g in GSE263931 GSE304878 GSE290722; do
  lc=$(echo $g | tr A-Z a-z); bash $F https://ftp.ncbi.nlm.nih.gov/geo/series/${g:0:6}nnn/$g/suppl/${g}_RAW.tar data/$lc/${g}_RAW.tar $MAN
  tar -xf data/$lc/${g}_RAW.tar -C data/$lc
done
for f in PBMC_RNA_matrix.mtx.gz PBMC_RNA_features.tsv.gz PBMC_RNA_barcodes.tsv.gz PBMC_metadata_per_cell.csv.gz; do
  bash $F https://ftp.ncbi.nlm.nih.gov/geo/series/GSE324nnn/GSE324824/suppl/GSE324824_$f data/gse324824/GSE324824_$f $MAN
done
# A2: GSE316688 MS ocrelizumab discovery cohort (annotated h5mu, 6.8 GB) + donor metadata
for f in annotated_discovery.h5mu donor_metadata.tsv.gz; do
  bash $F https://ftp.ncbi.nlm.nih.gov/geo/series/GSE316nnn/GSE316688/suppl/GSE316688_$f data/gse316688/GSE316688_$f $MAN
done
