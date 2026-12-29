# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python gambar.py detik out.jpg 21.0,22.5 [kolom] ['[[campos],[look],fov]'] | shot out.jpg S01-S07 [bagian .2,.8]"""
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
FILMID=__import__('os').environ.get('FILM','')
def buka(p,w,h,s=1):
  b=p.chromium.launch(channel="chrome",args=santai.ARG); g=b.new_page(); g.on("pageerror",lambda e:print("ERR",str(e)[:900],flush=True)); g.on("console",lambda m:print("KONSOL",m.text[:900],flush=True) if m.type=="error" and "favicon" not in m.text and "404" not in m.text else 0); g.goto(f"http://127.0.0.1:{server()}/film/alat.html?f={FILMID}&w={w}&h={h}&s={s}"); g.wait_for_function("window.siap",timeout=60000); return b,g
def lembar(g,out,L,K,w=300):
  u=g.evaluate("""([L,K,w])=>{K=Math.min(K,L.length);const h=w*16/9|0,o=document.createElement('canvas');o.width=K*w;o.height=Math.ceil(L.length/K)*h;const x=o.getContext('2d');L.forEach((t,i)=>{const c=F.bingkai(t);x.drawImage(c,(i%K)*w,(i/K|0)*h,w,h);x.fillStyle='#000';x.fillRect((i%K)*w,(i/K|0)*h,56,17);x.fillStyle='#0f0';x.font='14px Arial';x.fillText(t.toFixed(2),(i%K)*w+4,(i/K|0)*h+14)});return o.toDataURL('image/jpeg',.88)}""",[L,K,w]); Path(out).write_bytes(base64.b64decode(u.split(",")[1]))
if __name__=="__main__":
  # python gambar.py keluar.jpg shot|1.0,2.0 [kolom] [lebar]
  out,arg=sys.argv[1:3]; K=int(sys.argv[3]) if len(sys.argv)>3 else 6; w=int(sys.argv[4]) if len(sys.argv)>4 else 300
  with sync_playwright() as p:
    b,g=buka(p,720,1280); W=g.evaluate("({K:F.K,L:F.LAMA,W:F.WAKTU})"); (D/f'film/waktu-{FILMID}.json').write_text(json.dumps(W['W'])); print(json.dumps(W))
    if arg.startswith("shot"): B=W["K"]+[W["L"]]; q=[float(x) for x in arg[5:].split("/")] if ":" in arg else [.6]; L=[B[i]+(B[i+1]-B[i])*k for i in range(len(B)-1) for k in q]
    else: L=[float(x) for x in arg.split(",")]
    lembar(g,out,L,K,w); b.close()
