"""Rakit data film: waktu dialog, gerak mulut 24 fps, subtitle SRT/VTT, dan film/data.js."""
import json,re,subprocess,numpy as np,soundfile as sf,imageio_ffmpeg
from pathlib import Path
from scipy.signal import resample_poly
D=Path(__file__).resolve().parent.parent; F=json.loads((D/"film.json").read_text(encoding="utf8")); T=json.loads((D/"suara/take.json").read_text(encoding="utf8")); (D/"audio/dialog").mkdir(parents=True,exist_ok=True); SR=48000
asli=json.loads((D.parent/"geng-kepala/mulut.js").read_text().split("export default ")[1].rstrip(";\n"))
def fade(x,a=.008,b=.02): a,b=int(a*SR),int(b*SR); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
out=[]
for d in F["dialog"]:
  i=d["id"]; mulai=d["a"]
  if i=="D14":
    p=D/"audio/dialog/D14.wav"; subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),"-y","-v","error","-i",str(D.parent/"geng-kepala/suara-as.mp3"),"-ar","48000","-ac","1",str(p)],check=True); x,_=sf.read(p); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.clip(x*.1/r,-.95,.95)
  else:
    x,s=sf.read(D/"suara"/f"{i}.wav"); x=x if s==SR else resample_poly(x,SR,s); w=T[i]["kata"]; c=lambda a,b:x[int(a*SR):int(b*SR)]
    if i=="D30": e=next(v for v in w if v[0].lower().startswith("aja"))[2]-.01; sela=max(0,w[3][1]-w[2][2]-.32); m=w[2][2]+.16; x=np.concatenate([fade(c(0,m)),fade(c(m+sela,e),.008,.012)]); mulai=179-len(x)/SR
    if i=="D40": e=next(v for v in w if v[0].lower().startswith("lamp")); e=e[1]+.2; x=fade(c(0,e),.004,.012); mulai=282.5-len(x)/SR
    if i=="D41": x=fade(c(0,min(.5,w[1][1]-.05)),.004,.05)
    if i=="D33": x=fade(c(0,(w[1][2]+w[2][1])/2),.004,.06)
    if i=="D12" or i=="D25": pass
  n=int(np.ceil(len(x)/SR*24))+1; h=SR//24; v=np.array([np.sqrt((x[max(0,k*h-200):k*h+1200]**2).mean()) if k*h<len(x) else 0 for k in range(n)])
  if i=="D14": m=np.array([asli["as"][min(181,int(k/24*30))] if k/24*30<182 else 0 for k in range(n)],float)
  else:
    m=np.clip((v-.012)/max(1e-6,np.percentile(v,90)-.012),0,1)**.75; o=0; 
    for k in range(n): o=m[k] if m[k]>o else max(m[k],o*.62); m[k]=o
    k0=0
  m[-1]=0; sf.write(D/"audio/dialog"/f"{i}.wav",x,SR); t=d["teks"].replace("—","")
  tw=re.findall(r"[\w-]+",t); dur=len(x)/SR
  if i=="D14": kt=[91.4,91.75,92.1,93.87,94.1,94.4,95.88,96.15,96.45,97.0]
  else:
    wk=T[i]["kata"]; cc=np.cumsum([0]+[len(z)+1 for z in tw])/sum(len(z)+1 for z in tw); geser=(lambda z:z if z<w[3][1] else z-sela) if i=="D30" else (lambda z:z)
    kt=[round(mulai+(geser(wk[k][1]) if len(wk)==len(tw) and i not in("D30",) else (geser(wk[k][1]) if i=="D30" and k<len(wk) else cc[k]*dur)),3) for k in range(len(tw))]
  out.append(dict(kata=kt,id=i,shot=d["shot"],siapa=d["siapa"],teks=t,mulai=round(mulai,4),akhir=round(mulai+len(x)/SR,4),mulut=[round(float(q)*.85,2) for q in m]))
for a,b in zip(out,out[1:]): assert a["akhir"]<=b["mulai"]+.02,(a["id"],a["akhir"],b["mulai"])
S={s["id"]:s for s in F["shot"]}
for o in out:
  s=S[o["shot"]]
  if o["mulai"]<s["a"]-.01 or o["akhir"]>s["b"]+.01: print("lewat shot",o["id"],o["mulai"],o["akhir"],s["a"],s["b"])
cue=[]
for k,o in enumerate(out):
  nx=out[k+1]["mulai"] if k+1<len(out) else 300; stop=o["id"] in("D30","D40"); t=o["teks"]
  if o["id"]=="D14": cue+=[(91.4,92.95,"Ini, bawa aja."),(93.85,95.1,"Buat kamu, gratis."),(95.85,97.7,"Jangan lupa makan, ya.")]; continue
  if o["id"]=="D30": a=o["mulai"]; cue+=[(a,a+1.45,"Ya, kayak saya."),(a+1.5,o["akhir"],"Saya mau ngomong aja")]; continue
  e=o["akhir"] if stop else min(nx-.05,max(o["akhir"]+.35,o["mulai"]+1.1))
  if len(t)>38: w=t.split(); j=min(range(1,len(w)),key=lambda j:abs(len(" ".join(w[:j]))-len(t)/2)); t=" ".join(w[:j])+"\n"+" ".join(w[j:])
  cue.append((o["mulai"],e,t))
fmt=lambda t,k:f"{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d}{k}{int(round((t%1)*1000))%1000:03d}"
(D/"penghuni-lantai-nol.srt").write_text("\n".join(f"{i+1}\n{fmt(a,',')} --> {fmt(b,',')}\n{t}\n" for i,(a,b,t) in enumerate(cue)),encoding="utf8"); (D/"penghuni-lantai-nol.vtt").write_text("WEBVTT\n\n"+"\n".join(f"{fmt(a,'.')} --> {fmt(b,'.')}\n{t}\n" for a,b,t in cue),encoding="utf8")
(D/"film/data.js").write_text("export default "+json.dumps(dict(shot=[{k:s[k] for k in("id","a","b")} for s in F["shot"]],dialog=out,cue=cue),ensure_ascii=False),encoding="utf8"); print(len(out),"dialog",len(cue),"subtitle",{o["id"]:(o["mulai"],o["akhir"]) for o in out if o["id"] in("D30","D40","D41","D33")})
