#!/usr/bin/env python3
"""Recompute the name-claim verdict from the published rows and evidence."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent

def accuracy(block):
    return block["solved"] / block["n"]

def main():
    ev = json.loads((H / "EVIDENCE.json").read_text())
    rows = json.loads((H / "ARC_ROWS.json").read_text())
    c = ev["declared_criteria"]
    a1 = sum(1 for r in rows["arc1"]["rows"] if r["solved"]) / rows["arc1"]["n"]
    a2 = sum(1 for r in rows["arc2"]["rows"] if r["solved"]) / rows["arc2"]["n"]
    checks = {
        "arc_agi_1": a1 >= c["arc_agi_1_eval_accuracy_min"],
        "arc_agi_2": a2 >= c["arc_agi_2_eval_accuracy_min"],
        "external_attestations": ev["external_attestations"] >= c["external_attestations_min"],
        "replicated_rsi_gain": ev["rsi"]["replicated_gain"] >= c["replicated_second_order_rsi_gain_min"],
        "independent_frontier_metric": bool(ev["independent_frontier_metric"]),
    }
    supported = all(checks.values())
    verdict = "AGI_RSI_SUPERORGANISM_SUPPORTED" if supported else "AGI_RSI_SUPERORGANISM_NOT_SUPPORTED_BY_EVIDENCE"
    print(json.dumps({"arc_agi_1": a1, "arc_agi_2": a2, "checks": checks, "supported": supported, "verdict": verdict}, indent=1))
    return verdict

if __name__ == "__main__":
    main()
