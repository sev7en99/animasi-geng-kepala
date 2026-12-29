# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python alat/galeri.py karakter|gestur|raut keluar.jpg [karakter_contoh] : lembar gambar semua karakter, gestur tangan kiri, atau raut."""
import sys; from gambar import *
if __name__=="__main__":
  j,out=sys.argv[1:3]; siapa=sys.argv[3] if len(sys.argv)>3 else "dimas"
  with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",args=santai.ARG); g=b.new_page(); g.on("console",lambda m:print("KONSOL",m.text[:300]) if m.type=="error" and "404" not in m.text else 0); g.goto(f"http://127.0.0.1:{server()}/film/galeri.html"); g.wait_for_function("window.siap",timeout=90000)
    u=g.evaluate("""([j,s])=>{const d=window.daftar;return lembar(j==='karakter'?d.karakter.map(k=>[k,'','',(d.nama[k]||k)+' · '+k]):j==='gestur'?d.pose.map(k=>[s,k,'',k]):d.raut.map(k=>[s,'',k,k]),j==='raut'?6:10)}""",[j,siapa]); Path(out).write_bytes(base64.b64decode(u.split(",")[1])); b.close()
