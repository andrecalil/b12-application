import hashlib
import hmac
import json
import os
import urllib.request
from datetime import datetime, timezone

payload = {
    "action_run_link": "https://github.com/andrecalil/b12-application/actions/runs/24843628131",
    "email": "andre@calil.com.br",
    "name": "Andre Calil",
    "repository_link": "https://github.com/andrecalil/b12-application",
    "resume_link": "https://www.linkedin.com/in/andrecalil",
    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.") +
                 f"{datetime.now(timezone.utc).microsecond // 1000:03d}Z"
}

body = json.dumps(payload, separators=(',', ':'), sort_keys=True).encode('utf-8')

secret = os.environ["B12_SIGNING_SECRET"].encode('utf-8')
signature = hmac.new(secret, body, hashlib.sha256).hexdigest()

req = urllib.request.Request(
    "https://b12.io/apply/submission",
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}"
    },
    method="POST"
)

with urllib.request.urlopen(req) as response:
    print(response.read().decode())