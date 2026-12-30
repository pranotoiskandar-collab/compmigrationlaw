#!/usr/bin/env python3
"""Sign IMR certificates as Open Badges 3.0 credentials (run by hand, never in the Netlify build).

    python3 tools/certificates/issue.py --key /path/to/PRIVATE-imr-badge-signing-key.pem
    python3 tools/certificates/issue.py --key ... --reissue C1-001-7K4Q     sign one again
    python3 tools/certificates/issue.py --key ... --reissue-all             e.g. after a new key
    python3 tools/certificates/issue.py --key ... --public-key-only        write the public key file only

What it does, for every row of records/certificates/certificates.csv that has no
signed file yet:
  1. builds the credential (who, what, when, hours, skills, who issued it);
  2. signs it with IMR's private key (RS256, the algorithm Open Badges 3.0 requires
     every verifier to support) as a VC-JWT;
  3. writes records/certificates/issued/<ID>.json (readable) and <ID>.jwt (signed).

The private key stays outside the repository (project files, certificates-signing-key/).
Withdrawing a certificate needs no new signature: set status to "withdrawn" in the CSV
and the check page says so at the next site build.
"""
import argparse
import base64
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import certcommon as C  # noqa: E402


def b64u(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def load_key(path):
    from cryptography.hazmat.primitives import serialization
    return serialization.load_pem_private_key(Path(path).read_bytes(), password=None)


def public_jwk(key):
    nums = key.public_key().public_numbers()
    n = nums.n.to_bytes((nums.n.bit_length() + 7) // 8, "big")
    e = nums.e.to_bytes((nums.e.bit_length() + 7) // 8, "big")
    return {"kty": "RSA", "alg": "RS256", "use": "sig", "kid": C.KEY_ID, "n": b64u(n), "e": b64u(e)}


def sign_jwt(key, payload, jwk):
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding
    header = {"alg": "RS256", "typ": "JWT", "kid": C.KEY_ID,
              "jwk": {k: jwk[k] for k in ("kty", "n", "e")}}
    signing_input = f"{b64u(json.dumps(header, separators=(',', ':')).encode())}." \
                    f"{b64u(json.dumps(payload, separators=(',', ':'), ensure_ascii=False).encode())}"
    sig = key.sign(signing_input.encode(), padding.PKCS1v15(), hashes.SHA256())
    return f"{signing_input}.{b64u(sig)}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key", required=True, help="path to IMR's private signing key (PEM)")
    ap.add_argument("--reissue", nargs="*", default=[], help="certificate IDs to sign again")
    ap.add_argument("--reissue-all", action="store_true")
    ap.add_argument("--public-key-only", action="store_true")
    a = ap.parse_args()

    key = load_key(a.key)
    jwk = public_jwk(key)
    C.PUBLIC_KEY.write_text(json.dumps(jwk, indent=2) + "\n", encoding="utf-8")
    if a.public_key_only:
        print(f"wrote {C.PUBLIC_KEY.relative_to(C.ROOT)}")
        return
    C.ISSUED.mkdir(parents=True, exist_ok=True)
    done = 0
    for row in C.rows():
        cid = row["id"]
        jwt_path = C.ISSUED / f"{cid}.jwt"
        if jwt_path.exists() and not (a.reissue_all or cid in a.reissue):
            continue
        cred = C.credential(row)
        payload = dict(cred)
        # Registered JWT claims, as the VC-JWT format asks (they repeat what the credential says).
        payload.update({"iss": C.ISSUER_ID, "jti": cred["id"], "sub": C.subject_id(row),
                        "nbf": C.unix(row["issued"])})
        (C.ISSUED / f"{cid}.json").write_text(json.dumps(cred, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        jwt_path.write_text(sign_jwt(key, payload, jwk) + "\n", encoding="utf-8")
        done += 1
        print(f"signed {cid} ({row['name']})")
    print(f"{done} certificate(s) signed; public key in {C.PUBLIC_KEY.relative_to(C.ROOT)}")


if __name__ == "__main__":
    main()
