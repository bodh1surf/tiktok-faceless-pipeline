#!/usr/bin/env python3
"""Send finished videos to your TikTok inbox as DRAFTS (Content Posting API, video.upload).

Nothing is ever published by this script. Each video lands in TikTok's inbox
notifications; you open it in the app, add the sound, paste the caption and post.

Standard library only (no pip installs). Run on the owner's PC.

  python tiktok_drafts.py login                 # one time: opens browser, you approve
  python tiktok_drafts.py upload VIDEO.mp4 ...  # send one or more videos to drafts
  python tiktok_drafts.py status PUBLISH_ID     # check an upload's status
  python tiktok_drafts.py whoami                # check the saved login works

Secrets: copy .env.example to .env (same folder) and fill in CLIENT_KEY / CLIENT_SECRET
from developers.tiktok.com. .env and .secrets/ are git-ignored; never commit or paste them.
"""
import base64
import csv
import datetime as dt
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import math
import os
import secrets
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENV_FILE = HERE / ".env"
TOKEN_FILE = HERE / ".secrets" / "token.json"
LOG_FILE = HERE.parent / "draft-uploads-log.csv"  # no secrets, safe to commit

AUTH_URL = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"
INIT_URL = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"
STATUS_URL = "https://open.tiktokapis.com/v2/post/publish/status/fetch/"
USER_URL = "https://open.tiktokapis.com/v2/user/info/?fields=open_id,display_name"

SCOPES = "user.info.basic,video.upload"
PORT = 3455
REDIRECT_URI = f"http://localhost:{PORT}/callback/"

MB = 1024 * 1024
MIN_CHUNK, MAX_CHUNK, CHUNK = 5 * MB, 64 * MB, 10 * MB


# ---------- config / token storage ----------
def load_env():
    cfg = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET"):
        cfg[k] = os.environ.get(k, cfg.get(k, ""))
    import re
    valid = lambda v: bool(re.fullmatch(r"[A-Za-z0-9_\-]{8,96}", v or ""))
    if not valid(cfg["TIKTOK_CLIENT_KEY"]) or not valid(cfg["TIKTOK_CLIENT_SECRET"]):
        if cfg["TIKTOK_CLIENT_KEY"] or cfg["TIKTOK_CLIENT_SECRET"]:
            print("Saved key/secret look garbled (stray characters from pasting) - please paste them again.")
        if not sys.stdin.isatty():
            sys.exit(f"Missing TIKTOK_CLIENT_KEY / TIKTOK_CLIENT_SECRET in {ENV_FILE}.")
        import getpass
        print("First run: paste your app's keys (developers.tiktok.com > your app > Sandbox > Credentials).")
        def clip():
            try:
                import tkinter
                r = tkinter.Tk(); r.withdraw(); v = r.clipboard_get(); r.destroy(); return v.strip()
            except Exception:
                return ""
        print("Tip: just COPY each value in Chrome, then press Enter here (no need to paste).")
        k = input("Copy the Client key, then press Enter: ").strip()
        cfg["TIKTOK_CLIENT_KEY"] = k if valid(k) else clip()
        print("  got key ending ..." + cfg["TIKTOK_CLIENT_KEY"][-4:] if cfg["TIKTOK_CLIENT_KEY"] else "  (nothing copied)")
        sec = getpass.getpass("Now copy the Client secret, then just press Enter (do not paste): ").strip()
        cfg["TIKTOK_CLIENT_SECRET"] = sec if valid(sec) else clip()
        if cfg["TIKTOK_CLIENT_SECRET"] == cfg["TIKTOK_CLIENT_KEY"]:
            sys.exit("Secret is the same as the key - copy the Client secret (eye icon) and run again.")
        if not valid(cfg["TIKTOK_CLIENT_KEY"]) or not valid(cfg["TIKTOK_CLIENT_SECRET"]):
            sys.exit("That key or secret has stray characters (letters/numbers only). Close this window and try again, "
                     "pasting with right-click instead of Ctrl+V.")
        ENV_FILE.write_text(f"TIKTOK_CLIENT_KEY={cfg['TIKTOK_CLIENT_KEY']}\n"
                            f"TIKTOK_CLIENT_SECRET={cfg['TIKTOK_CLIENT_SECRET']}\n", encoding="utf-8")
        print(f"Saved to {ENV_FILE} (private, git-ignored).")
    return cfg


