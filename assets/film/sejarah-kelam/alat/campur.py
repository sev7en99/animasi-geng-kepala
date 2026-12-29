# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Semua bunyi dan musik dibuat dari nol, lalu dicampur dengan dialog."""
import sys,json,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve
D=Path(__file__).resolve().parent.parent; SR=48000; ID=sys.argv[1]; W=json.loads((D/f"film/waktu-{ID}.json").read_text()); Q=json.loads((D/f"film/data-{ID}.js").read_text(encoding="utf8")[15:]); K={d["id"]:d for d in Q}; N=int(W["LAMA"]*SR); R=np.random.default_rng(7)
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
# ===== alat musik =====
def pizz(m,d=.32): z=T(d); F=NT(m); return sum(np.sin(2*np.pi*F*h*z)/h**1.5*np.exp(-z*(9+5*h)) for h in range(1,7))+f(G(d),[300,1800],"band")*np.exp(-z/.006)*.3
def uke(m,d=.35): z=T(d); F=NT(m); return sum(np.sin(2*np.pi*F*h*z)/h**1.3*np.exp(-z*(7+4*h)) for h in range(1,7))+f(G(d),[1500,5000],"band")*np.exp(-z/.004)*.25
def bas(m,d=.4): z=T(d); return np.sin(2*np.pi*NT(m)*z)*np.exp(-z/.16)+.3*np.sin(4*np.pi*NT(m)*z)*np.exp(-z/.08)
def clar(m,d=.4): z=T(d); F=NT(m)*(1+.004*np.sin(2*np.pi*5*z)*np.minimum(1,z/.2)); p=fase(F); return sum(np.sin(h*p)/h**1.25 for h in(1,3,5,7))*np.minimum(1,z/.02)*np.minimum(1,(d-z)/.06)
def tik(): z=T(.05); return f(G(.05),5000,"high")*np.exp(-z/.008)
def kick(): z=T(.22); return np.sin(fase(52+90*np.exp(-z/.02)))*np.exp(-z/.07)
def snare(): z=T(.14); return f(G(.14),[900,7000],"band")*np.exp(-z/.035)+.5*np.sin(2*np.pi*190*z)*np.exp(-z/.03)
def trom(m,d=.4): z=T(d); p=fase(NT(m)*(1+.003*np.sin(2*np.pi*5.5*z))); return f(sum(np.sin(h*p)/h**.8 for h in range(1,10)),2600,"low")*np.minimum(1,z/.03)*np.minimum(1,(d-z)/.08)
a=lambda i:K[i]["mulai"]; b=lambda i:K[i]["akhir"]
def riser(p,q,g=.10,lo=45):
  d=q-p; z=T(d); u=z/d; t(mus,p,(gesek(NT(lo),d,.2,.03,br=1200)+gesek(NT(lo+6),d,.3,.03,vib=8,br=2600)+f(G(d),[1200,6000],"band")*.35)*(.12+u**2),g); t(mus,p,np.sin(fase(sap(d,180,760)))*(.05+u**2)*.5,g*.35)
def bum(w,g=.34): t(sfx,w,gema(bugh(.7,48),1.4,.35),g); t(mus,w,timpani(55,1.8),.16)
def wus(w,g=.07,d=.30): z=T(d); t(sfx,w-d*.55,f(G(d),[500,5000],"band")*np.sin(np.pi*z/d)**2,g)
def det(p,q,g=.16,k0=.62,k1=.34):
  z=p
  while z<q-.12: t(sfx,z,bugh(.2,58),g); t(sfx,z+.13,bugh(.2,50),g*.6); z+=k0+(k1-k0)*(z-p)/(q-p)
# lari: denyut cepat ala film kejar-kejaran
def suasana(p,q,x,g):
  n=int((q-p)*SR); x=np.resize(x,n)*np.minimum(1,np.minimum(np.arange(n)/9600,(n-np.arange(n))/9600)); t(sfx,p,x,g)
L0=W["LAMA"]; J=W["tJud"]
def dron(p,q,A,g=.05,br=420):
  d=q-p; z=T(d); x=sum(gesek(NT(m),d,1.2,.5,vib=.4+.1*k,br=br) for k,m in enumerate(A)); t(mus,p,x*(1+.3*np.sin(2*np.pi*.23*z)),g)
