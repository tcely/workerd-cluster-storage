import hmac
import os
from pathlib import Path
import secrets
import sys
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

import uvicorn
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(title="Secret Manager Stub")
DATA_DIR = Path(os.getenv("DATA_DIR", "/var/lib/secret-manager"))
BOOTSTRAP_FILE = Path("/run/secrets/manager_bootstrap")
BASE_URL = os.getenv("SECRET_MANAGER_URL", "http://secret-manager:8080").rstrip(" /")


@app.get("/health")
def health():
    return {"status": "stub-ok"}


@app.post("/v1/admin/initialize")
def initialize(x_bootstrap_secret: str = Header(default="")):
    try:
        expected = BOOTSTRAP_FILE.read_text().strip()
    except OSError:
        raise HTTPException(status_code=503, detail="Bootstrap secret unavailable")

    if not expected or not hmac.compare_digest(x_bootstrap_secret, expected):
        raise HTTPException(status_code=403, detail="Invalid bootstrap secret")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "initialized").touch()
    return {"status": "initialized"}


@app.post("/v1/identities/register")
def register_identity():
    raise HTTPException(status_code=501, detail="Identity registration is a stub")


@app.post("/v1/credentials/exchange")
def exchange_credentials():
    raise HTTPException(status_code=501, detail="Credential exchange is a stub")


def request(url: str, method: str = "GET", headers: dict | None = None):
    req = Request(url, method=method, headers=headers or {})
    with urlopen(req, timeout=3) as response:
        return response.read()


def initialize_service():
    bootstrap = BOOTSTRAP_FILE.read_text().strip()
    if not bootstrap:
        raise RuntimeError("Bootstrap secret file is empty")

    for _ in range(60):
        try:
            request(f"{BASE_URL}/health")
            request(
                f"{BASE_URL}/v1/admin/initialize",
                method="POST",
                headers={"X-Bootstrap-Secret": bootstrap},
            )
            print("Secret manager initialization completed.")
            return
        except (OSError, URLError):
            time.sleep(1)

    raise RuntimeError("Secret manager did not become ready")


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "serve"
    if command == "serve":
        uvicorn.run(app, host="0.0.0.0", port=8080)
    elif command == "initialize":
        initialize_service()
    else:
        raise SystemExit(f"Unknown command: {command}")
