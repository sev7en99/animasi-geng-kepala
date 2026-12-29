# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python gambar.py lihat out.jpg 504,512,... [kolom] | detik out.jpg 21.0,... | shot out.jpg S01,S02 [bagian .2,.5,.85]"""
import sys,json,threading,http.server,functools,base64
import santai
from pathlib import Path
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent.parent
class H(http.server.SimpleHTTPRequestHandler):
  extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript'}
  def log_message(*a): pass
def server():
  s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=str(D))); s.request_queue_size=64; threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_port
def buka(p,w,h):
  b=p.chromium.launch(channel="chrome",args=santai.ARG); g=b.new_page(); g.on("pageerror",lambda e:print("ERR",str(e)[:600],flush=True)); g.on("console",lambda m:print("KONSOL",m.text[:600],flush=True) if m.type=="error" and "favicon" not in m.text and "404" not in m.text else 0); g.goto(f"http://127.0.0.1:{server()}/film/alat.html?w={w}&h={h}"); g.wait_for_function("window.siap",timeout=90000); return b,g
if __name__=="__main__":
  md,out,arg=sys.argv[1:4]; F=json.loads((D/"film.json").read_text(encoding="utf8"))
  if md=="lihat": L=[int(x) for x in arg.split(",")]
  elif md=="detik": L=[int(float(x)*24) for x in arg.split(",")]
  else:
    B=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else ".25,.8").split(",")]; pil=arg.split("-"); sh=[s for s in F["shot"] if (pil[0]<=s["id"]<=pil[-1])]; L=[int((s["a"]+(s["b"]-s["a"])*k)*24) for s in sh for k in B]
  K=int(sys.argv[4]) if md!="shot" and len(sys.argv)>4 else 4
  with sync_playwright() as p:
    b,g=buka(p,960,540); u=g.evaluate("""([L,K])=>{const c=document.getElementById('c'),w=K>3?500:K>2?660:960,h=w*9/16|0,o=document.createElement('canvas');K=Math.min(K,L.length);o.width=K*w;o.height=Math.ceil(L.length/K)*h;const x=o.getContext('2d');L.forEach((f,i)=>{const s=F.render(f);x.drawImage(c,(i%K)*w,(i/K|0)*h,w,h);x.fillStyle='#0f0';x.font='15px Arial';x.fillText(s.id+' f'+f+' '+(f/24).toFixed(2),(i%K)*w+5,(i/K|0)*h+16)});return o.toDataURL('image/jpeg',.88)}""",[L,K]); Path(out).write_bytes(base64.b64decode(u.split(",")[1])); b.close()
