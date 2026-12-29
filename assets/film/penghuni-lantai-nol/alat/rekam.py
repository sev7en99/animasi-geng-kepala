# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Rekam dialog: python rekam.py [D06,D16] [jumlah take]. Memilih take yang jelas dan muat di jendelanya."""
import sys,os,json,re,difflib,time; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from act import *
from pathlib import Path
from scipy.signal import resample_poly
torch.set_num_threads(2); D=Path(__file__).resolve().parent.parent; M=(D/"_kerja"/"mentah"); F=json.loads((D/"film.json").read_text(encoding="utf8")); pil=sys.argv[1].split(",") if len(sys.argv)>1 and sys.argv[1] else None; tk=int(sys.argv[2]) if len(sys.argv)>2 else 3
L=[d for d in F["dialog"] if d["id"]!="D14" and (not pil or d["id"] in pil)]
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained(MODEL,load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate; R={}
for n in("ojol","asih","lela"): x,q=sf.read(str(D/"suara-kunci"/f"{n}.ogg")); sf.write(M/f"kunci-{n}.wav",x,q)
for d in L:
  o=len(list(M.glob(d["id"]+"_*.wav"))) if pil else 0
  for k in range(o,o+tk+(2 if d["id"] in("D06","D16","D24","D30","D34","D40","D41") else 0)):
    f=M/f"{d['id']}_{k}.wav"
    if not f.exists(): seed(17+k*29); sf.write(f,m.generate(text=f"(natural Indonesian conversation, close, {d['gaya']}){d['ucap']}",reference_wav_path=str(M/f"kunci-{d['siapa']}.wav"),cfg_value=2.0,inference_timesteps=10),sr)
del m; torch.cuda.empty_cache(); pass
from faster_whisper import WhisperModel
W=WhisperModel("small",device="cuda" if torch.cuda.is_available() else "cpu",compute_type="float16" if torch.cuda.is_available() else "int8",cpu_threads=2); N=lambda s:re.sub(r"[^a-z ]","",s.lower().replace("0","nol").replace("2","dua").replace("gak","nggak").replace("enggak","nggak").replace("lu ","lu ")).strip()
A=D/"suara"/"take.json"; T=json.loads(A.read_text(encoding="utf8")) if A.exists() else {}
for d in L:
  C=[]
  for f in sorted(M.glob(d["id"]+"_*.wav")):
    x,q=sf.read(f); s=int(q*.01); e=np.array([np.sqrt((x[i:i+s]**2).mean()) for i in range(0,len(x)-s,s)]); on=np.where(e>max(.006,e.max()*.035))[0]; x=x[max(0,on[0]*s-s*3):min(len(x),on[-1]*s+s*9)]
    G,_=W.transcribe(resample_poly(x,1,q//16000).astype(np.float32),language="id",beam_size=3,word_timestamps=True); w=[[v.word.strip(),round(v.start,2),round(v.end,2)] for g in G for v in g.words]; h=" ".join(v[0] for v in w); r=difflib.SequenceMatcher(None,N(d["ucap"]),N(h)).ratio(); jd=d["b"]-d["a"]+.15; du=len(x)/q
    C.append((round(r-(max(0,du-jd)*.5 if d["id"] not in("D30","D40") else 0),3),f,x,q,h,w,du,round(r,2)))
  c=max(C,key=lambda c:c[0]); y=c[2].copy(); n=int(c[3]*.012); y[:n]*=np.linspace(0,1,n); y[-n*2:]*=np.linspace(1,0,n*2); rms=np.sqrt((y[np.abs(y)>.02]**2).mean()); sf.write(D/"suara"/f"{d['id']}.wav",np.clip(y*.1/rms,-.95,.95),c[3])
  T[d["id"]]=dict(take=c[1].name,durasi=round(c[6],2),jendela=round(d["b"]-d["a"],2),jelas=c[7],terdengar=c[4],kata=c[5]); print("REK",d["id"],c[1].stem,c[7],round(c[6],2),"/",round(d["b"]-d["a"],2),"KEPANJANGAN" if c[6]>d["b"]-d["a"]+.3 else "","|",c[4],flush=True)
A.write_text(json.dumps(T,ensure_ascii=False,indent=1),encoding="utf8")