def save_token(tok):
    now = time.time()
    tok["access_expires_at"] = now + int(tok.get("expires_in", 0)) - 300
    tok["refresh_expires_at"] = now + int(tok.get("refresh_expires_in", 0))
    TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    TOKEN_FILE.write_text(json.dumps(tok, indent=2), encoding="utf-8")


def load_token():
    if not TOKEN_FILE.exists():
        sys.exit("Not logged in. Run: python tiktok_drafts.py login")
    return json.loads(TOKEN_FILE.read_text(encoding="utf-8"))


# ---------- HTTP helpers ----------
def http(method, url, data=None, headers=None, raw=False):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            body = r.read()
            return r.status, (body if raw else json.loads(body or b"{}"))
    except urllib.error.HTTPError as e:
        body = e.read()
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body.decode("utf-8", "replace")}


def token_request(fields):
    data = urllib.parse.urlencode(fields).encode()
    code, js = http("POST", TOKEN_URL, data, {"Content-Type": "application/x-www-form-urlencoded"})
    if code != 200 or "access_token" not in js:
        sys.exit(f"Token request failed ({code}): {js}")
    return js


def access_token():
    cfg, tok = load_env(), load_token()
    if time.time() < tok.get("access_expires_at", 0):
        return tok["access_token"]
    if time.time() > tok.get("refresh_expires_at", 0):
        sys.exit("Login expired (yearly). Run: python tiktok_drafts.py login")
    new = token_request({
        "client_key": cfg["TIKTOK_CLIENT_KEY"], "client_secret": cfg["TIKTOK_CLIENT_SECRET"],
        "grant_type": "refresh_token", "refresh_token": tok["refresh_token"],
    })
    save_token(new)
    return new["access_token"]


def api_json(url, payload=None):
    headers = {"Authorization": f"Bearer {access_token()}", "Content-Type": "application/json; charset=UTF-8"}
    data = json.dumps(payload).encode() if payload is not None else None
    return http("POST" if data else "GET", url, data, headers)


# ---------- login (OAuth with PKCE, desktop) ----------
def cmd_login():
    cfg = load_env()
    verifier = secrets.token_urlsafe(64)[:96]
    state = secrets.token_urlsafe(16)
    # TikTok desktop docs: challenge = hex(SHA256(verifier)). Fallback flag for standard base64url.
    digest = hashlib.sha256(verifier.encode()).digest()
    if os.environ.get("TIKTOK_PKCE_B64"):
        challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    else:
        challenge = digest.hex()
    url = AUTH_URL + "?" + urllib.parse.urlencode({
        "client_key": cfg["TIKTOK_CLIENT_KEY"], "response_type": "code", "scope": SCOPES,
        "redirect_uri": REDIRECT_URI, "state": state,
        "code_challenge": challenge, "code_challenge_method": "S256",
    })
    result = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if not self.path.startswith("/callback"):
                self.send_response(404); self.end_headers(); return
            result.update({k: v[0] for k, v in q.items()})
            ok = "code" in result and result.get("state") == state
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            msg = "Logged in. You can close this tab." if ok else f"Login failed: {result.get('error_description') or result}"
            self.wfile.write(f"<h2>{msg}</h2>".encode())

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", PORT), Handler)
    t = threading.Thread(target=srv.handle_request, daemon=True)
    t.start()
    print("Opening TikTok login in your browser. If it doesn't open, paste this URL:\n" + url)
    webbrowser.open(url)
    t.join(timeout=600)
    srv.server_close()
    if result.get("state") != state or "code" not in result:
        sys.exit(f"Login failed: {result or 'timed out'}")
    tok = token_request({
        "client_key": cfg["TIKTOK_CLIENT_KEY"], "client_secret": cfg["TIKTOK_CLIENT_SECRET"],
        "code": urllib.parse.unquote(result["code"]), "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI, "code_verifier": verifier,
    })
    save_token(tok)
    print(f"Logged in. Scopes granted: {tok.get('scope')}")
    if "video.upload" not in tok.get("scope", ""):
        print("WARNING: video.upload was not granted; uploads will fail.")


