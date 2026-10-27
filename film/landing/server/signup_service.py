#!/usr/bin/env python3
"""movie.lumavita.org landing backend — email signups + a simple visit beacon.

Stdlib only. Binds 127.0.0.1; nginx reverse-proxies /api/ to it. No secret is
ever sent to the browser. Behind Cloudflare, the real client IP arrives as
CF-Connecting-IP (stored only as a salted hash, for de-dup / rough uniques).

Endpoints:
  POST /api/signup   {email, hp?}  -> validate, dedupe, append. hp = honeypot.
  GET  /api/hit                    -> record a visit (referer + UA + ip-hash)
  GET  /api/stats?key=<KEY>        -> counts (guarded by MOVIE_STATS_KEY)

Env: MOVIE_DATA_DIR (default /var/lib/movie-landing), MOVIE_PORT (8790),
     MOVIE_STATS_KEY (required for /api/stats), MOVIE_SALT (ip-hash salt).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

DATA_DIR = os.environ.get("MOVIE_DATA_DIR", "/var/lib/movie-landing")
PORT = int(os.environ.get("MOVIE_PORT", "8790"))
STATS_KEY = os.environ.get("MOVIE_STATS_KEY", "")
SALT = os.environ.get("MOVIE_SALT", "movie-lumavita")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

SIGNUPS = os.path.join(DATA_DIR, "signups.jsonl")
VISITS = os.path.join(DATA_DIR, "visits.log")
os.makedirs(DATA_DIR, exist_ok=True)


def ip_hash(headers) -> str:
    ip = (headers.get("CF-Connecting-IP")
          or (headers.get("X-Forwarded-For", "").split(",")[0].strip())
          or "?")
    return hashlib.sha256((SALT + ip).encode()).hexdigest()[:12]


def existing_emails() -> set[str]:
    out: set[str] = set()
    if os.path.exists(SIGNUPS):
        with open(SIGNUPS, encoding="utf-8") as f:
            for line in f:
                try:
                    out.add((json.loads(line).get("email") or "").lower())
                except Exception:
                    pass
    return out


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # quiet
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    # -- visit beacon ------------------------------------------------------
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/hit":
            ref = (self.headers.get("Referer", "") or "")[:300].replace("\t", " ")
            ua = (self.headers.get("User-Agent", "") or "")[:200].replace("\t", " ")
            try:
                with open(VISITS, "a", encoding="utf-8") as f:
                    f.write(f"{int(time.time())}\t{ip_hash(self.headers)}\t{ref}\t{ua}\n")
            except OSError:
                pass
            self._json({"ok": True})
        elif u.path == "/api/stats":
            q = parse_qs(u.query)
            if not STATS_KEY or q.get("key", [""])[0] != STATS_KEY:
                self._json({"error": "forbidden"}, 403)
                return
            self._json(self._stats())
        else:
            self._json({"error": "not found"}, 404)

    # -- signup ------------------------------------------------------------
    def do_POST(self):
        if urlparse(self.path).path != "/api/signup":
            self._json({"error": "not found"}, 404)
            return
        try:
            n = int(self.headers.get("Content-Length", "0") or 0)
            if n > 2000:
                self._json({"error": "too_large"}, 413)
                return
            data = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            self._json({"error": "bad_request"}, 400)
            return
        if (data.get("hp") or "").strip():        # honeypot filled => bot; pretend success
            self._json({"ok": True, "dup": False})
            return
        email = (data.get("email") or "").strip().lower()
        if not EMAIL_RE.match(email) or len(email) > 120:
            self._json({"error": "invalid_email"}, 400)
            return
        if email in existing_emails():
            self._json({"ok": True, "dup": True})
            return
        note = (data.get("note") or "").strip().replace("\r", " ").replace("\n", " ")[:500]
        rec = {"ts": int(time.time()), "ip": ip_hash(self.headers), "email": email, "note": note}
        try:
            with open(SIGNUPS, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        except OSError:
            self._json({"error": "storage"}, 500)
            return
        self._json({"ok": True, "dup": False})

    # -- stats -------------------------------------------------------------
    def _stats(self) -> dict:
        now = int(time.time())
        signups = 0
        recent: list[dict] = []
        if os.path.exists(SIGNUPS):
            lines = open(SIGNUPS, encoding="utf-8").read().splitlines()
            signups = len(lines)
            for line in lines[-25:]:
                try:
                    r = json.loads(line)
                    recent.append({"ts": r.get("ts"), "email": r.get("email", ""), "note": r.get("note", "")})
                except Exception:
                    pass
            recent.reverse()
        hits = 0
        uniq: set[str] = set()
        h24 = h7d = 0
        refs: dict[str, int] = {}
        if os.path.exists(VISITS):
            with open(VISITS, encoding="utf-8") as f:
                for line in f:
                    p = line.rstrip("\n").split("\t")
                    if len(p) < 2:
                        continue
                    hits += 1
                    uniq.add(p[1])
                    try:
                        ts = int(p[0])
                        if now - ts <= 86400:
                            h24 += 1
                        if now - ts <= 604800:
                            h7d += 1
                    except ValueError:
                        pass
                    ref = (p[2] if len(p) > 2 else "") or "(direct)"
                    refs[ref] = refs.get(ref, 0) + 1
        top = sorted(refs.items(), key=lambda kv: -kv[1])[:8]
        return {
            "signups": signups,
            "hits": hits,
            "unique_visitors": len(uniq),
            "hits_24h": h24,
            "hits_7d": h7d,
            "top_referrers": top,
            "recent_signups": recent,
        }


def main() -> int:
    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"movie-landing backend on 127.0.0.1:{PORT}  data={DATA_DIR}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
