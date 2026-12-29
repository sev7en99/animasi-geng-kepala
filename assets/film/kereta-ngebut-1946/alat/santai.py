# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Jalan di prioritas rendah supaya komputer tetap enteng. ARG = argumen Chrome sesuai sistem."""
import os,sys
try:
  if os.name=="nt":
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x40)
  else: os.nice(10)
except Exception: pass
ARG=["--enable-gpu","--ignore-gpu-blocklist"]+({"win32":["--use-angle=d3d11"],"darwin":["--use-angle=metal"]}.get(sys.platform,[]))
