# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
import sys,re,json,time,difflib; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from act import *
from pathlib import Path
from scipy.signal import resample_poly
from naskah import *
RANCANG=globals().get('RANCANG',{}); PILIH=globals().get('PILIH',{}); KENAL=globals().get('KENAL','')
torch.set_num_threads(2); D=Path(__file__).resolve().parent.parent; M=(D/"_kerja"/"mentah"); K=(D/"suara-kunci")
M.mkdir(parents=True,exist_ok=True); (D/"suara").mkdir(exist_ok=True)
for _n,_k in KUNCI.items():
  if not (M/f"kunci_{_n}.wav").exists(): _x,_q=sf.read(K/f"{_k}.ogg"); sf.write(M/f"kunci_{_n}.wav",_x,_q)
mode=sys.argv[1]; pil=sys.argv[2].split(",") if len(sys.argv)>2 and sys.argv[2]!="-" else None; TK=int(sys.argv[3]) if len(sys.argv)>3 else 3
L=[(f+'-'+x[0],)+x[1:] for f in FILM for x in FILM[f]]; KEL=sys.argv[4] if len(sys.argv)>4 else ''; L=[x for x in L if x[0].startswith(KEL)]; pil=pil and [p for p in pil]
def f0(x,q):
  x=resample_poly(x,16000,q) if q!=16000 else x; f=[]
  for i in range(0,len(x)-1024,320):
    w=x[i:i+1024]*np.hanning(1024)
    if np.sqrt((w**2).mean())<.01: continue
    a=np.fft.irfft(np.abs(np.fft.rfft(w,2048))**2)[:400]; k=int(np.argmax(a[40:260]))+40
    if a[k]>.35*a[0]: f.append(16000/k)
  return (float(np.median(f)),float(np.std(12*np.log2(np.array(f)/np.median(f))))) if f else (0,0)
if mode=="buat":
  from voxcpm import VoxCPM
  m=VoxCPM.from_pretrained(MODEL,load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate; t=time.time()
  for n,k in KUNCI.items():
    if (M/f"kunci_{n}.wav").exists(): continue
    x,q=sf.read(K/f"{k}.ogg"); sf.write(M/f"kunci_{n}.wav",x,q)
  for n,(d,s) in RANCANG.items():
    if (M/f"kunci_{n}.wav").exists(): continue
    C=[]
    for k in range(6): seed(700+k); x=m.generate(text=f"({d}){s}",cfg_value=2.0,inference_timesteps=12); sf.write(M/f"calon_{n}{k}.wav",x,sr); C.append((f0(x,sr),len(x)/sr,k)); 
    print(n,C,flush=True)
    # narator: paling berat. galang: paling ekspresif (nada paling bergerak) dan nadanya di rentang laki-laki muda
    c=min(C,key=lambda c:c[0][0] if c[0][0]>60 else 999) if n=="N" else max(C,key=lambda c:c[0][1]-(9 if not 95<c[0][0]<185 else 0)); x,q=sf.read(M/f"calon_{n}{c[2]}.wav"); sf.write(M/f"kunci_{n}.wav",x,q); print("pilih",n,c,flush=True)
  for i,w,_,g,u,_ in L:
    if pil and i not in pil: continue
    o=len(list(M.glob(i+"_*.wav"))) if pil else 0
    for k in range(o,o+TK):
      f=M/f"{i}_{k}.wav"
      if f.exists(): continue
      seed(31+k*19); sf.write(f,m.generate(text=f"({g}){u}",reference_wav_path=str(M/f"kunci_{w}.wav"),cfg_value=2.0,inference_timesteps=10),sr)
    print(i,round(time.time()-t),flush=True)
if mode=='buat': import gc; del m; gc.collect(); torch.cuda.empty_cache() # kosongkan memori GPU sebelum pengecek dimuat
pass
from faster_whisper import WhisperModel
W=WhisperModel("small",device="cuda" if torch.cuda.is_available() else "cpu",compute_type="float16" if torch.cuda.is_available() else "int8",cpu_threads=2); N=lambda s:re.sub(r"[^a-z ]","",s.lower()).strip(); A=D/"suara/take.json"; T=json.loads(A.read_text(encoding="utf8")) if A.exists() else {}
for i,w,_,g,u,_ in L:
  if pil and i not in pil: continue
  C=[]; kx,kq=sf.read(M/f"kunci_{w}.wav"); kf=f0(kx,kq)[0]
  for f in sorted(M.glob(i+"_*.wav")):
    x,q=sf.read(f); s=int(q*.01); e=np.array([np.sqrt((x[j:j+s]**2).mean()) for j in range(0,len(x)-s,s)]); on=np.where(e>max(.006,e.max()*.035))[0]; x=x[max(0,on[0]*s-s*3):min(len(x),on[-1]*s+s*9)]
    G,_=W.transcribe(resample_poly(x,1,q//16000).astype(np.float32),language="id",beam_size=3,word_timestamps=True,initial_prompt=KENAL or None); wd=[[v.word.strip(),round(v.start,2),round(v.end,2)] for z in G for v in z.words]; h=" ".join(v[0] for v in wd); r=difflib.SequenceMatcher(None,N(u),N(h)).ratio(); p,v=f0(x,q); st=abs(12*np.log2(max(p,40)/kf)); du=len(x)/q; laju=len(u)/du
    C.append((round(r*2+min(v,6)*.02-max(0,st-5)*.05-max(0,9-laju)*.04,3),f,x,q,h,wd,round(du,2),round(r,2),round(p),round(v,1)))
  c=next((z for z in C if z[1].stem==f"{i}_{PILIH.get(i)}"),None) or max(C,key=lambda c:c[0]); y=c[2].copy(); n=int(c[3]*.012); y[:n]*=np.linspace(0,1,n); y[-2*n:]*=np.linspace(1,0,2*n); rms=np.sqrt((y[np.abs(y)>.02]**2).mean()); sf.write(D/"suara"/f"{i}.wav",np.clip(y*.12/rms,-.95,.95),c[3]); T[i]=dict(take=c[1].name,durasi=c[6],kata=c[5]); print(i,c[1].stem,"jelas",c[7],"nada",c[8],"gerak",c[9],c[6],"dtk |",c[4],"| lain",[z[7] for z in C],flush=True)
A.write_text(json.dumps(T,ensure_ascii=False,indent=1),encoding="utf8")
