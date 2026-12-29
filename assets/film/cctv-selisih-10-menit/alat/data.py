"""Rakit data film: waktu dialog, jeda napas, gerak mulut 60 Hz (rapat di m/b/p), subtitle SRT/VTT, dan film/data.js."""
import json,re,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly
D=Path(__file__).resolve().parent.parent; F=json.loads((D/"film.json").read_text(encoding="utf8")); T=json.loads((D/"suara/take.json").read_text(encoding="utf8")); (D/"audio/dialog").mkdir(parents=True,exist_ok=True); SR=48000
JEDA={"D11":{0:.35},"D15":{3:.55},"D21":{},"D39":{2:.35},"D44":{0:.35,2:.40},"D49":{0:.45},"D50":{0:.40},"D56":{0:.38,3:.28},"D58":{1:.30},"D60":{0:.42},"D31":{1:.18,3:.25},"D06":{0:.25},"D05":{0:.35},"D36":{1:.25},"D41":{1:.15},"D42":{2:.20},"D02":{0:.25},"D14":{0:.35},"D34":{0:.25},"D51":{0:.12},"D29":{},"D04":{4:.15}}
MULAI={"D24":252.27,"D13":142.35,"D17":192.1,"D45":351.5}
def fade(x,a=.006,b=.02): a,b=min(len(x)//2,int(a*SR)),min(len(x)//2,int(b*SR)); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[len(x)-b:]*=np.linspace(1,0,b); return x
def lembah(x,a,b):
  a,b=int(a*SR),int(b*SR); 
  if b-a<960: a,b=max(0,a-960),min(len(x),b+960)
  h=240; e=[np.abs(x[i:i+h]).mean() for i in range(a,max(a+1,b-h),h)]; return a+int(np.argmin(e))*h+h//2
out=[]
for d in F["dialog"]:
  i=d["id"]; x,s=sf.read(D/"suara"/f"{i}.wav"); x=resample_poly(x,SR,s) if s!=SR else x; w=[list(v) for v in T[i]["kata"]]; t0=MULAI.get(i,d["a"]); sela=dict(JEDA.get(i,{}))
  if i=="D27":
    k=[re.sub(r"[^a-z]","",v[0].lower()) for v in w]; a=k.index("tiga") if "tiga" in k else len(w)-3; sela={a-1:262.72-t0-w[a][1],a:max(0,263.62-262.72-(w[a+1][1]-w[a][1])),a+1:max(0,264.5-263.62-(w[a+2][1]-w[a+1][1]))}
  P=[];mulai=0;geser=0
  for n in range(len(w)):
    w[n][1]+=geser; w[n][2]+=geser
    if n in sela and n<len(w)-1: c=lembah(x,w[n][2]-geser,w[n+1][1]-geser); P+=[fade(x[mulai:c]),np.zeros(int(sela[n]*SR))]; mulai=c; geser+=int(sela[n]*SR)/SR
  P.append(fade(x[mulai:])); x=np.concatenate(P); n=int(np.ceil(len(x)/SR*60))+2; h=SR//60
  v=np.array([np.sqrt((x[max(0,k*h-300):k*h+900]**2).mean()) if k*h<len(x) else 0 for k in range(n)]); m=np.clip((v-.010)/max(1e-6,np.percentile(v[v>.004],88)-.010),0,1)**.72; o=0
  for k in range(n): o=m[k] if m[k]>o else max(m[k],o*.80); m[k]=o
  for a,b,c in [(q[1],q[2],q[0].lower()) for q in w]:
    L=re.sub(r"[^a-z]","",c)
    for j,ch in enumerate(L):
      if ch in "mbp": z=(a+(b-a)*(j+.35)/max(1,len(L)))*60; m*=1-.88*np.exp(-((np.arange(n)-z)/2.0)**2)
  m[-1]=0; sf.write(D/"audio/dialog"/f"{i}.wav",x,SR); t=d["teks"].replace("—",""); tw=re.findall(r"[\w-]+",t); dur=len(x)/SR; cc=np.cumsum([0]+[len(z)+1 for z in tw])/sum(len(z)+1 for z in tw); kt=[round(t0+(w[k][1] if len(w)==len(tw) else cc[k]*dur),3) for k in range(len(tw))]
  out.append(dict(id=i,shot=d["shot"],siapa=d["siapa"],suara=d["suara"],teks=d["teks"],mulai=round(t0,4),akhir=round(t0+dur,4),kata=kt,mulut=[round(float(q)*.9,2) for q in m])); 
  if t0+dur>d["b"]+.05: print("lewat jendela",i,round(t0+dur,2),d["b"])
for a,b in zip(out,out[1:]):
  if a["akhir"]>b["mulai"]: print("bertumpuk",a["id"],b["id"],round(a["akhir"]-b["mulai"],2))
cue=[]; utama=list(out)
for i,w,t0,f,mx in(("X3","B",366.28,"NB_1",.75),("X1","A",373.25,"TA_1",.90),("X2","B",375.75,"TB_3",.95)):
  x,s=sf.read(str(D/"_kerja"/f"mentah/{f}.wav")); x=resample_poly(x,SR,s); on=np.where(np.abs(x)>.02)[0]; x=x[max(0,on[0]-480):][:int(mx*SR)]; x=fade(x,.01,.12); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.clip(x*.055/r,-.9,.9); n=int(len(x)/800)+2; v=np.array([np.sqrt((x[k*800:k*800+1200]**2).mean()) if k*800<len(x) else 0 for k in range(n)]); m=np.clip(v/max(1e-6,v.max()),0,1)**.7*.5; m[-1]=0; sf.write(D/"audio/dialog"/f"{i}.wav",x,SR); out.append(dict(id=i,shot="",siapa=w,suara=w,teks="",mulai=t0,akhir=round(t0+len(x)/SR,3),kata=[t0],mulut=[round(float(q),2) for q in m]))
for k,o in enumerate(utama):
  nx=utama[k+1]["mulai"] if k+1<len(utama) else 416; e=min(nx-.04,max(o["akhir"]+.35,o["mulai"]+1.0)); t=o["teks"]
  if o["id"]=="D27": a=o["mulai"]; cue+=[(a,262.6,"Denger kulkasnya. Bentar lagi mati."),(262.72,263.58,"Tiga…"),(263.62,264.46,"dua…"),(264.5,265.3,"satu.")]; continue
  if len(t)>40: q=t.split(); j=min(range(1,len(q)),key=lambda j:abs(len(" ".join(q[:j]))-len(t)/2)-(6 if q[j-1][-1] in ".,?" else 0)); t=" ".join(q[:j])+"\n"+" ".join(q[j:])
  cue.append((o["mulai"],e,t))
fmt=lambda t,k:f"{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d}{k}{int(round((t%1)*1000))%1000:03d}"
(D/"cctv-selisih-10-menit.srt").write_text("\n".join(f"{i+1}\n{fmt(a,',')} --> {fmt(b,',')}\n{t}\n" for i,(a,b,t) in enumerate(cue)),encoding="utf8"); (D/"cctv-selisih-10-menit.vtt").write_text("WEBVTT\n\n"+"\n".join(f"{fmt(a,'.')} --> {fmt(b,'.')}\n{t}\n" for a,b,t in cue),encoding="utf8")
(D/"film/data.js").write_text("export default "+json.dumps(dict(shot=[{k:s[k] for k in("id","a","b")} for s in F["shot"]],dialog=out,cue=cue),ensure_ascii=False),encoding="utf8"); print(len(out),"dialog",len(cue),"subtitle; baris terpanjang",max(len(q) for c in cue for q in c[2].split("\n")))
print({o["id"]:o["kata"] for o in out if o["id"] in("D22","D27","D39","D56","D60")})
