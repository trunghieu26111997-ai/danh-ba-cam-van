from __future__ import annotations

import base64
import io
import os
import runpy
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP_ROOT = ROOT / ".render_app"
MARKER = APP_ROOT / ".v22"
PAYLOAD_DIR = ROOT / "payload"
PARTS = ["part-00.txt","part-01.txt","part-02.txt","part-03.txt","part-04.txt","part-05.txt","part-06.txt","part-07.txt","part-08.txt","part-09.txt","part-10.txt","part-11.txt","part-12.txt"]


def extract_app() -> None:
    if MARKER.exists():
        return
    APP_ROOT.mkdir(parents=True, exist_ok=True)
    encoded = "".join((PAYLOAD_DIR / name).read_text(encoding="utf-8").strip() for name in PARTS)
    payload = base64.b64decode(encoded)
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        archive.extractall(APP_ROOT)
    MARKER.write_text("v22", encoding="utf-8")


if __name__ == "__main__":
    extract_app()
    os.chdir(APP_ROOT)
    runpy.run_path(str(APP_ROOT / "work" / "public_server.py"), run_name="__main__")