def jantung(p,q,k0=.95,k1=.95,g=.20):
  z=p
  while z<q-.2: t(sfx,z,bugh(.24,46),g); t(sfx,z+.17,bugh(.22,40),g*.62); z+=k0+(k1-k0)*(z-p)/(q-p)
def piano(m,d=3.2): z=T(d); F=NT(m); return sum(np.sin(2*np.pi*F*h*(1+.0004*h*h)*z)/h**1.25*np.exp(-z*(.9+.55*h)) for h in range(1,9))+f(G(d),900,"low")*np.exp(-z/.012)*.4
def P(w,m,g=.10,pan=0): t(mus,w,gema(piano(m),2.6,.30),g,pan)
def gesekT(p,d,m,g=.05): z=T(d); t(mus,p,gema(gesek(NT(m),d,.02,.4,vib=7,br=5200)+gesek(NT(m+1),d,.02,.4,vib=6.1,br=5200),1.8,.3)[:int((d+1.8)*SR)],g)
def dering(d=.72): z=T(d); am=.35+.65*(np.sin(2*np.pi*22*z)>0); x=sum(np.sin(2*np.pi*F*z)/k for k,F in enumerate((1180,1495,2360,3010,4120),1)); return x*am*np.minimum(1,z/.004)*np.minimum(1,(d-z)/.08)+f(G(d),[2500,7000],"band")*am*.10
def ketuk(): z=T(.5); return np.sin(fase(92*(1+.8*np.exp(-z/.012))))*np.exp(-z/.07)*1.2+f(G(.5),[180,1500],"band")*np.exp(-z/.028)
def tik2(k=0): z=T(.09); return f(G(.09),[1400,7500],"band")*np.exp(-z/.007)+.6*np.sin(2*np.pi*(210+30*k)*z)*np.exp(-z/.014)
def topi(): z=T(.3); return f(G(.3),[250,2600],"band")*np.exp(-z/.03)+np.sin(2*np.pi*120*z)*np.exp(-z/.04)*.7
def logam(F=900): z=T(1.6); return sum(np.sin(2*np.pi*F*q*z)*np.exp(-z*(3+2*k)) for k,q in enumerate((1,2.76,5.4,8.9)))
def ketikan(s,w):
  for i,c in enumerate(s):
    if c!=" " and i%2==0: t(sfx,w+i*.035,tik2(i%3),.055,.15*np.sin(i))
desis=f(G(L0),[300,6500],"band"); t(sfx,0,desis*(.8+.2*np.sin(T(L0)*.9)),.006)
for w in R.random(46)*J: t(sfx,w,f(G(.02),2500,"high")*np.exp(-T(.02)/.002),.02*R.random()+.006,R.random()-.5)
# ===== bunyi tambahan =====
def jangkrik(p,q,g=.010): z=T(q-p); suasana(p,q,np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*31*z)>0)*(np.sin(2*np.pi*1.7*z)>.1)+.5*np.sin(2*np.pi*3700*z)*(np.sin(2*np.pi*24*z)>.2)*(np.sin(2*np.pi*1.1*z+1)>.3),g)
def ledak(d=2.6): z=T(d); return f(G(d),260,"low")*np.exp(-z/.5)*2.5+f(G(d),[200,3000],"band")*np.exp(-z/.18)*1.2+np.sin(fase(44*(1+1.5*np.exp(-z/.05))))*np.exp(-z/.35)*1.4
def ombakS(p,q,g=.05): z=T(q-p); suasana(p,q,f(G(q-p),[120,900],"band")*(.45+.4*np.sin(2*np.pi*.17*z)+.2*np.sin(2*np.pi*.29*z+1)),g)
def anginS(p,q,g=.035): z=T(q-p); suasana(p,q,f(G(q-p),[250,900],"band")*(.6+.4*np.sin(2*np.pi*.23*z)),g)
def hujanS(p,q,g=.05): suasana(p,q,f(G(q-p),[900,7500],"band"),g)
def relS(p,q,g=.12,k=.62):
  z=p
  while z<q-.1:
    for d,v in((0,1),(.11,.8)): t(sfx,z+d,f(G(.13),[130,1100],"band")*np.exp(-T(.13)/.022)+np.sin(2*np.pi*70*T(.13))*np.exp(-T(.13)/.03),g*v)
    z+=k
  suasana(p,q,f(G(q-p),170,"low"),g*.5)
