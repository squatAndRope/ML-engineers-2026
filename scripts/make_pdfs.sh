#!/usr/bin/env bash
# Export every rendered slide deck in _site/ to pdf/<deck>.pdf with headless Chrome
# (reveal.js print mode). Run after `quarto render`, then commit pdf/ and publish.
#
#   quarto render && scripts/make_pdfs.sh && quarto publish gh-pages
#   scripts/make_pdfs.sh session15-ml-intro session16-linear-regression   # only these decks
set -euo pipefail
cd "$(dirname "$0")/.."

CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
PORT="${PORT:-8791}"
mkdir -p pdf
profile="$(mktemp -d)"

# Newer headless Chrome may draw no frames (no active display), and reveal.js waits for a
# frame before it lays out the pages. So this server adds a timer-based
# requestAnimationFrame to every deck it serves; the files in _site/ do not change.
python3 - "$PORT" >/dev/null 2>&1 <<'PY' &
import http.server, pathlib, sys
FIX = (b"<script>window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);"
       b"window.cancelAnimationFrame=clearTimeout;</script>")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory="_site")

    def do_GET(self):
        file = pathlib.Path(self.translate_path(self.path))
        if file.suffix != ".html" or not file.is_file():
            return super().do_GET()
        body = file.read_bytes().replace(b"<head>", b"<head>" + FIX, 1)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
PY
server=$!
trap 'kill $server 2>/dev/null; wait $server 2>/dev/null || true; rm -rf "$profile"' EXIT
sleep 1

if [ $# -gt 0 ]; then decks=("$@"); else decks=(_site/session*.html); fi
for html in "${decks[@]}"; do
  name="$(basename "$html" .html)"
  case "$name" in *" "*) continue ;; esac          # skip sync-conflict copies
  # headless Chrome sometimes prints before reveal.js has laid out the deck
  # (a blank one-page PDF), so retry until the PDF has more than one page
  pages=0
  for attempt in $(seq 1 12); do
    rm -rf "$profile"; mkdir -p "$profile"
    "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
      --user-data-dir="$profile" --virtual-time-budget=15000 \
      --run-all-compositor-stages-before-draw \
      --print-to-pdf="pdf/$name.pdf" \
      "http://127.0.0.1:$PORT/$name.html?print-pdf" >/dev/null 2>&1 || true
    pages=$(python3 -c "import re,sys; print(len(re.findall(rb'/Type\s*/Page[^s]', open(sys.argv[1],'rb').read())))" "pdf/$name.pdf" 2>/dev/null || echo 0)
    [ "$pages" -gt 1 ] && break
  done
  if [ "$pages" -gt 1 ]; then echo "pdf/$name.pdf  ($pages pages)"; else echo "FAILED: $name" >&2; exit 1; fi
done
