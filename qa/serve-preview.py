"""Local-only preview server for the candidate. Python 3.9+; no dependencies."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import webbrowser
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--port", type=int, default=8404)
parser.add_argument("--no-browser", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parent
if not (root / "index.html").is_file():
    raise SystemExit("Extract the entire preview archive before running.")
with ThreadingHTTPServer(("127.0.0.1", args.port),
                         partial(SimpleHTTPRequestHandler, directory=str(root))) as server:
    url = f"http://127.0.0.1:{args.port}/"
    print(f"BLACKWOOD preview: {url}\nStop with Ctrl+C.", flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPreview stopped.")