def uapL(p,q,g=.045,k=.31):
  z=p; i=0
  while z<q-.2: t(sfx,z,f(G(.24),[250,1700],"band")*np.hanning(int(.24*SR)),g*(1 if i%4==0 else .65)); z+=k; i+=1
def sirene(p,q,g=.06):
  z=p
  while z<q-.3: u=T(.62); t(sfx,z,np.sign(np.sin(2*np.pi*430*u))*.4*np.minimum(1,u/.02)*np.minimum(1,(.62-u)/.05)+np.sin(2*np.pi*860*u)*.3*np.minimum(1,(.62-u)/.05),g); z+=.90
def terompet(w,d=1.7,F=92,g=.16): z=T(d); x=f(sum(np.sin(2*np.pi*F*h*z+.3*h)/h**.7 for h in range(1,14)),1300,"low")*np.minimum(1,z/.12)*np.minimum(1,(d-z)/.3); t(sfx,w,gema(x,2.4,.35),g)
def gores(w,d=.30,g=.07): z=T(d); t(sfx,w,f(G(d),[1200,6500],"band")*(.5+.5*np.sign(np.sin(2*np.pi*46*z)))*np.hanning(len(z)),g)
def gesekPintu(w,d=.55,g=.16): z=T(d); t(sfx,w,gema(f(G(d),[150,1300],"band")*(.6+.4*np.sin(2*np.pi*23*z))*np.minimum(1,z/.06)*np.minimum(1,(d-z)/.05),1.0,.2),g)
def banting(w,g=.5): t(sfx,w,gema(ketuk()+f(G(.5),[250,3500],"band")*np.exp(-T(.5)/.05)+.35*logam(310)[:int(.5*SR)],1.3,.28),g)
def goresPena(p,q,g=.035):
  z=p; i=0
  while z<q-.1:
    if i%9<7: t(sfx,z,f(G(.08),[2000,7000],"band")*np.hanning(int(.08*SR)),g)
    z+=.09; i+=1
def pisau(w,g=.16): z=T(1.1); t(sfx,w,gema(logam(2350)[:int(1.1*SR)]*.8+f(G(1.1),[3000,9000],"band")*np.exp(-z/.12),1.8,.3),g)
def tebas(w): t(sfx,w-.10,f(G(.22),[900,8000],"band")*np.hanning(int(.22*SR)),.26); bum(w+.02,.46)
def apiS(p,q,g=.07):
  suasana(p,q,f(G(q-p),[60,700],"band"),g)
  for w in p+R.random(int((q-p)*16))*(q-p): t(sfx,w,f(G(.03),1800,"high")*np.exp(-T(.03)/.004),.05*R.random()+.02,R.random()-.5)
def langkahK(p,q,k=.52,g=.10):
  z=p; i=0
  while z<q-.05: t(sfx,z,gema(topi(),.9,.2),g*(1 if i%2 else .8),.1*(-1)**i); z+=k; i+=1
def sinen(p,q,m,g=.05): 
  for k,x in enumerate(m): t(mus,p,gesek(NT(x),q-p,1.0,1.2,br=1500),g*.7,(-.4,.4,0,.2)[k%4])
wk=lambda i,k:K[i]["kata"][min(k,len(K[i]["kata"])-1)]; X=lambda n:W[n]
def lagu(p,M,l=.72,g=.085):
  for k,m in enumerate(M):
    if m: P(p+k*l,m,g,.2*np.sin(k*2))
