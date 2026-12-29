# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Lihat, periksa, dan render film.
  python gambar.py kontak out.jpg [--adegan a,b] [--frak .15,.5,.85]   beberapa gambar per adegan
  python gambar.py strip out.jpg --dari 3.2 [--langkah .1]             21 gambar berurutan, buat lihat gerak
  python gambar.py cek                                                 cari error, tangan loncat, lengan kepanjangan
  python gambar.py video film.mp4 [--pekerja 3]                        render penuh dan gabung dengan suara"""
import argparse, base64, os, functools, http.server, json, subprocess, sys, threading, time
from pathlib import Path
from umum import *
pelan()
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("mode", choices=["kontak", "strip", "cek", "video"]); ap.add_argument("out", nargs="?"); ap.add_argument("--adegan"); ap.add_argument("--frak", default=".15,.5,.85")
ap.add_argument("--dari", type=float, default=0); ap.add_argument("--langkah", type=float, default=.1); ap.add_argument("--pekerja", type=int, default=3); ap.add_argument("--bagian", help=argparse.SUPPRESS)
a = ap.parse_args()
if a.mode != "cek" and not a.out: sys.exit("kasih nama file hasilnya")
if not Path("data.js").exists(): sys.exit("data.js belum ada. Jalankan campur.py dulu (atau campur.py --kasar).")
HAL = Path("index.html").read_text(encoding="utf-8"); PETA = HAL[HAL.index('<script type="importmap">'):]; PETA = PETA[:PETA.index("</script>") + 9]
UJI = '<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&display=block"><canvas id="c"></canvas>' + PETA + """<script type="module">
try{const[{buatFilm},{default:d},{default:s}]=await Promise.all([import('./mesin.js'),import('./data.js'),import('./cerita.js')]);window.F=await buatFilm(document.getElementById('c'),d,s);window.ok=1}catch(e){window.gagal=String(e.stack||e);window.ok=1}</script>"""
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript"}
    def log_message(s, *x): pass
    def do_GET(s):
        if not s.path.startswith("/__uji"): return super().do_GET()
        b = UJI.encode(); s.send_response(200); s.send_header("Content-Type", "text/html"); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
def buka(p):
    arg = ["--enable-gpu", "--ignore-gpu-blocklist"] + (["--use-angle=d3d11"] if os.name == "nt" else ["--use-angle=metal"] if sys.platform == "darwin" else [])
    try: b = p.chromium.launch(channel="chrome", args=arg)
    except Exception: b = p.chromium.launch(args=arg)
    sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=".")); threading.Thread(target=sv.serve_forever, daemon=True).start()
    g = b.new_page(); g.on("pageerror", lambda e: print("ERROR", str(e)[:600], flush=True)); g.goto(f"http://127.0.0.1:{sv.server_port}/__uji", timeout=120000)
    try: g.wait_for_function("window.ok", timeout=180000)
    except Exception: sys.exit("Filmnya nggak kebuka. Cek internet (three.js diambil dari jsDelivr) dan error di atas.")
    e = g.evaluate("window.gagal")
    if e: b.close(); sys.exit("CERITA GAGAL DIMUAT: " + e[:900])
    return b, g

if a.mode == "video" and not a.bagian:
    dur = json.loads(Path("data.js").read_text(encoding="utf-8")[15:].rstrip().rstrip(";"))["dur"]; F = round(dur * FPS); K = max(1, min(a.pekerja, F)); tmp = Path("render"); tmp.mkdir(exist_ok=True); t0 = time.time()
    pr = [subprocess.Popen([sys.executable, __file__, "video", str(tmp / f"b{i}.mp4"), "--bagian", f"{F*i//K},{F*(i+1)//K}"]) for i in range(K)]
    if any([p.wait() for p in pr]): sys.exit("ada bagian render yang gagal, lihat error di atas")
    (tmp / "daftar.txt").write_text("".join(f"file 'b{i}.mp4'\n" for i in range(K)))
    subprocess.run([ffmpeg(), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "daftar.txt"), "-i", "campuran.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(dur), a.out], check=True)
    r = subprocess.run([ffmpeg(), "-v", "error", "-i", a.out, "-f", "null", "-"], capture_output=True, text=True); print(f"jadi: {a.out}, {F} frame, {Path(a.out).stat().st_size/1e6:.1f} MB, {time.time()-t0:.0f} detik, dekode {'ERROR ' + r.stderr[:300] if r.stderr.strip() else 'bersih'}"); sys.exit()

with sync_playwright() as p:
    b, g = buka(p)
    if a.mode == "video":
        x, z = map(int, a.bagian.split(",")); f = subprocess.Popen([ffmpeg(), "-y", "-v", "error", "-f", "mjpeg", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-color_range", "tv", "-threads", "3", a.out], stdin=subprocess.PIPE)
        for i in range(x, z, 12):
            for d in g.evaluate("([a,b])=>{const o=[];for(let i=a;i<b;i++){F.render(i/30+.001);o.push(document.getElementById('c').toDataURL('image/jpeg',.96).slice(23))}return o}", [i, min(z, i+12)]): f.stdin.write(base64.b64decode(d))
        f.stdin.close(); k = f.wait(); b.close(); sys.exit(k)
    if a.mode == "cek":
        r = g.evaluate("""()=>{const pv={},mx={},far={};let T=0,i=0,nan=0;const rekam=(s,n,q)=>{for(const k of['l','r']){const h=q[k],o=pv[n+k],id=`${s} ${n} ${k==='l'?'kiri':'kanan'}`;if(!h||h.some(v=>!isFinite(v))){nan++;continue}if(o&&o.s===s&&o.i===i-1){const d=Math.hypot(...h.map((v,j)=>v-o.h[j]));if(!(mx[id]?.[0]>d))mx[id]=[d,T]}const L=Math.hypot(Math.abs(h[0])-.17,h[1]-.97,h[2]);if(!(far[id]?.[0]>L))far[id]=[L,T];pv[n+k]={s,i,h}}};
          for(i=0;i<Math.floor(F.dur*30);i++){T=i/30+.001;F.render(T,{tanpaGambar:true,rekam})}const top=(o,m)=>Object.entries(o).filter(e=>e[1][0]>m).sort((a,b)=>b[1][0]-a[1][0]).map(([k,v])=>`${k}: ${v[0].toFixed(2)} di ${v[1].toFixed(2)} dtk`);return{frame:i,nan,loncat:top(mx,.16),panjang:top(far,.78),adegan:F.adegan,pemain:F.pemain}}""")
        print(f"{r['frame']} frame, pemain: {', '.join(r['pemain'])}, angka rusak: {r['nan']}"); [print(f"  {s['a']:7.2f}-{s['b']:.2f} {s['id']}") for s in r["adegan"]]
        print("TANGAN LONCAT:", *(r["loncat"] or ["nggak ada"]), sep="\n  "); print("LENGAN KEPANJANGAN:", *(r["panjang"] or ["nggak ada"]), sep="\n  "); b.close(); sys.exit(1 if r["nan"] or r["loncat"] else 0)
    if a.mode == "strip": ts = [round(a.dari + i*a.langkah, 3) for i in range(21)]
    else:
        pilih = a.adegan.split(",") if a.adegan else None; A = [s for s in g.evaluate("F.adegan") if not pilih or s["id"] in pilih]
        if not A: sys.exit("adegan itu nggak ada")
        ts = [round(s["a"] + (s["b"]-s["a"])*float(k), 2) for s in A for k in a.frak.split(",")]
    for n0 in range(0, len(ts), 21):
        t = ts[n0:n0+21]; u = g.evaluate("""ts=>{const c=document.getElementById('c'),n=Math.min(7,ts.length),r=Math.ceil(ts.length/n),o=document.createElement('canvas');o.width=n*288;o.height=r*512;const x=o.getContext('2d');ts.forEach((t,i)=>{F.render(t);x.drawImage(c,(i%n)*288,(i/n|0)*512,288,512);x.fillStyle='#0f0';x.font='16px Arial';x.fillText(t,(i%n)*288+6,((i/n|0)*512)+18)});return o.toDataURL('image/jpeg',.88)}""", t)
        o = Path(a.out); o = o if len(ts) <= 21 else o.with_stem(f"{o.stem}-{n0//21+1}"); o.write_bytes(base64.b64decode(u.split(",")[1])); print(o)
    b.close()
