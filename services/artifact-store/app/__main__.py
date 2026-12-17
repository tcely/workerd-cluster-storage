import os
from pathlib import Path
import sys
import time
from urllib.request import Request, urlopen

import uvicorn
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Artifact Store Stub")
DATA_DIR = Path(os.getenv("DATA_DIR", "/data"))
BASE_URL = os.getenv("ARTIFACT_STORE_URL", "http://artifact-store:9000").rstrip(" /")


@app.get("/health")
def health():
    return {"status": "stub-ok"}


@app.post("/v1/admin/initialize")
def initialize():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "initialized").touch()
    return {"status": "initialized"}


@app.put("/v1/artifacts/{artifact_id}")
def upload(artifact_id: str):
    raise HTTPException(status_code=501, detail="Grant-validated upload is not implemented")


@app.get("/v1/artifacts/{artifact_id}")
def download(artifact_id: str):
    raise HTTPException(status_code=501, detail="Grant-validated download is not implemented")


@app.delete("/v1/artifacts/{artifact_id}")
def remove(artifact_id: str):
    raise HTTPException(status_code=501, detail="Grant-validated removal is not implemented")


def request(url: str, method: str = "GET"):
    with urlopen(Request(url, method=method), timeout=3) as response:
        return response.read()


def initialize_service():
    for _ in range(60):
        try:
            request(f"{BASE_URL}/health")
            request(f"{BASE_URL}/v1/admin/initialize", method="POST")
            print("Artifact store initialization completed.")
            return
        except OSError:
            time.sleep(1)

    raise RuntimeError("Artifact store did not become ready")


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "serve"
    if command == "serve":
        uvicorn.run(app, host="0.0.0.0", port=9000)
    elif command == "initialize":
        initialize_service()
    else:
        raise SystemExit(f"Unknown command: {command}")