P(.10,33,.16); jantung(.15,a("n1")+.1,1.0,.95,.18)
if ID=="mochtar2":
  dron(0,X("tTang"),(33,39),.09,320); goresPena(.7,b("n1")-.6); P(1.8,57,.07); P(3.2,56,.07); bum(b("n1")-.35,.24)
  banting(X("tTang")-.02,.5); langkahK(X("tTang")+.1,X("tBuah"),.50,.12); dron(X("tTang"),X("tS"),(33,40),.09,420); ketikan("OKTOBER 1944",X("tTang")+.15); lagu(X("tTang")+1,(45,None,44,None,41,None,40),.8,.10)
  riser(X("tS")-.4,a("s1"),.10,46); banting(a("s1")-.03,.62); P(a("s1"),29,.2); jantung(a("s1")+.5,X("tSel"),.8,.95,.18); dron(X("tM1"),X("tSel"),(38,45),.06,500)
  anginS(X("tSel"),X("tTawar"),.03); dron(X("tSel"),X("tTawar"),(31,37),.10,300); lagu(X("tSel")+.4,(57,None,56,None,53),.7,.07)
  for i in range(3): banting(X("tArief")-.95+i*.28,.30)
  t(sfx,X("tArief")+.02,logam(1900),.09); P(X("tArief")+.05,28,.2); bum(X("tArief")+1.7,.3)
  langkahK(X("tTawar")+.4,X("tTawar")+1.5,.55,.08); dron(X("tTawar"),X("tKeluar"),(33,40,48),.07,600); lagu(X("tM2"),(57,60,64,None,62,60,57),.62,.075); goresPena(X("tTeken")+.1,X("tKeluar")-.1,.05); bum(X("tTeken"),.2)
  langkahK(X("tKeluar"),X("tDia"),.36,.08); sinen(X("tKeluar"),X("tPan"),(45,52,57,60),.10); lagu(X("tKeluar")+.2,(69,67,64,60,None,57,None,52),.62,.09); banting(X("tDia")-.05,.45)
  ombakS(X("tPan"),X("tTebas"),.075); anginS(X("tPan"),X("tTebas"),.03); dron(X("tPan"),X("tTebas"),(33,34),.09,330); ketikan("3 JULI 1945",X("tPan")+.75); pisau(X("tPed")+.1); jantung(X("tPan")+.8,X("tTebas")-.1,1.0,.5,.22); riser(X("tPed"),X("tTebas"),.14,44)
  tebas(X("tTebas")); sinen(X("tBen"),X("tMak")+.6,(48,55,60,64),.12); lagu(X("tBen")+.05,(60,64,67,72),.42,.11)
  anginS(X("tMak"),X("tBot"),.045); lagu(X("tMak")+.3,(57,None,60,None,59,None,52,None,57,None,53),.55,.085); sinen(X("tMak"),X("tBot"),(45,52),.08); bum(X("tNis"),.2)
  dron(X("tBot"),X("tJud"),(33,34,40),.10,420)
  for z in np.arange(X("tBot")+.1,X("tJud")-.3,.5): t(mus,z,timpani(49,1.0),.12); t(mus,z+.25,timpani(49,.6),.05)
  bum(X("tBay"),.36); P(X("tBay"),31,.16)
