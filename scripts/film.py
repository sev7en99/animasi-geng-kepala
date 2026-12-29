# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python film.py                     daftar semua film
python film.py <nama> <folder>     buka film itu jadi proyek yang bisa dirender atau diubah"""
import sys,shutil
from pathlib import Path
A=Path(__file__).resolve().parent.parent/"assets"
def main():
  L={p.name:p for q in("film","film-web") for p in sorted((A/q).iterdir()) if p.is_dir()}
  if len(sys.argv)<3: print("\n".join(f"{n}  ({'halaman web' if p.parent.name=='film-web' else 'studio'})" for n,p in L.items())); return
  n,T=sys.argv[1],Path(sys.argv[2]).resolve()
  if n not in L: sys.exit("Nggak ada film itu. Pilihan: "+", ".join(L))
  if T.exists() and any(T.iterdir()): sys.exit(f"{T} sudah ada isinya. Pakai folder lain.")
  shutil.copytree(L[n],T,dirs_exist_ok=True)
  if L[n].parent.name=="film-web": print("Jadi:",T,"\nTonton: jalankan  python -m http.server  di folder itu, lalu buka http://localhost:8000"); return
  import soundfile as sf
  for f in list(T.rglob("*.ogg")): x,q=sf.read(f); sf.write(f.with_suffix(".wav"),x,q); f.unlink()
  shutil.copytree(A/"suara-kunci",T/"suara-kunci")
  for d in("audio/dialog","_kerja/mentah"): (T/d).mkdir(parents=True,exist_ok=True)
  print("Jadi:",T,"\nCara merender ada di references/film.md")
main()
