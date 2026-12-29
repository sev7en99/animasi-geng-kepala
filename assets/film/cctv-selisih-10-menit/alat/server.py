# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Server lokal buat pemutar web (mendukung lompat di audio)."""
import http.server,re,os
from pathlib import Path
class H(http.server.SimpleHTTPRequestHandler):
  extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript','.m4a':'audio/mp4','.vtt':'text/vtt'}
  def __init__(s,*a,**k): super().__init__(*a,directory=str(Path(__file__).resolve().parent.parent),**k)
  def log_message(*a): pass
  def end_headers(s): s.send_header("Accept-Ranges","bytes"); s.send_header("Cache-Control","no-cache"); super().end_headers()
  def do_GET(s):
    m=re.match(r"bytes=(\d+)-(\d*)$",s.headers.get("Range","")); p=Path(s.translate_path(s.path))
    if not m or not p.is_file(): return super().do_GET()
    n=p.stat().st_size; a=int(m[1]); b=min(int(m[2] or n-1),n-1)
    if a>=n: return s.send_error(416)
    s.send_response(206); s.send_header("Content-Type",s.guess_type(str(p))); s.send_header("Content-Range",f"bytes {a}-{b}/{n}"); s.send_header("Content-Length",str(b-a+1)); s.end_headers()
    with open(p,"rb") as f: 
      f.seek(a); k=b-a+1
      try:
        while k>0: d=f.read(min(65536,k)); s.wfile.write(d); k-=len(d)
      except OSError: pass
if __name__=="__main__": print("Pemutar: http://127.0.0.1:8790/  (tutup jendela ini kalau selesai)"); http.server.ThreadingHTTPServer(("127.0.0.1",int(os.environ.get("PORT",8790))),H).serve_forever()
