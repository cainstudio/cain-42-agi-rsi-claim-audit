#!/usr/bin/env python3
import base64, hashlib, json
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
H=Path(__file__).resolve().parent
files=["CLAIM.md","EVIDENCE.json","ARC_ROWS.json","check_claim.py","witness.py","FALSEWORK.json","WITNESS_MUTANT.txt","LOOP.json","README.md","EVIDENCE_FABRICATED.json"]
kp=Path("/root/.cain-name-keys/name_claim.pem"); kp.parent.mkdir(exist_ok=True)
if kp.exists(): key=serialization.load_pem_private_key(kp.read_bytes(),password=None)
else:
    key=Ed25519PrivateKey.generate()
    kp.write_bytes(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption())); kp.chmod(0o600)
(H/"NAME_CLAIM_PUBKEY.pem").write_bytes(key.public_key().public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo))
man={"schema":"cain42.name_claim.manifest.v1","claim":"CAIN-42 is an AGI-RSI superorganism.","files":{f:hashlib.sha256((H/f).read_bytes()).hexdigest() for f in files}}
(H/"MANIFEST.json").write_text(json.dumps(man,indent=1))
root=hashlib.sha256(json.dumps(man["files"],sort_keys=True,separators=(",",":")).encode()).hexdigest()
(H/"MERKLE_ROOT.txt").write_text(root+"\n")
(H/"SIGNATURE.json").write_text(json.dumps({"schema":"cain42.name_claim.signature.v1","algorithm":"ed25519","merkle_root":root,"signature_b64":base64.b64encode(key.sign(root.encode())).decode()},indent=1))
print(root)
