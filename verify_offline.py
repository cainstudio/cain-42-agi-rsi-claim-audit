#!/usr/bin/env python3
import base64, hashlib, json, sys
from pathlib import Path
from cryptography.hazmat.primitives import serialization
H=Path(__file__).resolve().parent
def main():
    fails=[]
    man=json.loads((H/"MANIFEST.json").read_text())
    for f,h in man["files"].items():
        if not (H/f).exists(): fails.append("missing "+f)
        elif hashlib.sha256((H/f).read_bytes()).hexdigest()!=h: fails.append("hash "+f)
    root=hashlib.sha256(json.dumps(man["files"],sort_keys=True,separators=(",",":")).encode()).hexdigest()
    if (H/"MERKLE_ROOT.txt").read_text().strip()!=root: fails.append("merkle")
    pub=serialization.load_pem_public_key((H/"NAME_CLAIM_PUBKEY.pem").read_bytes())
    sig=json.loads((H/"SIGNATURE.json").read_text())
    try: pub.verify(base64.b64decode(sig["signature_b64"]),root.encode())
    except Exception: fails.append("signature")
    ev=json.loads((H/"EVIDENCE.json").read_text())
    rows=json.loads((H/"ARC_ROWS.json").read_text())
    a1=sum(1 for r in rows["arc1"]["rows"] if r["solved"])/rows["arc1"]["n"]
    a2=sum(1 for r in rows["arc2"]["rows"] if r["solved"])/rows["arc2"]["n"]
    if abs(a1-ev["benchmarks"]["arc_agi_1"]["accuracy"])>1e-9: fails.append("arc1 mismatch")
    if abs(a2-ev["benchmarks"]["arc_agi_2"]["accuracy"])>1e-9: fails.append("arc2 mismatch")
    if ev["verdict"]!="AGI_RSI_SUPERORGANISM_NOT_SUPPORTED_BY_EVIDENCE": fails.append("verdict")
    if ev["external_attestations"]!=0: fails.append("attestations")
    fw=json.loads((H/"FALSEWORK.json").read_text())
    if fw["grade"]!="REAL": fails.append("falsework")
    mut=(H/"WITNESS_MUTANT.txt").read_text()
    if "FAIL" not in mut: fails.append("mutant witness did not fail")
    print(json.dumps({"arc_agi_1":a1,"arc_agi_2":a2,"verdict":ev["verdict"],"falsework":fw["grade"],"fails":fails},indent=1))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1
if __name__=="__main__": sys.exit(main())
