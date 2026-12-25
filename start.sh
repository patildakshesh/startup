#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
.venv/bin/python -m pip install -q -r requirements.txt
.venv/bin/python - <<'PY'
from pathlib import Path
import os,secrets
if not Path('.env').exists() and not os.getenv('SIGNING_SECRET'):
    with os.fdopen(os.open('.env', os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600),'w') as out:
        for line in Path('.env.example').read_text().splitlines():
            print(line + (secrets.token_hex(32) if line.endswith('=') else ''),file=out)
print("Sign in with ADMIN_TOKEN from your private .env file.")
PY
exec .venv/bin/python -m uvicorn services.api.app.main:app --host 127.0.0.1 --port 3000
