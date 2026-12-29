# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Bikin proyek baru dari template. Pakai: python baru.py <folder-proyek>"""
import sys, shutil
from umum import SKILL
from pathlib import Path
if len(sys.argv) < 2: sys.exit(__doc__)
d = Path(sys.argv[1])
if d.exists() and any(d.iterdir()): sys.exit(f"{d} sudah ada isinya, pilih folder lain")
shutil.copytree(SKILL / "assets" / "template", d, dirs_exist_ok=True)
print("Proyek siap di", d.resolve())
