#!/usr/bin/env python3
"""Local server for Brownian Mouse.

Serves the app and proxies Yahoo Finance chart data, which the browser cannot
fetch directly because Yahoo sends no CORS headers.

    python3 server.py          # then open http://127.0.0.1:8765
    python3 server.py 9000     # another port

No dependencies beyond the Python standard library. Listens on localhost only.
Yahoo's chart endpoint is unofficial: fine for personal use, but it can change
or rate-limit without notice.
"""
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/"
SYMBOL = re.compile(r"^[A-Za-z0-9^.\-=]{1,15}$")
RANGES = {"5d", "1mo", "6mo", "1y", "5y", "10y", "max"}
INTERVALS = {"1m", "5m", "1h", "1d", "1wk", "1mo"}
CACHE_TTL = 600  # seconds
_cache = {}


def ssl_context():
    """Verified TLS context. Python from python.org on macOS ships without CA
    certificates, so fall back to the system bundle (or certifi) when empty."""
    ctx = ssl.create_default_context()
    if ctx.cert_store_stats()["x509_ca"]:
        return ctx
    for path in ("/etc/ssl/cert.pem", "/opt/homebrew/etc/openssl@3/cert.pem", "/usr/local/etc/openssl@3/cert.pem"):
        if os.path.exists(path):
            ctx.load_verify_locations(path)
            return ctx
    try:
        import certifi
        ctx.load_verify_locations(certifi.where())
    except ImportError:
        pass
    return ctx


SSL = ssl_context()


def fetch_chart(symbol, rng, interval):
    """Download one series from Yahoo and reduce it to {t, close, volume} rows."""
    query = urllib.parse.urlencode({"range": rng, "interval": interval, "includePrePost": "false"})
    url = YAHOO + urllib.parse.quote(symbol) + "?" + query
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15, context=SSL) as r:
            raw = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e)["chart"]["error"]["description"]
        except Exception:
            msg = f"Yahoo answered HTTP {e.code}"
        return (404 if e.code == 404 else 502), {"error": msg}
    except Exception as e:  # network down, timeout, bad JSON
        return 502, {"error": f"cannot reach Yahoo ({e})"}

    chart = raw.get("chart") or {}
    result = chart.get("result")
    if not result:
        err = (chart.get("error") or {}).get("description") or f"no data for {symbol}"
        return 404, {"error": err}
    r0 = result[0]
    ind = r0.get("indicators") or {}
    quote = (ind.get("quote") or [{}])[0]
    closes = quote.get("close") or []
    adj = (ind.get("adjclose") or [{}])[0].get("adjclose")  # split/dividend adjusted, daily and up
    if adj and len(adj) == len(closes):
        closes = adj
    vols = quote.get("volume") or [0] * len(closes)
    rows = [{"t": t, "close": c, "volume": v or 0}
            for t, c, v in zip(r0.get("timestamp") or [], closes, vols) if c is not None]
    if not rows:
        return 404, {"error": f"{symbol}: empty series for this period"}
    meta = r0.get("meta") or {}
    return 200, {"symbol": meta.get("symbol", symbol),
                 "name": meta.get("longName") or meta.get("shortName") or symbol,
                 "currency": meta.get("currency", ""), "rows": rows}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        url = urllib.parse.urlsplit(self.path)
        if url.path == "/api/ping":
            return self.send_json(200, {"ok": True})
        if url.path == "/api/chart":
            return self.chart(urllib.parse.parse_qs(url.query))
        return super().do_GET()

    def chart(self, q):
        symbol = q.get("symbol", [""])[0].strip().upper()
        rng = q.get("range", ["1y"])[0]
        interval = q.get("interval", ["1d"])[0]
        if not SYMBOL.match(symbol) or rng not in RANGES or interval not in INTERVALS:
            return self.send_json(400, {"error": "invalid symbol, range or interval"})
        key = (symbol, rng, interval)
        hit = _cache.get(key)
        if hit and time.time() - hit[0] < CACHE_TTL:
            return self.send_json(200, hit[1])
        status, body = fetch_chart(symbol, rng, interval)
        if status == 200:
            _cache[key] = (time.time(), body)
        self.send_json(status, body)

    def send_json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # only log API calls and errors
        if "/api/" in self.path or (args and str(args[1])[:1] in "45"):
            super().log_message(fmt, *args)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Brownian Mouse: http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