if ID=="banda":
  dron(0,X("tPul"),(33,40),.08,360)
  for i in range(5): t(sfx,.35+i*.72,logam(1500+90*i),.035*(1-i*.13),.3)
  ombakS(X("tPul"),X("tPala"),.07); sinen(X("tPul"),X("tHab"),(45,52,57),.08); lagu(X("tPul")+.2,(69,67,64),.6,.07); bum(X("tHab"),.4); P(X("tHab"),29,.2)
  for i in range(14): t(sfx,X("tHab")+i*.05,topi(),.05,.5*np.sin(i))
  t(sfx,X("tPala")+.08,gema(plop()+ketuk()[:int(.22*SR)]*.4,.8,.2),.25); P(X("tPala")+.3,45,.14); dron(X("tPala"),X("tVoc"),(33,39),.07,380); lagu(X("tKem")+.3,(57,58,57,58,61,None),.62,.06)
  for i in range(46): t(sfx,X("tEro")+i*.022,logam(2600+230*(i%7))[:int(.35*SR)],.022,.4*np.sin(i))
  jangkrik(X("tVoc"),X("tArm"),.008); dron(X("tVoc"),X("tArm"),(38,45),.07,500); lagu(X("tVoc")+.2,(57,None,53,None,52),.6,.075); bum(wk("o1",5)-.05,.3); riser(X("tArm")-1,X("tArm"),.08,43)
  ombakS(X("tArm"),X("tKan"),.09); dron(X("tArm"),X("tKan"),(31,38,43),.12,460)
  for z in np.arange(X("tArm")+.1,X("tC"),.62): t(mus,z,timpani(46,1.3),.17); t(mus,z+.42,timpani(46,.6),.08)
  ketikan("TAHUN 1621",X("tArm")+.25); ketikan("JAN PIETERSZOON COEN",X("tC")+.15); bum(wk("c1",2)-.05,.26); lagu(X("tC")+.4,(45,None,46,None,45),.7,.09)
  anginS(X("tKan"),X("tTeb"),.035); jangkrik(X("tKan"),X("tPcg"),.009); dron(X("tKan"),X("tTeb"),(33,34),.09,320); langkahK(X("tKan"),X("tKan")+2.6,.46,.09); pisau(X("tPcg")+.1); pisau(X("tPcg")+.28,.12); jantung(X("tKan")+.6,X("tTeb")-.1,.95,.45,.22); riser(X("tPcg"),X("tTeb"),.14,45); tebas(X("tTeb"))
  apiS(X("tApi"),X("tTbg"),.11); sinen(X("tApi"),X("tTbg"),(45,51,56),.10); lagu(X("tApi")+.2,(68,69,68,64,63,57,None,56),.55,.08); langkahK(X("tGun"),X("tTbg"),.18,.05)
  anginS(X("tTbg"),X("tJml"),.09); ombakS(X("tTbg"),X("tJml"),.08); P(X("tTbg")+.2,45,.14); P(X("tTbg")+1.5,41,.14); dron(X("tTbg"),X("tTkr"),(33,40),.08,350); ombakS(X("tJml"),X("tTkr"),.05)
  for i in range(27): t(sfx,wk("n8",3)+i*.045,tik2(i%3),.05,.4*np.sin(i))
  P(wk("n8",3)+1.35,28,.22); bum(wk("n8",3)+1.35,.34)
  dron(X("tTkr"),X("tNY"),(33,39),.08,380); lagu(X("tTkr")+.3,(57,None,60,None,59,None),.7,.07); ketikan("1667",X("tTkr")+.2); banting(X("tMan")-.03,.34); P(X("tMan"),33,.18)
  for i in range(4): t(sfx,X("tMan")+.25+i*.63,logam(1500),.035*(1-i*.2),.3)
  ombakS(X("tNY"),X("tJud"),.055); sinen(X("tNY"),X("tJud"),(41,48,53,57),.10); lagu(X("tNY")+.2,(65,69,72,69),.42,.08); anginS(X("tRun"),X("tJud"),.05); lagu(X("tRun")+.2,(57,None,53,None,45),.55,.10)
