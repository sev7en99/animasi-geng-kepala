# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Semua bunyi dan musik dibuat dari nol, lalu dicampur dengan dialog."""
import json,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve
D=Path(__file__).resolve().parent.parent; SR=48000; W=json.loads((D/"film/waktu.json").read_text()); Q=json.loads((D/"film/data.js").read_text(encoding="utf8")[15:]); K={d["id"]:d for d in Q}; N=int(W["LAMA"]*SR); R=np.random.default_rng(7)
f=lambda x,a,k,o=2:sosfilt(butter(o,a,k,fs=SR,output="sos"),x); T=lambda d:np.arange(int(d*SR))/SR; G=lambda d:R.standard_normal(int(d*SR)); nm=lambda x:x/max(1e-9,np.abs(x).max())
sfx=np.zeros((N,2)); mus=np.zeros((N,2)); dlg=np.zeros((N,2))
def t(B,w,x,g,pan=0,n=1):
  x=(nm(x) if n else x)*g; k=int(w*SR)
  if k<0 or k>=N: return
  x=x[:N-k]; B[k:k+len(x),0]+=x*np.cos((pan+1)*np.pi/4)*1.3; B[k:k+len(x),1]+=x*np.sin((pan+1)*np.pi/4)*1.3
def gema(x,d=1.6,k=.25): h=f(G(d)*np.exp(-T(d)*5/d),[250,4500],"band"); h/=np.sqrt((h**2).sum()); return np.concatenate([x,np.zeros(int(d*SR))])+k*fftconvolve(np.concatenate([x,np.zeros(int(d*SR))]),h)[:len(x)+int(d*SR)]
sap=lambda d,a,b:np.interp(T(d),[0,d],[a,b])
fase=lambda F:2*np.pi*np.cumsum(F)/SR
def guntur(d=3.2): z=T(d); return f(G(d),180,"low")*np.exp(-z/1.0)*(.6+.4*np.sin(2*np.pi*3.1*z+1))*3+f(G(d),[300,2500],"band")*np.exp(-z/.12)*1.2+f(G(d),5000,"high")*np.exp(-z/.03)
def setrum(d=.6): z=T(d); return np.sign(np.sin(fase(100+20*np.sin(z*60))))*(.5+.5*(R.random(len(z)//240+1).repeat(240)[:len(z)]))+f(G(d),2500,"high")*.6
def cekrek(): z=T(.42); a=np.zeros(len(z)); 
def tali(): 
  d=.42; z=T(d); x=f(G(d),[900,5200],"band")*np.exp(-((z-.05)/.035)**2)*.8; x+=np.sin(fase(sap(d,240,620)))*np.exp(-((z-.1)/.05)**2)*.5; x+=np.where(z>.13,np.sin(2*np.pi*165*(z-.13))*np.exp(-(z-.13)/.05),0)*1.2+np.where(z>.13,f(G(d),[600,3000],"band")*np.exp(-(z-.13)/.012),0); return x
def boing(d=.55,a=180,b=420): z=T(d); return np.sin(fase(sap(d,a,b)*(1+.12*np.sin(2*np.pi*17*z))))*np.exp(-z/.17)
def bugh(d=.5,h=68): z=T(d); return np.sin(fase(h*(1+1.4*np.exp(-z/.03))))*np.exp(-z/.11)+f(G(d),500,"low")*np.exp(-z/.04)*1.3
def plop(d=.22): z=T(d); return np.sin(fase(sap(d,260,1150)))*np.exp(-z/.04)+f(G(d),1500,"high")*np.exp(-z/.005)*.4
def siul(d,a,b): z=T(d); return np.sin(fase(sap(d,a,b)*(1+.012*np.sin(2*np.pi*6*z))))*np.minimum(1,z/.05)*np.minimum(1,(d-z)/.1)
def hoek(d=1.0): z=T(d); F=np.interp(z,[0,.12,.5,d],[70,115,92,55])*(1+.10*np.sign(np.sin(2*np.pi*27*z))); p=fase(F); x=sum(np.sin(k*p)/k**.7 for k in range(1,18)); x=f(x*(.6+.4*np.abs(np.sin(2*np.pi*13*z))),[180,1100],"band")+f(G(d),[200,1600],"band")*.35; return x*np.minimum(1,z/.03)*np.exp(-np.maximum(0,z-.45)/.18)
def langkah(): z=T(.12); return f(G(.12),900,"low")*np.exp(-z/.02)
def senar(F,d,g=1): z=T(d); x=0
def gesek(F,d,a=.05,r=.4,vib=5.4,br=1500):
  z=T(d); x=sum(np.interp((h*F*z*(1+q)+.0022*np.sin(2*np.pi*vib*z+h))%1,[0,1],[-1,1]) for h in(1,) for q in(-.004,0,.0045)); return f(x,br,"low")*np.minimum(1,z/a)*np.minimum(1,(d-z)/r)
def petik(F,d=.5): z=T(d); return (np.sin(2*np.pi*F*z)+.5*np.sin(4*np.pi*F*z)*np.exp(-z/.05)+.25*np.sin(6*np.pi*F*z)*np.exp(-z/.03))*np.exp(-z/.13)
def timpani(F=65,d=1.6): z=T(d); return np.sin(2*np.pi*F*z*(1+.04*np.exp(-z/.03)))*np.exp(-z/.45)+f(G(d),260,"low")*np.exp(-z/.05)
NT=lambda m:440*2**((m-69)/12)
def jeng(w,A=((50,57,62,65),(50,57,62,65),(49,56,61,64,68)),g=.17,jr=(0,.30,.60)):
  for j,(c,q) in enumerate(zip(A,jr)):
    d=1.9 if j==len(A)-1 else .3; x=sum(gesek(NT(m),d,.012,.25 if d<1 else 1.3,br=3200) for m in c); t(mus,w+q,gema(x),g*(1 if j<len(A)-1 else 1.25)); t(mus,w+q,timpani(),g*1.1)
# ===== musik =====
z=0.35; pola=[45,None,52,None,48,52,57,None]; i=0
while z<K["g3"]["mulai"]-.2:
  m=pola[i%8]; 
  if m: t(mus,z,petik(NT(m)),.10)
  if i%8 in(2,6): t(mus,z,petik(NT(64+(i//8%2)*3),.3)+petik(NT(60),.3),.045,.25)
  z+=.235; i+=1
def alas(a,b,A,g,br=700):
  L=b-a; n=max(1,round(L/4)); d=L/n
  for j in range(n):
    for q,m in enumerate(A[j%len(A)]): t(mus,a+j*d,gesek(NT(m),min(d+.7,W["LAMA"]-a-j*d),.7,.8,br=br),g,(-.4,.4,0,.2)[q%4])
gm=siul(max(.5,W["tP"]-K["g3"]["mulai"]),1,1); d=W["tP"]-K["g3"]["mulai"]; x=(gesek(NT(38),d,.5,.05,br=600)+gesek(NT(44),d,1.5,.05,br=900)*sap(d,0,1)+gesek(NT(50),d,2,.05,vib=9,br=1600)*sap(d,0,1.3)); t(mus,K["g3"]["mulai"],x*sap(d,.35,1),.13)
jeng(W["tP"]+.75,g=.15); alas(W["tB"]-.2,K["g5"]["mulai"]-.1,[(45,52,60),(44,53,59),(45,52,57)],.050)
z=K["g5"]["mulai"]; i=0
while z<W["R5"]-.3:
  m=[45,None,45,48,None,51,50,None][i%8]
  if m: t(mus,z,petik(NT(m)),.085)
  z+=.25; i+=1
jeng(W["R5"]+.12,g=.12); alas(W["tC"],W["tG"]+.2,[(38,45,53),(38,46,53)],.06); d=W["tL"]-W["tG"]; t(mus,W["tG"],(gesek(NT(37),d,.2,.03,br=700)+gesek(NT(43),d,.4,.03,vib=8,br=1500))*sap(d,.3,1),.12)
jeng(W["tD"]+.10,A=((50,57,62,65),(49,56,61,64,68)),jr=(0,.28),g=.12)
z=W["tK"]-.02; i=0
while z<W["tN"]-.05: t(mus,z,petik(NT([57,60,64,60,58,61,65,61][i%8]),.25)+.7*petik(NT(45),.25),.11); z+=.125; i+=1
alas(W["tN"],W["tQ"]-.1,[(45,52,57,60),(41,48,57,60),(43,50,59,62)],.05,900); jeng(W["tT"]+.05,g=.15)
# ===== suasana =====
def suasana(a,b,x,g):
  n=int((b-a)*SR); x=np.resize(x,n)*np.minimum(1,np.minimum(np.arange(n)/9600,(n-np.arange(n))/9600)); t(sfx,a,x,g)
suasana(0,W["tB"],f(G(W["tB"]),[200,900],"band")*(.6+.4*np.sin(T(W["tB"])*.9)),.018)
for w in np.arange(.5,K["g3"]["mulai"],1.9): t(sfx,w,np.concatenate([siul(.07,3300,4100),np.zeros(2000),siul(.06,3900,3400)]),.022,R.uniform(-.7,.7))
suasana(W["tB"],W["tC"],f(G(4),[1200,7000],"band"),.022)
L=W["LAMA"]-W["tC"]; z=T(L); suasana(W["tC"],W["LAMA"],np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*31*z)>0)*(np.sin(2*np.pi*1.7*z)>.1)+.5*np.sin(2*np.pi*3700*z)*(np.sin(2*np.pi*24*z)>.2)*(np.sin(2*np.pi*1.1*z+1)>.3),.012)
# ===== kejadian =====
t(sfx,.12,bugh(),.25);t(sfx,.47,bugh(h=55),.32); 
for w in(K["g3"]["kata"][2],K["g3"]["akhir"]-.5): t(sfx,w,f(guntur(2.6),300,"low"),.16)
for q in(W["tP"],W["tQ"]): t(sfx,q,guntur(),.75);t(sfx,q,setrum(),.17)
t(sfx,W["tP"]+.75,f(G(1.4),[3000,8000],"band")*np.exp(-T(1.4)/.5),.05); t(sfx,W["tJ"]-.02,siul(.6,900,240),.07); t(sfx,W["tJ"]+.60,bugh(),.55)
for q in("R1","R2","R3"): t(sfx,W[q],tali(),.36); t(sfx,W[q]+.08,boing(),.10)
t(sfx,W["R3"]+.24,tali(),.36);t(sfx,W["R5"],tali(),.48);t(sfx,W["R5"]+.05,boing(.6,320,120),.16)
d=W["tL"]-W["tG"]; z=T(d); t(sfx,W["tG"],f(G(d),110,"low")*(.4+.6*z/d)*(.6+.4*np.sin(2*np.pi*z/.45)),.42)
for w in np.arange(W["tG"],W["tL"]-.1,.45): t(sfx,w,bugh(h=60),.30)
t(sfx,W["tL"]-.05,hoek(),.55);t(sfx,W["tL"],bugh(.7,52),.5);t(sfx,W["tL"]+.15,siul(.75,380,1300),.07);t(sfx,W["tL"]+.9,siul(W["tD"]-W["tL"]-.9,1300,330),.07);t(sfx,W["tD"],bugh(.6,58),.6);t(sfx,W["tD"]+.05,boing(.7,150,300),.13)
for i in range(26): t(sfx,W["tL"]+.55+R.uniform(0,1.0),langkah(),R.uniform(.03,.10),R.uniform(-.8,.8))
t(sfx,W["tS"],plop(),.42);t(sfx,W["tS"]+.02,tali(),.16)
for i in range(22): t(sfx,W["tK"]+.05+i*.083,langkah(),.17*(1-i/30),(-1)**i*.5)
for i in range(5):
  w=W["tK"]+.5+i*.52
  if w<W["tN"]: t(sfx,w,boing(.35,160,330),.12,.2*i);t(sfx,w+.50,bugh(.3,75),.22*(1-i*.15),.2*i)
T0=K["n4"]["mulai"]+.7
for i in range(7): t(sfx,T0+(W["tQ"]-T0)/7*(i+.97),bugh(.3,80),.05+.022*i,-.4)
t(sfx,W["tQ"]+.8,f(G(1.4),[3000,8000],"band")*np.exp(-T(1.4)/.5),.05)
# ===== dialog =====
LV=dict(N=1.0,G=1.05,T=.9,P=1,E=1.1,U=.95); PN=dict(N=0,G=-.05,T=.15,P=-.12,E=.18,U=.1); kunci=np.zeros(N)
for d in Q:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); x=f(x,75,"high"); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.tanh(x*(.15/r)*LV[d["siapa"]]*1.35)/1.2
  luar=d["id"] in("n3","t2","e3","g8","u2","n4","n5"); y=gema(x,1.8 if d["siapa"]=="N" else(1.2 if luar else .5),.20 if d["siapa"]=="N" else(.10 if luar else .06)); t(dlg,d["mulai"],y,1,PN[d["siapa"]],0); k=int(d["mulai"]*SR); kunci[k:k+len(x)]=1
h=np.hanning(int(.35*SR)); h/=h.sum(); dk=1-.52*np.clip(fftconvolve(kunci,h,"same"),0,1); mix=dlg+sfx*(1-.35*(1-dk)/.52)[:,None]+mus*1.35*dk[:,None]; e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
pk=maximum_filter1d(np.abs(mix).max(1),480); gn=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-6)),480); mix*=gn[:,None]
sf.write(D/"audio/mix.wav",mix,SR); q=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); m=kunci>0; print("dialog",q(dlg[m]),"musik+bunyi di bawah dialog",q((mix-dlg*gn[:,None])[m]),"puncak",round(np.abs(mix).max(),2),"lama",round(N/SR,2))
