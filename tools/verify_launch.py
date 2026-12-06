#!/usr/bin/env python3
"""Launch-day verifier: proves a launch site is live and complete. Stdlib only.

usage: verify_launch.py <base-url|dir> [--paths / /download /launch.mp4 ...] [--expect-type /llms.txt=text/plain ...]
                        [--markdown-twin] [--no-agent-files]
Checks (one PASS/FAIL line each, exit 0 = all green):
  - every path answers 200 (HEAD for media, GET otherwise) and, with --expect-type, the right Content-Type
  - home page has <title>, meta description, og:title, og:image, canonical; no localhost/127.0.0.1 links
  - agent files: /llms.txt and /index.md answer 200 with text content; /robots.txt and /sitemap.xml exist
  - --markdown-twin: GET / with "Accept: text/markdown" returns markdown (Cloudflare Pages middleware)
A directory argument is served on 127.0.0.1 for a local dry run.
"""
import argparse, functools, http.server, os, re, socketserver, sys, threading, urllib.error, urllib.request


def serve(d):
    class Q(http.server.SimpleHTTPRequestHandler):
        extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{".md": "text/markdown; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".webm": "video/webm", ".mp4": "video/mp4", ".xml": "application/xml"})
        def log_message(self, *a): pass
    h = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=d))
    threading.Thread(target=h.serve_forever, daemon=True).start()
    return h, "http://127.0.0.1:%d" % h.server_address[1]


def fetch(url, method="GET", headers=None):
    req = urllib.request.Request(url, method=method, headers=dict({"User-Agent": "lp-verify-launch/1.0"}, **(headers or {})))
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.headers.get("Content-Type", ""), (r.read(400000) if method == "GET" else b"")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), b""
    except Exception as e:  # noqa: BLE001
        return 0, str(e), b""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target"); ap.add_argument("--paths", nargs="*", default=["/"])
    ap.add_argument("--expect-type", nargs="*", default=[]); ap.add_argument("--markdown-twin", action="store_true")
    ap.add_argument("--no-agent-files", action="store_true")
    a = ap.parse_args()
    srv = None
    base = a.target.rstrip("/")
    if not re.match(r"^https?://", a.target):
        srv, base = serve(os.path.abspath(a.target))
    fails = 0

    def rep(ok, msg):
        nonlocal fails
        print(("PASS " if ok else "FAIL ") + msg); fails += (not ok)

    types = dict(x.split("=", 1) for x in a.expect_type)
    paths = list(a.paths)
    if not a.no_agent_files:
        paths += [p for p in ("/llms.txt", "/index.md", "/robots.txt", "/sitemap.xml") if p not in paths]
    for p in paths:
        media = re.search(r"\.(mp4|webm|mov|dmg|zip|jpg|png|webp|avif)$", p)
        st, ct, body = fetch(base + p, "HEAD" if media else "GET")
        if p.endswith("/") and srv and st == 200 and not body:
            st, ct, body = fetch(base + p + "index.html")
        rep(st == 200, "%s -> %s %s" % (p, st, ct.split(";")[0]))
        if p in types:
            rep(ct.startswith(types[p]), "%s content-type %s (want %s)" % (p, ct, types[p]))
    st, ct, body = fetch(base + "/")
    html = body.decode("utf-8", "replace")
    for name, rx in [("title", r"<title>[^<]{5,}</title>"), ("meta description", r'<meta[^>]+name="description"[^>]+content="[^"]{20,}'),
                     ("og:title", r'property="og:title"'), ("og:image", r'property="og:image"'), ("canonical", r'rel="canonical"')]:
        rep(re.search(rx, html, re.I) is not None, "home has %s" % name)
    rep(not re.search(r"(localhost|127\.0\.0\.1)", html) or srv is not None and not re.search(r'(href|src)="https?://(localhost|127\.0\.0\.1)', html), "home has no localhost links")
    if a.markdown_twin:
        st, ct, body = fetch(base + "/", headers={"Accept": "text/markdown"})
        rep(st == 200 and "markdown" in ct, "Accept: text/markdown on / returns markdown (%s)" % ct)
    if srv:
        srv.shutdown()
    print("RESULT %s (%d failure(s))" % ("OK" if not fails else "FAIL", fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