if ID=="imhoff":
  ombakS(0,X("tPal"),.10); dron(0,X("tLyr"),(31,38),.10,330); terompet(.5,2.2,70,.11); t(sfx,1.6,gema(f(G(1.8),[60,320],"band")*np.hanning(int(1.8*SR)),1.6,.3),.18); bum(X("tKun"),.26)
  for i in range(9): t(sfx,X("tKun")+.1+i*.31,logam(3100+260*(i%3))[:int(.5*SR)],.05,.2)
  terompet(X("tLyr")+.1,1.8,98,.14); dron(X("tLyr"),X("tPal"),(33,40),.07,420); lagu(X("tLyr")+.6,(57,None,55,None,52,None,50),.7,.075); ketikan("SIBOLGA, SUMATRA",X("tLyr")+.2)
  dron(X("tPal"),X("tPes"),(33,34),.09,300); suasana(X("tPal"),X("tPes"),f(G(X("tPes")-X("tPal")),95,"low"),.10); sinen(X("tSpi"),X("tPes"),(48,55,60),.08); lagu(X("tSpi")+.2,(72,71,67,64,None,62,64,60),.62,.075); ketikan("WALTER SPIES",X("tSpi")+.2)
  z=T(X("tBom")-X("tPes")+.5); t(sfx,X("tPes"),f(np.sign(np.sin(fase(np.linspace(96,74,len(z)))))+np.sign(np.sin(fase(np.linspace(98.5,75.5,len(z))))),750,"low")*np.minimum(1,z/1.2),.17); q=T(.75); t(sfx,X("tBom")-.75,np.sin(fase(np.linspace(1500,520,len(q))))*np.minimum(1,q/.1),.07); t(sfx,X("tBom"),gema(ledak(),2.6,.35),.85); P(X("tBom"),28,.22); riser(X("tPes"),X("tBom"),.10,43)
  sirene(X("tK"),X("tSek"),.05); jantung(X("tK"),X("tSek"),.42,.36,.24); dron(X("tK"),X("tSek"),(38,39,45),.10,700); suasana(X("tP"),X("tSek"),f(G(X("tSek")-X("tP")),[250,2200],"band"),.07)
  for i in range(9): banting(X("tP")+.05+i*.24,.16)
  lagu(X("tK"),(45,46,45,46)*5,.21,.07)
  ombakS(X("tSek"),X("tBaw"),.10); dron(X("tSek"),X("tRak"),(33,39),.10,400); [t(sfx,wk("n5",0)+i*.22,ketuk(),.20) for i in range(5)]
  for i in range(6): t(sfx,X("tSek")+.2+i*.75,f(G(.5),[300,1800],"band")*np.hanning(int(.5*SR)),.06,.4*np.sin(i))
  suasana(X("tBaw"),X("tRak"),f(G(X("tRak")-X("tBaw")),[200,1200],"band"),.06); P(X("tBaw")+.05,29,.18); t(sfx,X("tBaw")+.7,gema(f(G(1.6),[70,300],"band")*np.hanning(int(1.6*SR)),1.6,.3),.22)
  ombakS(X("tRak"),X("tMap"),.075); sinen(X("tRak"),X("tPer"),(45,52,57,61),.10); lagu(X("tRak")+.5,(69,None,73,None,76,None),.55,.08); terompet(X("tRak")+1.0,1.6,88,.09); dron(X("tK2"),X("tPut"),(38,45),.05,480); jantung(b("p2")+.05,X("tPer"),.8,.6,.2)
  terompet(X("tPut")+.2,2.0,82,.11); bum(X("tPer"),.32); lagu(X("tPer")+.2,(64,None,60,None,57,None),.6,.09); anginS(X("tPut"),X("tMap"),.05); P(wk("n8",2),28,.22); bum(wk("n8",2),.3); lagu(X("tKos")+.9,(57,None,52),.7,.08)
  dron(X("tMap"),X("tJud"),(33,39,45),.08,420); banting(wk("n9",1),.42); t(sfx,X("tMaaf")-.3,f(G(.6),[800,5000],"band")*np.hanning(int(.6*SR)),.08); lagu(X("tMap")+.9,(57,None,56,None,53,None,52,None,45),.6,.08)
