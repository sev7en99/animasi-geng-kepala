# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Susun dialog, musik, dan efek; tulis suara.mp3 dan data.js.
Pakai: python campur.py [--kasar]
--kasar: baris yang belum ada rekamannya dikira-kira durasinya (bisu), jadi gambar bisa dikerjakan duluan."""
import argparse, json, sys, subprocess, difflib
from pathlib import Path
from umum import *
pelan()
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from math import gcd
ap = argparse.ArgumentParser(description=__doc__); ap.add_argument("--kasar", action="store_true"); a = ap.parse_args()
n = naskah(); SR = 44100; rng = np.random.default_rng(8); B = n["baris"]
def bp(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, "high", fs=SR, output="sos"), x)
    if hi: x = sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x)
    return x

def ambil(b):
    p = Path(f"suara/{b['id']}.wav")
    if not p.exists():
        if not a.kasar: sys.exit(f"suara/{b['id']}.wav belum ada. Rekam dulu, atau pakai --kasar.")
        d = len(b["teks"]) / 14 + .35; return np.zeros(int(d * SR)), True
    x, sr = sf.read(str(p), always_2d=True); x = x.mean(1); g = gcd(sr, SR); x = resample_poly(x, SR // g, sr // g); x = x / max(1e-6, np.abs(x).max())
    e = np.sqrt(np.convolve(x**2, np.ones(882) / 882, "same")); k = np.where(e > .03)[0]
    if not len(k): sys.exit(f"suara/{b['id']}.wav kosong")
    x = x[max(0, k[0] - 900):k[-1] + 2200].copy(); f = min(300, len(x)); x[:f] *= np.linspace(0, 1, f); f = min(1800, len(x)); x[-f:] *= np.linspace(1, 0, f)
    # jeda di tengah kalimat dipotong supaya temponya nggak melar; hening_maks dalam detik
    h = 441; cap = int(b.get("hening_maks", .3) * 100); run = 0; o = []
    for j in range(len(x) // h):
        s = x[j*h:j*h+h]; run = run + 1 if np.abs(s).max() < .035 else 0
        if run <= cap: o.append(s)
    o.append(x[len(x) // h * h:])
    x = bp(np.concatenate(o), 85); e = np.sqrt(np.convolve(x**2, np.ones(2205) / 2205, "same")) + 1e-4; r = np.sqrt((x[e > .03]**2).mean())
    x = x * np.maximum(e / r, .25)**-.4; x *= .21 / np.sqrt((x[e > .03]**2).mean()); return np.tanh(x * 1.15) / 1.1 * b.get("keras", 1), False

INFO = Path("suara/mentah/info.json"); J = json.loads(INFO.read_text(encoding="utf-8")) if INFO.exists() else {}
basi = [b["id"] for b in B if J.get(b["id"], tanda(b)) != tanda(b)]
if basi: print(f"PERINGATAN: teks {', '.join(basi)} berubah setelah direkam. Jalankan suara.py --hanya {','.join(basi)}")
P = {b["id"]: ambil(b) for b in B}; ekor = n.get("ekor", 2.5); jeda = [b.get("jeda", .9 if i == 0 else .35) for i, b in enumerate(B)]
bicara = sum(len(p[0]) for p in P.values()) / SR
if n.get("durasi"):
    sisa = n["durasi"] - ekor - bicara
    if sisa < .08 * len(B): sys.exit(f"Dialognya {bicara:.1f} detik, nggak muat di {n['durasi']} detik. Kurangi baris atau panjangin durasi.")
    s = sisa / sum(jeda); jeda = [j * s for j in jeda]; print(f"jeda dikali {s:.2f}")
    if s > 2: print("  jedanya jadi lama banget; tambah dialog atau pendekin durasi")
    if s < .5: print("  jedanya jadi rapat banget; kurangi dialog atau panjangin durasi")
DUR = float(n.get("durasi") or np.ceil((bicara + sum(jeda) + ekor) * FPS) / FPS); N = int(DUR * SR); T = np.arange(N) / SR
v = np.zeros(N); cues = []; t = 0
for b, j in zip(B, jeda):
    t += j; x, _ = P[b["id"]]; i = int(t * SR); y = x[:N - i]; v[i:i+len(y)] += y; d = len(x) / SR
    cues.append(dict(id=b["id"], char=("*" if b.get("batin") else "") + b["siapa"], text=b["teks"], a=round(t, 3), b=round(t + d, 3))); t += d
C = {c["id"]: c for c in cues}; akhir = round(cues[-1]["b"] + .35, 3)

# waktu tiap kata: whisper dari rekaman, sisanya dibagi rata menurut panjang kata
KATA = {}; W = None
ada = [c for c in cues if not P[c["id"]][1]]
if ada:
    try: W = whisper()
    except ImportError: print("faster-whisper nggak ada, waktu kata dikira-kira dari panjang kata")
for c in cues:
    K = kata_baris(c["text"]); L = [len(k) + 1 for k in K]; o = [None] * len(K); a0, b0 = c["a"], c["b"]
    if W and not P[c["id"]][1]:
        m0 = max(0, a0 - .15); x = v[int(m0*SR):int((b0+.2)*SR)]; g = gcd(SR, 16000)
        s, _ = W.transcribe(resample_poly(x, 16000//g, SR//g).astype(np.float32), language=n.get("bahasa", "id"), word_timestamps=True, initial_prompt=c["text"], condition_on_previous_text=False)
        H = [(polos(w.word), m0 + float(w.start)) for q in s for w in q.words if polos(w.word)]
        for i, j, z in difflib.SequenceMatcher(None, [samakan(k) for k in K], [samakan(h) for h, _ in H], autojunk=False).get_matching_blocks():
            for q in range(z): o[i+q] = H[j+q][1]
        if sum(q is not None for q in o) < len(K) * .6: print(f"  {c['id']}: cuma sebagian kata kebaca, waktunya dikira-kira")
    if K and o[0] is None: o[0] = a0
    q = [i for i in range(len(K)) if o[i] is not None] + [len(K)]; w = [z if z is not None else 0 for z in o] + [b0]
    for i, j in zip(q, q[1:]):
        for z in range(i+1, j): w[z] = w[i] + (w[j] - w[i]) * sum(L[i:z]) / sum(L[i:j])
    KATA[c["id"]] = [[k, round(float(min(max(z, a0), b0)), 2)] for k, z in zip(K, w)]
def saat(s):
    if isinstance(s, (int, float)): return float(s)
    if s == "akhir": return akhir
    i, _, k = s.partition(":")
    if i not in C: sys.exit(f"naskah: baris '{i}' nggak ada ({s})")
    if not k: return C[i]["a"]
    k, _, no = k.partition("#"); z = [q for q in KATA[i] if q[0] == k]
    if len(z) < int(no or 1): sys.exit(f"naskah: kata '{k}' nggak ada di baris {i}")
    return z[int(no or 1) - 1][1]

mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); tm = lambda d: np.arange(int(d * SR)) / SR; hz = lambda m: 440 * 2**((m - 69) / 12); sin = lambda f, q: np.sin(2 * np.pi * f * q)
def put(d, x, t, g=1, pan=0):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; d[i:i+len(x)] += np.stack([x * np.cos((pan+1) * np.pi/4), x * np.sin((pan+1) * np.pi/4)], 1) * 1.3 * g
def sweep(f0, f1, d, dec=6): q = tm(d); f = f0 * (f1/f0)**(q/d); return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-q*dec)
bising = lambda d: rng.normal(size=int(d * SR))
def _ding(f=1568): q = tm(1.1); return (sin(f, q) + .5*sin(f*2.76, q)*np.exp(-q*8)) * np.exp(-q*5)
def _buk(): q = tm(.35); return np.sin(2*np.pi*(55*q + 4*(1-np.exp(-q*25)))) * np.exp(-q*12) * 1.3 + bp(bising(.35), 150, 1800) * np.exp(-q*45)
def _detak():
    q = tm(.4); f = lambda d: np.where(q > d, sin(62, q-d) * np.exp(-np.clip(q-d, 0, 9)*26), 0); return f(0) + .7*f(.17)
def _wus(): q = tm(.35); return bp(bising(.35), 400, 4500) * np.sin(np.pi*q/.35)**2
def _plop(): return sweep(520, 150, .16, 14) + bp(bising(.16), 200, 1500) * np.exp(-tm(.16)*40) * .5
def _simbal(): q = tm(.9); return bp(bising(.9), 5000) * np.exp(-q*5)
def _kaca(): q = tm(.7); return sum(sin(f, q)*np.exp(-q*r) for f, r in ((2100, 9), (3170, 12), (4400, 16), (5300, 20))) + bp(bising(.7), 3000)*np.exp(-q*30)
def _kilau():
    o = np.zeros(int(1.5*SR)); x = _ding(1047)
    for k, j in enumerate((0, 4, 7, 12)): x = _ding(1047 * 2**(j/12)); i = int(k*.07*SR); o[i:i+len(x)] += x
    return o
EFEK = dict(ding=(_ding, .11), buk=(_buk, .5), detak=(_detak, .4), wus=(_wus, .2), plop=(_plop, .3), simbal=(_simbal, .13), kaca=(_kaca, .28), kilau=(_kilau, .06), turun=(lambda: sweep(700, 160, .5, 3), .13), naik=(lambda: sweep(500, 1100, .4, 4), .1))
for e in n.get("efek", []):
    if e["jenis"] not in EFEK: sys.exit(f"efek '{e['jenis']}' nggak ada. Pilihan: {', '.join(EFEK)}")
    f, g = EFEK[e["jenis"]]; put(fx, f(), saat(e["di"]) + e.get("geser", -.05), g * e.get("keras", 1), e.get("pan", 0))
for h in n.get("hujan", []):
    i, j = int(saat(h[0])*SR), int(saat(h[1])*SR); x = bp(rng.normal(size=(N)), 500, 3800); m = np.interp(T, [T[max(0, i)]-.4, T[max(0, i)], T[min(N-1, j)], T[min(N-1, j)]+.4], [0, 1, 1, 0]); fx += (x/np.abs(x).max()*.14*m)[:, None]

def petik(f, d=.5): q = tm(d); return (sin(f, q) + .35*sin(3*f, q)*np.exp(-q*30)) * np.exp(-q*(14 if d < .4 else 7))
def bas(f): q = tm(.3); return np.tanh(2*sin(f, q)) * np.exp(-q*8) * np.minimum(1, q*200)
def gesek(f, d): q = tm(d); return bp(sum(np.sin(2*np.pi*f*h*q + .12*h*sin(5.4, q))/h for h in range(1, 7)), 180, 4200) * np.clip(q*4, 0, 1) * np.clip((d-q)*3, 0, 1)
def kik(): q = tm(.22); return np.sin(2*np.pi*(48*q + 5*(1-np.exp(-q*32)))) * np.exp(-q*14)
MUSIK = dict(manis=(92, [(48,52,55,59), (45,48,52,55), (41,45,48,52), (43,47,50,53)]), kocak=(124, [(48,52,55,60), (48,52,55,60), (53,57,60,65), (55,59,62,65)]), sedih=(72, [(45,48,52,57), (41,45,48,53), (48,52,55,60), (43,47,50,55)]), tegang=(100, [(45,46,51,57), (45,46,51,57), (44,45,50,56), (44,45,50,56)]))
diam = [(saat(p), saat(q)) for p, q in n.get("musik_diam", [])]; bagian = n.get("musik", "manis"); bagian = [[0, bagian]] if isinstance(bagian, str) else bagian
bagian = [(saat(p), g) for p, g in bagian] + [(DUR, None)]
for (t0, g), (t1, _) in zip(bagian, bagian[1:]):
    if g in (None, "tanpa"): continue
    if g not in MUSIK: sys.exit(f"musik '{g}' nggak ada. Pilihan: {', '.join(MUSIK)}, tanpa")
    bpm, ch = MUSIK[g]; q = 60/bpm; t = t0; z = 0
    while t < min(t1, DUR - .6):
        if not any(x <= t < y for x, y in diam):
            k = ch[(z//8) % 4]; put(mus, petik(hz(k[[0,2,1,3,2,1,3,2][z % 8]] + 12), .25 if g in ("kocak", "tegang") else .55), t, .12, -.35 + .1*(z % 8))
            if z % 8 == 0: put(mus, bas(hz(k[0]-12)), t, .16)
            if z % 8 == 0 and g in ("manis", "sedih"): put(mus, gesek(hz(k[2]+12), q*3.8), t, .022, .3)
            if g == "kocak" and z % 4 == 0: put(mus, kik(), t, .3)
            if g == "kocak" and z % 4 == 2: put(mus, bp(bising(.12), 900, 6000)*np.exp(-tm(.12)*30), t, .08, .2)
        t += q/2; z += 1

E = np.convolve(np.abs(v), np.ones(4400)/4400, "same"); turun = 1 - .5*np.clip(E/.1, 0, 1); latar = 1.6*(mus + fx)*turun[:, None]
m = np.tanh((v[:, None]*1.05 + latar)*1.3)/1.1; m *= np.interp(T, [0, .02, max(.03, DUR-.6), DUR], [0, 1, 1, 0])[:, None]; m *= .78/max(1e-6, np.abs(m).max())
sf.write("campuran.wav", m, SR, subtype="PCM_16"); subprocess.run([ffmpeg(), "-y", "-v", "error", "-i", "campuran.wav", "-b:a", "160k", "suara.mp3"], check=True)
h = SR//FPS; mulut = [round(float(min(1, np.sqrt((v[i:i+h]**2).mean())*4.2)), 2) for i in range(0, N, h)]
for c in cues:
    if P[c["id"]][1]:  # belum ada rekaman: mulut tetap gerak
        for i in range(int(c["a"]*FPS), int(c["b"]*FPS)): mulut[i] = round(abs(float(np.sin(i*.9)))*.7, 2)
Path("data.js").write_text("export default " + json.dumps(dict(judul=n.get("judul", ""), dur=DUR, end=akhir, cues=cues, mouth=mulut, kata=KATA), separators=(",", ":"), ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"durasi {DUR:.2f} detik, bicara {bicara:.1f} detik")
if ada: k = E > .02; print("suara di atas latar:", round(float(20*np.log10(np.sqrt((v[k]**2).mean())/max(1e-9, np.sqrt((latar[k]**2).mean())))), 1), "dB (minimal 10)")
for c in cues: print(f"{c['a']:7.2f} {c['b']:7.2f} {c['id']:>4} {c['char']:<9}", " ".join(f"{k}@{z}" for k, z in KATA[c["id"]]))
