"""RT5 extraction check (PREREG-RT5.md): every number in pubaug_table.csv must appear in its verbatim quote.
Usage (repo root): python3 -I experiments/lumen-bench/pubaug/check_quotes.py [table]
A count passes if the integer appears in the quote as a whole number, or if a percentage in the quote times the
arm N (which must itself appear in the quote) gives the count after rounding half up. week must appear too
(as a number), or, when the visit is reported in months, a month count m in the quote with round(m*52/12) == week
(rule added 2026-12-14 after extraction began, for visits printed as "6 m"/"12 months"; it changes no count).
Exit code 1 if any row fails. Quotes may join several sentences or table cells with ' | '."""
import sys, os, re, decimal
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'pubaug_table.csv')
T = pd.read_csv(path, dtype=str)
def nums(q): return re.findall(r'(?<![\d.])\d+(?:\.\d+)?(?![\d.])', q.replace(',', ''))
def half_up(x): return int(decimal.Decimal(x).quantize(decimal.Decimal('1'), rounding=decimal.ROUND_HALF_UP))
bad = 0
for i, r in T.iterrows():
    q = r.quote; ns = nums(q); ints = {n for n in ns if '.' not in n}
    pcts = [m.replace(',', '') for m in re.findall(r'(\d+(?:\.\d+)?)\s*%', q)]
    probs = []
    wk = int(float(r.week))
    months = [float(m) for m in re.findall(r'(\d+(?:\.\d+)?)\s*(?:m\b|mo\b|months?\b)', q)]
    if str(wk) not in ints and not any(round(m * 52 / 12) == wk for m in months): probs.append(f'week {r.week}')
    for rc, nc in [('r_drug', 'n_drug'), ('r_ctrl', 'n_ctrl')]:
        k, n = int(float(r[rc])), int(float(r[nc]))
        if str(n) not in ints: probs.append(f'{nc} {n}')
        if str(k) in ints: continue
        if any(half_up(decimal.Decimal(p) * n / 100) == k for p in pcts): continue
        probs.append(f'{rc} {k}')
    if probs:
        bad += 1; print(f'FAIL row {i} {r.trial} / {r.arm} wk {r.week}: not found in quote: {", ".join(probs)}')
print(f'{len(T)} rows checked, {bad} failed')
sys.exit(1 if bad else 0)
