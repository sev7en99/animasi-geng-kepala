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
# ===== musik: ukulele kroncong ringan (sekarang), piano tua (1950) =====
def uke(m,d=.35): z=T(d); F=NT(m); return sum(np.sin(2*np.pi*F*h*z)/h**1.3*np.exp(-z*(7+4*h)) for h in range(1,7))+f(G(d),[1500,5000],"band")*np.exp(-z/.004)*.25
def piano(m,d=.6): z=T(d); F=NT(m); return sum(np.sin(2*np.pi*F*h*(1+.0004*h*h)*z+h)/h**1.1*np.exp(-z*(4+2.2*h)) for h in range(1,8))+.5*np.sin(2*np.pi*F*1.006*z)*np.exp(-z*5)
def bas(m,d=.4): z=T(d); return np.sin(2*np.pi*NT(m)*z)*np.exp(-z/.16)+.3*np.sin(4*np.pi*NT(m)*z)*np.exp(-z/.08)
AK=[(48,(60,64,67,72)),(45,(57,60,64,69)),(41,(57,60,65,69)),(43,(59,62,67,71))]
def ceria(a,b,g=1,ket=.27):
  z=a; i=0
  while z<b-.15:
    B,c=AK[(i//8)%4]; k=i%8
    if k in(0,4): t(mus,z,bas(B if k==0 else B+7-(12 if B>44 else 0)),.13*g)
    if k%2: 
      for q,m in enumerate(c): t(mus,z+q*.008,uke(m,.22),.030*g,.25)
    else: t(mus,z,uke(c[(i//2)%4]+12,.4),.052*g,-.25)
    z+=ket*(1.12 if k%2==0 else .88); i+=1
AT=[(45,(57,60,64)),(38,(57,62,65)),(40,(56,59,64)),(45,(57,60,64))]
def tua(a,b,g=1,ket=.34):
  z=a; i=0
  while z<b-.2:
    B,c=AT[(i//6)%4]; k=i%6
    if k==0: t(mus,z,f(piano(B),2600,"low"),.12*g,-.2)
    elif k in(2,4): 
      for m in c: t(mus,z,f(piano(m,.35),2600,"low"),.034*g,.2)
    if k in(0,3,5): t(mus,z,f(piano(c[(i//3)%3]+12,.6),3000,"low"),.055*g,.1)
    z+=ket; i+=1
a=lambda i:K[i]["mulai"]; b=lambda i:K[i]["akhir"]
ceria(.1,W["tP"]-.45); ceria(a("e1")-.1,W["tB"]-.1,.8)
tua(W["tB"]+.75,W["tC"]-.1); ceria(W["tC"]+.05,W["tS"]-.5); ceria(a("t5"),W["tD"],.9)
ceria(W["tD"]+.1,W["tMn"]-.1,.7); ceria(W["tK"],W["LAMA"]-.9,1.15,.19)
for q,m in enumerate((60,64,67,72,76)): t(mus,W["LAMA"]-.95+q*.012,uke(m,.9),.07)
# ===== suasana =====
def suasana(a,b,x,g):
  n=int((b-a)*SR); x=np.resize(x,n)*np.minimum(1,np.minimum(np.arange(n)/9600,(n-np.arange(n))/9600)); t(sfx,a,x,g)
for p,q in((0,W["tB"]),(W["tC"],W["LAMA"])):
  suasana(p,q,f(G(q-p),[200,900],"band"),.012)
  for w in np.arange(p+.6,q-.3,2.3): t(sfx,w,np.concatenate([siul(.07,3300,4100),np.zeros(2000),siul(.06,3900,3400)]),.014,R.uniform(-.7,.7))
d=W["tC"]-W["tB"]; n=int(d*SR); kr=np.zeros(n); kr[R.integers(0,n,int(d*22))]=R.uniform(-1,1,int(d*22)); suasana(W["tB"],W["tC"],f(kr,[800,6000],"band"),.045); suasana(W["tB"],W["tC"],f(G(d),[250,700],"band")*(.5+.5*np.sin(T(d)*5.1)*np.sin(T(d)*3.3)),.016)
# ===== kejadian =====
def snip(k=1.):
  z=T(.34); x=f(G(.34),[2200,9500],"band")*(np.interp(z,[0,.02,.10,.12],[0,.35,.7,0])); x+=np.where(z>.10,(np.sin(2*np.pi*3150*k*z)+.7*np.sin(2*np.pi*4730*k*z)+.5*np.sin(2*np.pi*6900*k*z))*np.exp(-(z-.10)/.035),0)*.9; return x
def buka(): z=T(.2); return f(G(.2),[2500,8000],"band")*np.exp(-((z-.08)/.05)**2)+.25*np.sin(2*np.pi*2600*z)*np.exp(-z/.05)
def kertas(d=.35): z=T(d); return f(G(d),[1200,7500],"band")*(.4+.6*np.abs(np.sin(2*np.pi*11*z+2*np.sin(9*z))))*np.sin(np.pi*z/d)
def wus(d=.4,a=300,b=2400): z=T(d); x=f(G(d),[a,b],"band"); return x*np.sin(np.pi*z/d)**2
def ting(F=1568,d=.9): z=T(d); return (np.sin(2*np.pi*F*z)+.4*np.sin(2*np.pi*F*2.76*z)*np.exp(-z/.1))*np.exp(-z/.25)
def derit(d=.55): z=T(d); return f(np.sign(np.sin(fase(sap(d,95,210)*(1+.15*np.sin(2*np.pi*9*z))))),[400,2600],"band")*np.sin(np.pi*z/d)
for q,k in((W["tP"],1),(W["tU"],.95),(W["tS"],.72)): t(sfx,q-.52,buka(),.13); t(sfx,q-.11,snip(k),.55); t(sfx,q+.03,kertas(.3),.12)
t(sfx,W["tP"]+.12,boing(),.10); t(sfx,W["tS"]-.75,wus(.55),.20); t(sfx,W["tS"],bugh(),.35); t(sfx,W["tS"]+.18,wus(.4,2000,300) if 0 else wus(.4),.14)
i=0
for q in np.arange(W["tB"]+.1,W["tKas"],.349):
  if q>K["t1"]["mulai"]-.9 and q<a("t2"): t(sfx,q,snip(1.05),.045,.3)
t(sfx,W["tB"]+.10,bugh(),.28); t(sfx,W["tB"]+.35,bugh(h=55),.34)
t(sfx,W["tKas"]+.10,derit(),.10); t(sfx,W["tKas"]+.62,bugh(.4,90),.20); t(sfx,W["tKas"]+.78,siul(.5,900,320),.07)
for i in range(16): t(sfx,W["tH"]+i*.14,kertas(.25),R.uniform(.03,.07),R.uniform(-.8,.8))
for i in range(3): t(sfx,W["tNaik"]+.10+i*.16,siul(.30,380+i*120,900+i*260),.085,(i-1)*.5); t(sfx,W["tNaik"]+.36+i*.16,ting(988*2**(i/6),.5),.07,(i-1)*.5)
t(sfx,W["tKor"],wus(.55),.24); t(sfx,W["tKor"]+.46,bugh(.4,80),.30); t(sfx,W["tM"]-.05,wus(.3),.14)
w=K["t4"]["kata"][5]-.15; t(sfx,w,plop(),.22); t(sfx,w+.12,ting(1318),.07)
w=K["t6"]["kata"][2]-.10; t(sfx,w,wus(.55),.17); t(sfx,w+.42,ting(1760),.08)
t(sfx,a("t5"),ting(1568,.6),.06,-.4); t(sfx,K["t7"]["kata"][7],ting(784,.5),.07); t(sfx,K["t7"]["kata"][8]+.35,ting(1568,.6),.07)
for i in range(3): t(sfx,a("b2")+.38+i*.40,bugh(.2,95),.10,.3)
for i,m in enumerate((72,76,79,84)): t(sfx,a("b2")+i*.07,ting(NT(m),.4),.05,.3)
# jeda "duit mainan": musik mati, jreng
t(sfx,W["tMn"]+.12,boing(.6,320,120),.17); t(sfx,W["tMn"]+.42,siul(.5,1100,300),.06)
for w,p in((W["tK"]+.03,0),(W["tK"]+.33,.2)):
  for i in range(12): t(sfx,w+i*.105,langkah(),.17*(1-i/18),p-i*.09)
t(sfx,W["tK"],wus(.5),.20); t(sfx,W["tT"]+.05,bugh(),.28); t(sfx,W["tT"]+.25,bugh(h=55),.32); t(sfx,W["tT"]+.27,snip(),.2)
# ===== dialog =====
LV=dict(R=.95,E=1.1,T=.95,N=1.0,D=1.05,L=.92,B=.95); PN=dict(R=.0,E=-.18,T=-.1,N=-.12,D=.12,L=.16,B=.2); kunci=np.zeros(N)
for d in Q:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); x=f(x,75,"high"); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.tanh(x*(.15/r)*LV[d["siapa"]]*1.35)/1.2
  dalam=W["tB"]<d["mulai"]<W["tC"]; y=gema(x,1.1 if dalam else .5,.10 if dalam and d["siapa"]!="T" else .05); t(dlg,d["mulai"],y,1,PN[d["siapa"]],0); k=int(d["mulai"]*SR); kunci[k:k+len(x)]=1
h=np.hanning(int(.35*SR)); h/=h.sum(); dk=1-.52*np.clip(fftconvolve(kunci,h,"same"),0,1); mix=dlg+sfx*(1-.35*(1-dk)/.52)[:,None]+mus*1.35*dk[:,None]; e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
pk=maximum_filter1d(np.abs(mix).max(1),480); gn=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-6)),480); mix*=gn[:,None]
sf.write(D/"audio/mix.wav",mix,SR); q=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); m=kunci>0; print("dialog",q(dlg[m]),"musik+bunyi di bawah dialog",q((mix-dlg*gn[:,None])[m]),"puncak",round(np.abs(mix).max(),2),"lama",round(N/SR,2))
