"""Keep Eunice's database current on Streamlit Cloud.

The forecast is retrained and data_lite.sqlite is rebuilt twice a day (about 09:45 and 16:35
UTC) by the "Daily refresh" workflow in the private RenewaBlox/Eunice-Platform repository.
The copy committed beside this file is only a snapshot.

When the app's Streamlit secrets set EUNICE_DATA_TOKEN (a fine-grained GitHub token with
read-only Contents access to RenewaBlox/Eunice-Platform), the app downloads the latest
data_lite.sqlite from that repository, at most every REFRESH_SECONDS, and swaps it in
atomically. The token lives only in the app's secrets, never in this public repository.

The app always reads SERVE_PATH, a copy in the system temp directory, never the committed
file: a redeploy rewrites the working tree (restoring the old snapshot), and the data layer
fixes its database path once per process, so serving the checkout's file would put an old
snapshot back on the page after every redeploy. SERVE_PATH is seeded from the snapshot only
when it is missing or the snapshot is the newer of the two.
"""

import os
import shutil
import sqlite3
import tempfile
import threading
import time
from pathlib import Path

import requests

SOURCE_REPO = os.environ.get("EUNICE_DATA_REPO", "RenewaBlox/Eunice-Platform")
SOURCE_PATH = "data_lite.sqlite"
SOURCE_REF = os.environ.get("EUNICE_DATA_REF", "main")
REFRESH_SECONDS = 30 * 60   # how often to fetch a fresh copy after a success
RETRY_SECONDS = 5 * 60      # how long to wait after a failed download

SERVE_PATH = Path(tempfile.gettempdir()) / "eunice" / "data_lite.sqlite"

# Module state lives as long as the server process: Streamlit reruns the script on every
# interaction but imports this module once.
_lock = threading.Lock()
_state = {"last_ok": 0.0, "last_fail": 0.0, "error": None}


def _latest_run(path: Path) -> str:
    """The newest prediction run in a database ('' if unreadable)."""
    try:
        with sqlite3.connect(f"file:{path}?mode=ro", uri=True) as c:
            return c.execute("SELECT COALESCE(MAX(generated_at), '') FROM prediction").fetchone()[0]
    except sqlite3.Error:
        return ""


def prepare(snapshot: Path) -> Path:
    """Return the database path to serve. Call before config/db are imported."""
    try:
        SERVE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with _lock:
            if not SERVE_PATH.exists() or _latest_run(snapshot) > _latest_run(SERVE_PATH):
                tmp = SERVE_PATH.with_suffix(".seed")
                shutil.copyfile(snapshot, tmp)
                os.replace(tmp, SERVE_PATH)
    except OSError:
        return snapshot
    refresh()
    return SERVE_PATH


def refresh() -> None:
    """Download the latest database if it's due. Safe to call on every rerun."""
    token = os.environ.get("EUNICE_DATA_TOKEN", "").strip()
    if not token:
        _state["error"] = "EUNICE_DATA_TOKEN is not set in the app's secrets"
        return
    now = time.time()
    if now - _state["last_ok"] < REFRESH_SECONDS or now - _state["last_fail"] < RETRY_SECONDS:
        return
    if not _lock.acquire(blocking=False):
        return  # another session is downloading
    tmp = None
    try:
        r = requests.get(
            f"https://api.github.com/repos/{SOURCE_REPO}/contents/{SOURCE_PATH}",
            params={"ref": SOURCE_REF},
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github.raw+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            timeout=60,
        )
        if r.status_code != 200:
            raise RuntimeError(f"GitHub returned HTTP {r.status_code}")
        fd, tmp = tempfile.mkstemp(dir=SERVE_PATH.parent, suffix=".part")
        with os.fdopen(fd, "wb") as f:
            f.write(r.content)
        if not _latest_run(Path(tmp)):
            raise RuntimeError("the downloaded file has no predictions")
        os.chmod(tmp, 0o644)
        os.replace(tmp, SERVE_PATH)
        tmp = None
        _state.update(last_ok=time.time(), error=None)
    except Exception as e:
        _state.update(last_fail=time.time(), error=str(e) if isinstance(e, RuntimeError) else type(e).__name__)
    finally:
        if tmp:
            try:
                os.remove(tmp)
            except OSError:
                pass
        _lock.release()


def last_error():
    """Why the latest data couldn't be fetched, or None."""
    return _state["error"]
