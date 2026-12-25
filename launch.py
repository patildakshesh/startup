"""Local-only launcher for the Windows pilot."""

import os
import secrets
import socket
import threading
import time
import webbrowser
from pathlib import Path

import uvicorn

if not Path(".env").exists() and not os.getenv("SIGNING_SECRET"):
    with Path(".env").open("x", encoding="utf8") as output:
        for entry in Path(".env.example").read_text().splitlines():
            print(
                entry + (secrets.token_hex(32) if entry.endswith("=") else ""),
                file=output,
            )


def open_home():
    for _ in range(80):
        try:
            with socket.create_connection(("127.0.0.1", 3000), timeout=0.2):
                webbrowser.open("http://127.0.0.1:3000/")
                return
        except OSError:
            time.sleep(0.25)


if __name__ == "__main__":
    with socket.socket() as probe:
        if probe.connect_ex(("127.0.0.1", 3000)) == 0:
            raise SystemExit(
                "Port 3000 is in use. Stop the old server using Ctrl+C first."
            )
    threading.Thread(target=open_home, daemon=True).start()
    uvicorn.run("services.api.app.main:app", host="127.0.0.1", port=3000)
