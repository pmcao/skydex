#!/usr/bin/env python3
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
audit = list(csv.DictReader((HERE / "circular_102_tess_audit.csv").open()))
xmatch = list(csv.DictReader((HERE / "wd180_edgeon_9_crossmatch.csv").open()))
curves = list(csv.DictReader((HERE / "folded_conjunction_curves.csv").open()))

assert len(audit) == 102, f"Expected 102 TESS-covered edge-on circular systems, got {len(audit)}"
assert len(xmatch) == 9, f"Expected 9 edge-on overlaps with white_dwarf_partners.csv, got {len(xmatch)}"
assert sum(1 for r in xmatch if r["tess_provenance"] != "NO_TESS_CONJ") == 8
assert sum(1 for r in audit if r["in_ecl1959"] == "1") == 15 or sum(1 for r in audit if r["in_rnd3205"] == "1") >= 14

by_id = {r["source_id"]: r for r in xmatch}
assert float(by_id["5213080743808714112"]["SLB_SNR"]) == 8.7 and by_id["5213080743808714112"]["parent_ecl_flagged"] == "0"
assert float(by_id["548058859427458688"]["OCC_SNR"]) == -13.5 and by_id["548058859427458688"]["parent_ecl_flagged"] == "0"
assert len(curves) > 60

print("OK: Verified 102 TESS-audited circular edge-on Gaia DR4 dark WDs and 9 edge-on WD180 overlaps.")
