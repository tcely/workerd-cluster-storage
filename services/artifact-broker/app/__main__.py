import os
import sys
import time
from urllib.request import urlopen

import uvicorn
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Artifact Broker Stub")
SECRET_MANAGER_URL = os.getenv(
    "SECRET_MANAGER_URL", "http://secret-manager:8080"
).rstrip(" /")
ARTIFACT_STORE_URL = os.getenv(
    "ARTIFACT_STORE_URL", "http://artifact-store:9000"
).rstrip(" /")


@app.get("/health")
def health():
    return {"status": "stub-ok"}


@app.post("/v1/grants/{operation}")
def request_grant(operation: str):
    if operation not in {"upload", "download", "removal"}:
        raise HTTPException(status_code=404, detail="Unknown grant operation")
    raise HTTPException(status_code=501, detail="Grant issuance is not implemented")


def wait_for(url: str):
    for _ in range(60):
        try:
            with urlopen(url, timeout=3):
                return
        except OSError:
            time.sleep(1)
    raise RuntimeError(f"Dependency did not become ready: {url}")


def initialize_service():
    # Compose runs this before starting the broker container.
    wait_for(f"{SECRET_MANAGER_URL}/health")
    wait_for(f"{ARTIFACT_STORE_URL}/health")
    print("Broker stub dependencies are ready.")


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "serve"
    if command == "serve":
        listen_addr = os.getenv("LISTEN_ADDR", "0.0.0.0:8081")
        host, port = listen_addr.rsplit(":", 1)
        uvicorn.run(app, host=host, port=int(port))
    elif command == "initialize":
        initialize_service()
    else:
        raise SystemExit(f"Unknown command: {command}")