if ID=="gerbong":
  relS(0,X("tSta"),.13); uapL(0,X("tSta")); dron(0,X("tSta"),(33,40),.09,340); terompet(1.0,1.5,330,.05); bum(X("tDua"),.34); P(X("tDua"),29,.18)
  jangkrik(X("tSta"),X("tMth"),.007); dron(X("tSta"),X("tMth"),(33,34),.08,340); langkahK(X("tSta")+.1,X("tS1"),.27,.07); ketikan("STASIUN BONDOWOSO",X("tSta")+.2); ketikan("23 NOVEMBER 1947",X("tSta")+.85); lagu(X("tSta")+.7,(57,None,56,None,53,None,52),.75,.07); banting(wk("s1",1)+.02,.42)
  for i in range(3): gesekPintu(X("tGer")+.33+i*.42,.18,.16); banting(X("tGer")+.50+i*.42,.52)
  t(sfx,X("tKci")+.35,gema(logam(820)+ketuk()[:1] if 0 else logam(820),1.4,.3),.22); t(sfx,X("tKci")+.35,ketuk(),.4); P(X("tKci")+.4,31,.16)
  relS(X("tMth"),X("tAir"),.10); uapL(X("tMth"),X("tOvn")); dron(X("tMth"),X("tAir"),(33,39,45),.11,520); riser(X("tMth"),X("tOvn"),.12,45); bum(X("tOvn"),.36); gesekT(X("tOvn"),b("n4")-X("tOvn")+.3,75,.022)
  relS(X("tAir"),X("tS2"),.08); jantung(X("tAir"),X("tS2"),.55,.5,.22); dron(X("tAir"),X("tS2"),(38,39),.08,600)
  for i in range(8): banting(X("tAir")+.12+i*.26,.20)
  jangkrik(X("tS2"),X("tSen"),.010); dron(X("tS2"),X("tSen"),(31,37),.10,300); t(sfx,wk("s2",3)-.12,logam(1150),.10); t(sfx,wk("s2",3)-.08,tik2(),.25); P(wk("s2",3),29,.2)
  relS(X("tSen"),X("tHuj"),.06); dron(X("tSen"),X("tLub"),(33,40),.07,420)
  for i in range(int((X("tLub")-X("tSen"))/.37)): gores(X("tSen")+.05+i*.37)
  t(sfx,X("tLub"),ketuk(),.3); sinen(X("tLub"),X("tHuj")+.3,(50,57,62,66),.13); t(sfx,X("tLub")+.15,f(G(.9),[400,2600],"band")*np.hanning(int(.9*SR)),.10); lagu(X("tLub")+.1,(69,74),.4,.09)
  hujanS(X("tHuj"),X("tBoc"),.085); t(sfx,X("tHuj")+.15,gema(guntur(),2,.2),.34); relS(X("tHuj"),X("tBoc"),.05); sinen(X("tNet"),X("tTig"),(45,52,57,61),.12); lagu(X("tNet")+.3,(69,73,76,None,73,None,69),.45,.085)
  for i in range(18): t(sfx,X("tNet")+.1+i*.19,plop(.12),.05,.5*np.sin(i))
  dron(X("tTig"),X("tMlm"),(31,32),.11,300); P(X("tTig")+.1,43,.14); hujanS(X("tBoc"),X("tMlm"),.030); bum(X("tBoc"),.36); P(X("tBoc")+.05,28,.22); jantung(X("tBoc")+.3,X("tMlm")-.1,.7,1.5,.24)
  jangkrik(X("tMlm"),X("tDiem"),.012); dron(X("tMlm"),X("tMati"),(33,),.06,260); ketikan("STASIUN WONOKROMO, SURABAYA",X("tMlm")+.2); t(sfx,X("tBuk")-.25,logam(820),.16); gesekPintu(X("tBuk"),.75,.28); P(X("tDiem")+1.0,69,.05); P(X("tDiem")+2.4,68,.05)
  anginS(X("tDiem"),X("tJud"),.03); P(wk("n10",0),28,.22); bum(wk("n10",0),.34); sinen(X("tMati")+.3,X("tJud"),(45,52,57,60),.12); lagu(X("tMati")+.9,(69,None,67,None,64,None,60,None,57),.6,.09)
bum(J+.25,.42); P(J+.25,28,.24); bum(J+.85,.42); P(J+.85,40,.16); gesekT(J+.9,1.6,75,.022); dron(J+.2,L0,(28,35),.10,260)
# ===== dialog =====
LV=dict(N=1.06,M=1.0,P=.94,S=1.02,O=1.0,C=1.02,K=1.0); PN=dict(N=0,M=.05,P=0,S=.15,O=0,C=0,K=.08); kunci=np.zeros(N)
for d in Q:
  x,_=sf.read(D/"audio/dialog"/f"{ID}-{d['id']}.wav"); x=f(x,75,"high"); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.tanh(x*(.15/r)*LV[d["siapa"]]*1.35)/1.2
  if d["siapa"]=="N": x=x+.35*f(x,170,"low")+.18*f(x,3200,"high")
  y=gema(x,*{"N":(.7,.035),"M":(1.1,.09),"S":(1.3,.16),"P":(1.6,.12)}.get(d["siapa"],(.9,.06))); t(dlg,d["mulai"],y,1,PN[d["siapa"]],0); k=int(d["mulai"]*SR); kunci[k:k+len(x)]=1
h=np.hanning(int(.35*SR)); h/=h.sum(); dk=1-.52*np.clip(fftconvolve(kunci,h,"same"),0,1); mix=dlg+sfx*(1-.35*(1-dk)/.52)[:,None]+mus*1.35*dk[:,None]; e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
pk=maximum_filter1d(np.abs(mix).max(1),480); gn=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-6)),480); mix*=gn[:,None]
sf.write(D/f"audio/{ID}.wav",mix,SR); q=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); m=kunci>0; print("dialog",q(dlg[m]),"musik+bunyi di bawah dialog",q((mix-dlg*gn[:,None])[m]),"puncak",round(np.abs(mix).max(),2),"lama",round(N/SR,2))
