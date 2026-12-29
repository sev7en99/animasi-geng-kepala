# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Fungsi bersama. Semua script dijalankan dari folder proyek (yang berisi naskah.json)."""
import os, sys, json, re
from pathlib import Path

for s in (sys.stdout, sys.stderr):
    try: s.reconfigure(encoding="utf-8")
    except Exception: pass

SKILL = Path(__file__).resolve().parent.parent
FPS = 30

def pelan():
    """Prioritas paling rendah, supaya komputer tetap enak dipakai selama kerja berat."""
    os.environ.setdefault("OMP_NUM_THREADS", "2"); os.environ.setdefault("TQDM_DISABLE", "1")
    try:
        if os.name == "nt":
            import ctypes
            ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x40)
        else:
            os.nice(15)
    except Exception:
        pass

def naskah():
    p = Path("naskah.json")
    if not p.exists():
        sys.exit("naskah.json nggak ada. Jalankan script ini dari folder proyek.")
    n = json.loads(p.read_text(encoding="utf-8"))
    ids = [b["id"] for b in n["baris"]]
    if len(set(ids)) < len(ids):
        sys.exit("id baris ada yang dobel di naskah.json")
    for b in n["baris"]:
        if not re.fullmatch(r"\w+", b["id"]):
            sys.exit(f"id baris '{b['id']}' cuma boleh huruf dan angka")
    return n

def polos(kata):
    """Bentuk kata yang dipakai buat kunci gestur: huruf kecil, tanpa tanda baca."""
    return re.sub(r"[\W_]", "", kata.lower())

def kata_baris(teks):
    return [polos(k) for k in teks.split() if polos(k)]

_SAMA = dict(nol="0", satu="1", dua="2", tiga="3", empat="4", lima="5", enam="6", tujuh="7", delapan="8", sembilan="9", sepuluh="10", sebelas="11",
             gak="nggak", ngga="nggak", enggak="nggak", tak="nggak", udah="sudah", aja="saja")
def samakan(kata):
    """Ejaan yang bunyinya setara dianggap sama waktu membandingkan dengan hasil pengenal suara."""
    return _SAMA.get(kata, kata)

def tanda(b):
    """Penanda isi rekaman, supaya ketahuan kalau teksnya berubah setelah direkam."""
    return f"{b['siapa']}|{b.get('gaya', '')}|{b['teks']}"

def ffmpeg():
    import shutil
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def whisper():
    """Model pengenal suara. Pakai GPU kalau ada, kalau tidak pakai CPU."""
    try:
        import torch
        lib = str(Path(torch.__file__).parent / "lib")
        os.environ["PATH"] = lib + os.pathsep + os.environ.get("PATH", "")
        gpu = torch.cuda.is_available()
    except ImportError:
        gpu = False
    from faster_whisper import WhisperModel
    if gpu:
        try: return WhisperModel("small", device="cuda", compute_type="float16")
        except Exception as e: print("whisper pindah ke CPU:", e)
    return WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)

def muat16k(path):
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from math import gcd
    x, sr = sf.read(str(path), dtype="float32", always_2d=True)
    x = x.mean(1); g = gcd(sr, 16000)
    return resample_poly(x, 16000 // g, sr // g).astype(np.float32)
