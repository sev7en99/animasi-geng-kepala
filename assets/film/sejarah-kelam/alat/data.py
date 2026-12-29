import json,re,difflib,subprocess,imageio_ffmpeg,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly,butter,sosfilt
import sys
from naskah import FILM
ID=sys.argv[1]; L=FILM[ID]
D=Path(__file__).resolve().parent.parent; T=json.loads((D/"suara/take.json").read_text(encoding="utf8")); SR=48000; t=0; out=[]; CEPAT=json.loads((D/'alat/cepat.json').read_text()).get(ID,{}); (D/"audio/dialog").mkdir(parents=True,exist_ok=True)
for i,w,j,g,u,s in L:
  sp=CEPAT.get(i,1.0); src=str(D/"suara"/f"{ID}-{i}.wav")
  if sp!=1: dst=str(D/"suara"/f"{ID}-{i}_cepat.wav"); subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),"-y","-v","error","-i",src,"-af",f"atempo={sp}",dst],check=True); src=dst
  x,q=sf.read(src); x=resample_poly(x,SR,q) if q!=SR else x; kt=[[z[0],z[1]/sp,z[2]/sp] for z in T[ID+"-"+i]["kata"]]; 
  t+=j; n=int(np.ceil(len(x)/SR*60))+2; h=SR//60; v=np.array([np.sqrt((x[max(0,k*h-300):k*h+900]**2).mean()) if k*h<len(x) else 0 for k in range(n)]); m=np.clip((v-.010)/max(1e-6,np.percentile(v[v>.004],85)-.010),0,1)**.7; o=0
  for k in range(n): o=m[k] if m[k]>o else max(m[k],o*.78); m[k]=o
  for a_,b_,c in [(z[1],z[2],z[0].lower()) for z in kt]:
    H=re.sub(r"[^a-z]","",c)
    for k,ch in enumerate(H):
      if ch in "mbp": m*=1-.88*np.exp(-((np.arange(n)-(a_+(b_-a_)*(k+.35)/max(1,len(H)))*60)/2.)**2)
  m[-1]=0; dur=len(x)/SR; sf.write(D/"audio/dialog"/f"{ID}-{i}.wav",x,SR); tw=s.split(); N=lambda z:re.sub(r"[^a-z]","",z.lower())
  # cocokkan kata layar dengan kata yang terdengar; yang nggak ketemu (angka tahun) diisi rata di antaranya
  A=[N(z) for z in tw]; H=[N(z[0]) for z in kt]; k=[None]*len(tw)
  for b in difflib.SequenceMatcher(None,A,H,autojunk=False).get_matching_blocks():
    for q in range(b.size): k[b.a+q]=kt[b.b+q][1]
  if k[0] is None: k[0]=kt[0][1]
  bt=np.cumsum([0]+[len(z)+1 for z in tw]).astype(float); X=[q for q in range(len(tw)) if k[q] is not None]; xs=[bt[q] for q in X]+[bt[-1]]; ys=[k[q] for q in X]+[max(kt[-1][2],k[X[-1]]+.1)]
  k=[round(t+float(np.interp(bt[q],xs,ys)),3) for q in range(len(tw))]
  out.append(dict(id=i,siapa=w,teks=s,mulai=round(t,3),akhir=round(t+dur,3),kata=k,mulut=[round(float(z),2) for z in m])); t+=dur; print(i,out[-1]["mulai"],out[-1]["akhir"],"cocok",len(X),"/",len(tw))
(D/f"film/data-{ID}.js").write_text("export default "+json.dumps(out,ensure_ascii=False),encoding="utf8"); print("selesai dialog",round(t,1))
