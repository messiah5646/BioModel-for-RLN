"""Guard (reviewer R-20261128-5, round 176): v3-era scripts must write committed result JSONs and freezes only
through lumen.provenance.write_once / write_frozen, never with a bare open(..., 'w') / json.dump into open()."""
import re
from lumen import provenance

DIRS = ["lumen", "experiments/lumen-v3", "experiments/cure", "experiments/lumen-bench/prospective"]
BARE_DUMP = re.compile(r"json\.dump\([^\n]*open\(")
BARE_OPEN_RESULT = re.compile(r"open\([^\n]*(_result\.json|frozen_[^\n]*\.json)[^\n]*['\"]w['\"]")


def test_no_bare_writes_of_results_or_freezes():
    bad = []
    for d in DIRS:
        for f in (provenance.REPO / d).rglob("*.py"):
            for i, line in enumerate(f.read_text().splitlines(), 1):
                if BARE_DUMP.search(line) or BARE_OPEN_RESULT.search(line):
                    bad.append(f"{f.relative_to(provenance.REPO)}:{i}: {line.strip()[:100]}")
    assert not bad, "bare writes bypass write_once:\n" + "\n".join(bad)