def cmd_whoami():
    code, js = api_json(USER_URL)
    print(code, json.dumps(js.get("data", js), indent=2))


# ---------- upload to inbox (draft) ----------
def chunk_plan(size):
    """Per TikTok media transfer rules: <5MB or <=64MB -> one chunk; else 10MB chunks,
    last chunk absorbs the remainder (may be up to 128MB)."""
    if size <= MAX_CHUNK:
        return size, 1
    return CHUNK, size // CHUNK


def upload_one(path):
    path = Path(path)
    size = path.stat().st_size
    chunk_size, n = chunk_plan(size)
    code, js = api_json(INIT_URL, {"source_info": {
        "source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk_size, "total_chunk_count": n}})
    err = js.get("error", {})
    if code != 200 or err.get("code") not in (None, "ok"):
        raise RuntimeError(f"init failed ({code}): {err or js}")
    publish_id, upload_url = js["data"]["publish_id"], js["data"]["upload_url"]
    with open(path, "rb") as f:
        for i in range(n):
            start = i * chunk_size
            end = size - 1 if i == n - 1 else start + chunk_size - 1
            f.seek(start)
            body = f.read(end - start + 1)
            c, r = http("PUT", upload_url, body, {
                "Content-Type": "video/mp4", "Content-Length": str(len(body)),
                "Content-Range": f"bytes {start}-{end}/{size}"}, raw=True)
            if c not in (200, 201, 206):
                raise RuntimeError(f"chunk {i+1}/{n} failed ({c}): {r}")
            print(f"  chunk {i+1}/{n} sent")
    return publish_id


def fetch_status(publish_id):
    code, js = api_json(STATUS_URL, {"publish_id": publish_id})
    return js.get("data", {}).get("status") or f"{code} {js}"


def log_row(video, publish_id, status):
    new = not LOG_FILE.exists()
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["sent_at_utc", "video", "publish_id", "status"])
        w.writerow([dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), Path(video).name, publish_id, status])


def cmd_upload(paths):
    if not paths:
        sys.exit("Usage: python tiktok_drafts.py upload VIDEO.mp4 [more.mp4 ...]")
    if len(paths) > 5:
        print("Note: TikTok allows at most 5 pending drafts per 24h; extra uploads may be refused.")
    for p in paths:
        print(f"Sending {p} to TikTok drafts...")
        try:
            pid = upload_one(p)
        except Exception as e:
            print(f"  FAILED: {e}")
            log_row(p, "", f"FAILED: {e}"[:200])
            continue
        status = "PROCESSING_UPLOAD"
        for _ in range(30):
            time.sleep(4)
            status = fetch_status(pid)
            if status not in ("PROCESSING_UPLOAD", "PROCESSING_DOWNLOAD"):
                break
        print(f"  {status}  (publish_id {pid})")
        if status == "SEND_TO_USER_INBOX":
            print("  Done: open TikTok > Inbox notifications to add the sound and post.")
        log_row(p, pid, status)
        time.sleep(11)  # init limit: 6 requests/min


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("login", "upload", "status", "whoami"):
        print(__doc__); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "login":
        cmd_login()
    elif cmd == "whoami":
        cmd_whoami()
    elif cmd == "status":
        print(fetch_status(sys.argv[2]))
    else:
        cmd_upload(sys.argv[2:])


if __name__ == "__main__":
    main()
