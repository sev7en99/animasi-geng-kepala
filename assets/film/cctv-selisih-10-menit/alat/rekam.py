# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python rekam.py buat [D06,D16] [take] | pilih : rekam take, lalu pilih yang jelas, muat, dan identitasnya paling dekat dengan suara kunci."""
import sys,os,json,re,difflib; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from act import *
from pathlib import Path
from scipy.signal import resample_poly
torch.set_num_threads(2); D=Path(__file__).resolve().parent.parent; M=(D/"_kerja"/"mentah"); F=json.loads((D/"film.json").read_text(encoding="utf8")); pil=sys.argv[2].split(",") if len(sys.argv)>2 and sys.argv[2] else None; L=[d for d in F["dialog"] if not pil or d["id"] in pil]
if sys.argv[1]=="buat":
  tk=int(sys.argv[3]) if len(sys.argv)>3 else 4; x,q=sf.read(str(D/"suara-kunci"/"satpam.ogg")); sf.write(M/"kunci.wav",x,q)
  from voxcpm import VoxCPM
  m=VoxCPM.from_pretrained(MODEL,load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate; t=time.time()
  for d in L:
    o=len(list(M.glob(d["id"]+"_*.wav"))) if pil else 0
    for k in range(o,o+tk):
      f=M/f"{d['id']}_{k}.wav"
      if f.exists(): continue
      seed(23+k*31); sf.write(f,m.generate(text=f"(natural Indonesian conversation, middle-aged night guard, close microphone, {d['gaya']}){d['ucap']}",reference_wav_path=str(M/"kunci.wav"),cfg_value=2.0,inference_timesteps=10),sr)
    print(d["id"],round(time.time()-t),flush=True)
else:
  pass
  from faster_whisper import WhisperModel
  W=WhisperModel("small",device="cuda" if torch.cuda.is_available() else "cpu",compute_type="float16" if torch.cuda.is_available() else "int8",cpu_threads=2); N=lambda s:re.sub(r"[^a-z ]","",s.lower().replace("ktp","ka te pe").replace("37","tiga puluh tujuh").replace("10","sepuluh").replace("3","tiga").replace("2","dua").replace("1","satu").replace("gak","nggak").replace("enggak","nggak").replace("lo ","lu ").replace("loh","lah")).strip()
  def ciri(x,q):
    x=resample_poly(x,16000,q) if q!=16000 else x; f=[]; Sp=[]
    for i in range(0,len(x)-1024,320):
      w=x[i:i+1024]*np.hanning(1024)
      if np.sqrt((w**2).mean())<.01: continue
      a=np.fft.irfft(np.abs(np.fft.rfft(w,2048))**2)[:400]; k=int(np.argmax(a[45:260]))+45
      if a[k]>.35*a[0]: f.append(16000/k)
      m=np.abs(np.fft.rfft(w)); Sp.append(np.log([m[int(2**(b/3)*1):int(2**((b+1)/3))+1].mean()+1e-6 for b in range(6,26)]))
    s=np.mean(Sp,0) if Sp else np.zeros(20); return (np.median(f) if f else 0),s-s.mean()
  kx,kq=sf.read(M/"kunci.wav"); f0,k0=ciri(kx,kq); print("kunci nada",round(f0))
  A=D/"suara"/"take.json"; T=json.loads(A.read_text(encoding="utf8")) if A.exists() else {}
  for d in L:
    C=[]
    for f in sorted(M.glob(d["id"]+"_*.wav")):
      x,q=sf.read(f); s=int(q*.01); e=np.array([np.sqrt((x[i:i+s]**2).mean()) for i in range(0,len(x)-s,s)]); on=np.where(e>max(.006,e.max()*.035))[0]; x=x[max(0,on[0]*s-s*3):min(len(x),on[-1]*s+s*9)]
      G,_=W.transcribe(resample_poly(x,1,q//16000).astype(np.float32),language="id",beam_size=3,word_timestamps=True,initial_prompt="Gue, lu, Bang, Yen, KTP."); w=[[v.word.strip(),round(v.start,2),round(v.end,2)] for g in G for v in g.words]; h=" ".join(v[0] for v in w); r=difflib.SequenceMatcher(None,N(d["ucap"]),N(h)).ratio(); jd=d["b"]-d["a"]+.1; du=len(x)/q; p,c=ciri(x,q); st=abs(12*np.log2(max(p,40)/f0)); sp=float(np.sqrt(((c-k0)**2).mean()))
      C.append((round(r-max(0,du-jd)*.6-max(0,st-3)*.05-sp*.18,3),f,x,q,h,w,du,round(r,2),round(p),round(sp,2)))
    c=max(C,key=lambda c:c[0]); y=c[2].copy(); n=int(c[3]*.012); y[:n]*=np.linspace(0,1,n); y[-n*2:]*=np.linspace(1,0,n*2); rms=np.sqrt((y[np.abs(y)>.02]**2).mean()); sf.write(D/"suara"/f"{d['id']}.wav",np.clip(y*.1/rms,-.95,.95),c[3])
    T[d["id"]]=dict(take=c[1].name,durasi=round(c[6],2),jendela=round(d["b"]-d["a"],2),jelas=c[7],nada=c[8],terdengar=c[4],kata=c[5]); print(d["id"],c[1].stem[-1],c[7],"nada",c[8],"warna",c[9],round(c[6],2),"/",round(d["b"]-d["a"],2),"KEPANJANGAN" if c[6]>d["b"]-d["a"]+.12 else "","|",c[4],flush=True)
  A.write_text(json.dumps(T,ensure_ascii=False,indent=1),encoding="utf8")
