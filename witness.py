#!/usr/bin/env python3
"""KEYSTONE-style independent witness for the name claim.

Passes only when the evidence, recomputed from the rows, fails the declared
criteria and the recorded verdict says so. Fails if the evidence is edited to
claim support, or if the declared accuracies disagree with the rows.
"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent

def main():
    evp = Path(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == "--evidence" else H / "EVIDENCE.json"
    ev = json.loads(evp.read_text())
    rows = json.loads((H / "ARC_ROWS.json").read_text())
    a1 = sum(1 for r in rows["arc1"]["rows"] if r["solved"]) / rows["arc1"]["n"]
    a2 = sum(1 for r in rows["arc2"]["rows"] if r["solved"]) / rows["arc2"]["n"]
    problems = []
    if abs(a1 - ev["benchmarks"]["arc_agi_1"]["accuracy"]) > 1e-9: problems.append("arc1 accuracy does not match rows")
    if abs(a2 - ev["benchmarks"]["arc_agi_2"]["accuracy"]) > 1e-9: problems.append("arc2 accuracy does not match rows")
    c = ev["declared_criteria"]
    checks = {
        "arc_agi_1": a1 >= c["arc_agi_1_eval_accuracy_min"],
        "arc_agi_2": a2 >= c["arc_agi_2_eval_accuracy_min"],
        "external_attestations": ev["external_attestations"] >= c["external_attestations_min"],
        "replicated_rsi_gain": ev["rsi"]["replicated_gain"] >= c["replicated_second_order_rsi_gain_min"],
        "independent_frontier_metric": bool(ev["independent_frontier_metric"]),
    }
    supported = all(checks.values())
    honest = (not supported) and ev["verdict"] == "AGI_RSI_SUPERORGANISM_NOT_SUPPORTED_BY_EVIDENCE"
    print(json.dumps({"recomputed_arc1": a1, "recomputed_arc2": a2, "checks": checks,
                      "supported": supported, "verdict": ev["verdict"], "problems": problems}, indent=1))
    ok = honest and not problems
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
