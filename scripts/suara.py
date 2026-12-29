# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Rekam dialog pakai VoxCPM2, lalu pilih take yang katanya paling jelas.
Pakai: python suara.py [--hanya a1,a2] [--take 3] [--ulang]
Hasil: suara/<id>.wav. Take mentah disimpan di suara/mentah/ supaya bisa ditukar manual."""
import argparse, json, difflib, shutil, sys, time
from pathlib import Path
from umum import *
pelan()
ap = argparse.ArgumentParser(description=__doc__); ap.add_argument("--hanya"); ap.add_argument("--take", type=int, default=3)
ap.add_argument("--ulang", action="store_true", help="rekam lagi dengan acakan baru"); ap.add_argument("--model", default="openbmb/VoxCPM2")
a = ap.parse_args(); n = naskah(); hanya = set(a.hanya.split(",")) if a.hanya else None
import numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM
torch.set_num_threads(2)
baris = [b for b in n["baris"] if not hanya or b["id"] in hanya]
if not baris: sys.exit("nggak ada baris yang cocok")
kunci, mentah = Path("suara/kunci"), Path("suara/mentah"); kunci.mkdir(parents=True, exist_ok=True); mentah.mkdir(exist_ok=True)
m = VoxCPM.from_pretrained(a.model, load_denoiser=False, optimize=False); sr = m.tts_model.sample_rate
def acak(k): torch.manual_seed(k); torch.cuda.manual_seed_all(k) if torch.cuda.is_available() else None; np.random.seed(k % 2**32)

# suara tiap karakter dikunci sekali, lalu dipakai jadi acuan di semua kalimat
for w in sorted({b["siapa"] for b in baris}):
    f = kunci / f"{w}.wav"
    if f.exists(): continue
    bawaan, d = SKILL / "assets" / "suara-kunci" / f"{w}.ogg", n.get("suara", {}).get(w)
    if d:
        acak(40); sf.write(f, m.generate(text=f"({d['deskripsi']}){d['contoh']}", cfg_value=2.0, inference_timesteps=12), sr); print("suara baru dikunci:", w)
    elif bawaan.exists():
        x, q = sf.read(str(bawaan)); sf.write(f, x, q); print("suara bawaan dipakai:", w)
    else: sys.exit(f"'{w}' belum punya suara. Isi \"suara\": {{\"{w}\": {{\"deskripsi\": ..., \"contoh\": ...}}}} di naskah.json")

T = {}; INFO = mentah / "info.json"; J = json.loads(INFO.read_text(encoding="utf-8")) if INFO.exists() else {}
for b in baris:
    if J.get(b["id"]) not in (None, tanda(b)):  # kalimatnya diubah: take lama nggak kepakai lagi
        for q in mentah.glob(f"{b['id']}_*.wav"): q.unlink()
    lama = [int(p.stem.rsplit("_", 1)[1]) for p in mentah.glob(f"{b['id']}_*.wav")]
    mulai = max(lama, default=-1) + 1 if a.ulang else 0
    T[b["id"]] = []
    for k in range(mulai, mulai + a.take):
        f = mentah / f"{b['id']}_{k}.wav"; T[b["id"]].append(f)
        if f.exists() and not a.ulang: continue
        acak(11 + k * 17); gaya = f"({b['gaya']})" if b.get("gaya") else ""
        sf.write(f, m.generate(text=gaya + b["teks"], reference_wav_path=str(kunci / f"{b['siapa']}.wav"), cfg_value=2.0, inference_timesteps=12), sr); time.sleep(.1)
    J[b["id"]] = tanda(b); INFO.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); print("direkam", b["id"], flush=True)
del m
if torch.cuda.is_available(): torch.cuda.empty_cache()

W = whisper(); norm = lambda s: " ".join(map(samakan, kata_baris(s)))
for b in baris:
    R = []
    for f in T[b["id"]]:
        s, _ = W.transcribe(muat16k(f), language=n.get("bahasa", "id"), beam_size=3); h = " ".join(q.text.strip() for q in s)
        R.append((round(difflib.SequenceMatcher(None, norm(b["teks"]), norm(h)).ratio(), 2), sf.info(str(f)).duration, f, h))
    # paling jelas dulu; kalau seri, ambil yang durasinya paling wajar
    td = float(np.median([r[1] for r in R])); R.sort(key=lambda r: (-r[0], abs(r[1] - td))); p = R[0]
    shutil.copy(p[2], f"suara/{b['id']}.wav"); print(f"{b['id']} ambil {p[2].stem} kejelasan {p[0]}{'  <- KURANG JELAS, rekam ulang' if p[0] < .85 else ''} | {p[3]}", flush=True)
