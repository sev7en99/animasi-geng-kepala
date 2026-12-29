# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python studio.py <folder> : bikin proyek studio baru (mesin kerangka penuh, rupa noir atau warna)."""
import sys,shutil
from pathlib import Path
A=Path(__file__).resolve().parent.parent/"assets"; T=Path(sys.argv[1]).resolve()
if T.exists() and any(T.iterdir()): sys.exit(f"{T} sudah ada isinya. Pakai folder lain.")
shutil.copytree(A/"studio",T,dirs_exist_ok=True); shutil.copytree(A/"suara-kunci",T/"suara-kunci")
for d in("suara","audio/dialog","_kerja/mentah"): (T/d).mkdir(parents=True,exist_ok=True)
print("Jadi:",T,"\nLanjut: baca references/studio.md, tulis alat/naskah.py dan film/<id>.js")
