"""Rule 12b helper: provenance for registry data that arrives through an MCP connector
instead of scripts/provenance/fetch.sh (shell egress to clinicaltrials.gov is refused by the
network proxy with 403 since 2026-12-07, round 210).

What it guarantees, and what it does NOT:
  - It records, in a committed manifest, the exact query string, the UTC of the connector call,
    the raw returned payload as written to a file, its byte count and md5, and the UTC of the
    stamp. A reviewer can re-issue the same query string and diff the payload.
  - It does NOT prove the payload is a byte-exact HTTP response: the connector returns its
    answer into the agent's context, and the agent writes it to the file. That transcription
    step is not machine-verified. Data stamped here is therefore labelled
    '12b-timed (connector provenance)', NEVER 'verifiably pre-registered via fetch.sh'.

Usage:
  python3 scripts/provenance/stamp_connector.py --tool <mcp tool name> --query <query string or @file>
      --call-utc <ISO8601 Z> --raw <payload file> --manifest <manifest.tsv> [--note <text>]
  python3 scripts/provenance/stamp_connector.py --selftest
"""
import argparse, datetime, hashlib, os, sys

COLS = ['call_utc', 'stamp_utc', 'tool', 'query', 'outfile', 'bytes', 'md5', 'transcription', 'note']
ISO = '%Y-%m-%dT%H:%M:%SZ'


def _iso(s):
    datetime.datetime.strptime(s, ISO)  # raises on a malformed timestamp
    return s


def stamp_call(tool, query, call_utc, raw, manifest, note='NA'):
    """Append one provenance row for a connector call. Returns the row as a dict."""
    if not os.path.exists(raw):
        raise SystemExit(f'raw payload file not found: {raw}')
    blob = open(raw, 'rb').read()
    if not blob.strip():
        raise SystemExit(f'raw payload file is empty: {raw}')
    row = dict(call_utc=_iso(call_utc),
               stamp_utc=datetime.datetime.now(datetime.timezone.utc).strftime(ISO),
               tool=tool,
               query=query.replace('\t', ' ').replace('\n', ' '),
               outfile=os.path.basename(raw),
               bytes=str(len(blob)),
               md5=hashlib.md5(blob).hexdigest(),
               transcription='agent-written (not byte-exact HTTP)',
               note=(note or 'NA').replace('\t', ' ').replace('\n', ' '))
    if row['stamp_utc'] < row['call_utc']:
        raise SystemExit('stamp_utc earlier than call_utc: refusing to write')
    new = not os.path.exists(manifest)
    with open(manifest, 'a') as f:
        if new:
            f.write('\t'.join(COLS) + '\n')
        f.write('\t'.join(row[c] for c in COLS) + '\n')
    return row


def _selftest():
    import json, tempfile
    d = tempfile.mkdtemp()
    raw = os.path.join(d, 'payload.json'); man = os.path.join(d, 'M.tsv')
    open(raw, 'w').write(json.dumps({'studies': [{'nctId': 'NCT00000001'}]}))
    r = stamp_call('mcp__Clinical_Trials__search_trials', 'cond=lupus', '2026-12-18T12:00:00Z', raw, man)
    assert r['md5'] == hashlib.md5(open(raw, 'rb').read()).hexdigest()
    lines = open(man).read().strip().split('\n')
    assert lines[0].split('\t') == COLS and len(lines) == 2, lines
    stamp_call('t', 'q', '2026-12-18T12:00:00Z', raw, man)
    assert len(open(man).read().strip().split('\n')) == 3
    # empty payload refused
    empty = os.path.join(d, 'empty.json'); open(empty, 'w').write('  ')
    try:
        stamp_call('t', 'q', '2026-12-18T12:00:00Z', empty, man); raise AssertionError('empty payload accepted')
    except SystemExit:
        pass
    # malformed timestamp refused
    try:
        stamp_call('t', 'q', 'yesterday', raw, man); raise AssertionError('bad timestamp accepted')
    except ValueError:
        pass
    # future call_utc refused
    try:
        stamp_call('t', 'q', '2099-01-01T00:00:00Z', raw, man); raise AssertionError('future call_utc accepted')
    except SystemExit:
        pass
    assert len(open(man).read().strip().split('\n')) == 3, 'refused calls must not append'
    print('stamp_connector selftest PASS')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--tool'); ap.add_argument('--query'); ap.add_argument('--call-utc')
    ap.add_argument('--raw'); ap.add_argument('--manifest'); ap.add_argument('--note', default='NA')
    a = ap.parse_args()
    if a.selftest:
        _selftest(); sys.exit(0)
    for k in ['tool', 'query', 'call_utc', 'raw', 'manifest']:
        if not getattr(a, k):
            ap.error(f'--{k.replace("_", "-")} is required')
    q = a.query
    if q.startswith('@'):
        q = open(q[1:]).read().strip()
    print('\t'.join(str(v) for v in stamp_call(a.tool, q, a.call_utc, a.raw, a.manifest, a.note).values()))
