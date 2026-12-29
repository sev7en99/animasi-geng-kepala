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
def buka(p,w,h):
  b=p.chromium.launch(channel="chrome",args=santai.ARG); g=b.new_page(); g.on("pageerror",lambda e:print("ERR",str(e)[:900],flush=True)); g.on("console",lambda m:print("KONSOL",m.text[:900],flush=True) if m.type=="error" and "favicon" not in m.text and "404" not in m.text else 0); g.goto(f"http://127.0.0.1:{server()}/film/alat.html?w={w}&h={h}"); g.wait_for_function("window.siap",timeout=60000); return b,g
def lembar(g,out,L,K,kr=None):
  u=g.evaluate("""([L,K,kr])=>{const c=document.getElementById('c');K=Math.min(K,L.length);const w=K>5?330:K>4?400:K>3?480:K>2?660:960,h=w*9/16|0,o=document.createElement('canvas');o.width=K*w;o.height=Math.ceil(L.length/K)*h;const x=o.getContext('2d');L.forEach((t,i)=>{const s=F.render(t,{lihat:kr});x.drawImage(c,(i%K)*w,(i/K|0)*h,w,h);x.fillStyle='#000';x.fillRect((i%K)*w,(i/K|0)*h,92,17);x.fillStyle='#0f0';x.font='14px Arial';x.fillText(s.id+' '+t.toFixed(2),(i%K)*w+4,(i/K|0)*h+14)});return o.toDataURL('image/jpeg',.88)}""",[L,K,kr]); Path(out).write_bytes(base64.b64decode(u.split(",")[1]))
if __name__=="__main__":
  md,out,arg=sys.argv[1:4]; A=json.loads((D/"film.json").read_text(encoding="utf8"))
  if md=="detik": L=[float(x) for x in arg.split(",")]; K=int(sys.argv[4]) if len(sys.argv)>4 else 4
  else:
    B=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else ".2,.8").split(",")]; pil=arg.split("-"); L=[s["a"]+(s["b"]-s["a"])*k for s in A["shot"] if pil[0]<=s["id"]<=pil[-1] for k in B]; K=4
  with sync_playwright() as p:
    b,g=buka(p,960,540)
    try: lembar(g,out,L,K,json.loads(sys.argv[5]) if len(sys.argv)>5 else None)
    except Exception as e: sys.exit("GAGAL "+str(e)[:700])
    b.close()
