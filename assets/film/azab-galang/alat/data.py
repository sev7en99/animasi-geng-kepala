import json,re,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly,butter,sosfilt
from naskah import L
D=Path(__file__).resolve().parent.parent; T=json.loads((D/"suara/take.json").read_text(encoding="utf8")); SR=48000; t=0; out=[]; (D/"audio/dialog").mkdir(parents=True,exist_ok=True)
for i,w,j,g,u,s in L:
  x,q=sf.read(D/"suara"/f"{i}.wav"); x=resample_poly(x,SR,q) if q!=SR else x; kt=T[i]["kata"]; 
  if i=="g7": # mulut kebekap: potong di kata terakhir, sisanya gumaman
    c=int((kt[-1][1]+.62*(kt[-1][2]-kt[-1][1]))*SR); a=x[:c].copy(); a[-900:]*=np.linspace(1,0,900); src=np.concatenate([x[:int(.9*SR)],x[int(.2*SR):int(.6*SR)]]); m=sosfilt(butter(4,[140,420],"band",fs=SR,output="sos"),src); m=m/np.abs(m).max()*.33*np.interp(np.arange(len(m)),[0,1500,len(m)*.7,len(m)],[0,1,.8,0]); potong=len(a)/SR; x=np.concatenate([a,np.zeros(1800),m])
  t+=j; n=int(np.ceil(len(x)/SR*60))+2; h=SR//60; v=np.array([np.sqrt((x[max(0,k*h-300):k*h+900]**2).mean()) if k*h<len(x) else 0 for k in range(n)]); m=np.clip((v-.010)/max(1e-6,np.percentile(v[v>.004],85)-.010),0,1)**.7; o=0
  for k in range(n): o=m[k] if m[k]>o else max(m[k],o*.78); m[k]=o
  for a_,b_,c in [(z[1],z[2],z[0].lower()) for z in kt]:
    H=re.sub(r"[^a-z]","",c)
    for k,ch in enumerate(H):
      if ch in "mbp": m*=1-.88*np.exp(-((np.arange(n)-(a_+(b_-a_)*(k+.35)/max(1,len(H)))*60)/2.)**2)
  m[-1]=0; dur=len(x)/SR; sf.write(D/"audio/dialog"/f"{i}.wav",x,SR); tw=s.split(); cc=np.cumsum([0]+[len(z)+1 for z in tw])/sum(len(z)+1 for z in tw); ak=kt[-1][2] if kt else dur
  if i=="g7": ak=dur*.75
  k=[round(t+(kt[z][1] if len(kt)==len(tw) and i!="g7" else (kt[0][1] if kt else 0)+cc[z]*(ak-(kt[0][1] if kt else 0))),3) for z in range(len(tw))]; r=dict(id=i,siapa=w,teks=s,mulai=round(t,3),akhir=round(t+dur,3),kata=k,mulut=[round(float(z),2) for z in m]); 
  if i=="g7": r["potong"]=round(t+potong,3)
  out.append(r); t+=dur; print(i,r["mulai"],r["akhir"])
(D/"film/data.js").write_text("export default "+json.dumps(out,ensure_ascii=False),encoding="utf8"); print("selesai dialog",round(t,1))
