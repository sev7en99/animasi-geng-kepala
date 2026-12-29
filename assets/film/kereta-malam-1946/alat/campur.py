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
# mengendap: pizzicato kocak
def endap(p,q,g=1,ket=.29):
  M=[45,None,52,None,51,None,52,57,45,None,48,None,50,51,52,None]; z=p; i=0
  while z<q-.12:
    m=M[i%16]
    if m: t(mus,z,pizz(m),.115*g); t(mus,z,pizz(m+12,.2),.035*g,.2)
    if i%2: t(mus,z,tik(),.012*g,-.3)
    if i%16 in(3,11): t(mus,z,clar(69 if i%32<16 else 68,.16),.028*g,.25)
    z+=ket*(1.10 if i%2==0 else .90); i+=1
# tegang: senar rendah berdenyut
def tegang(p,q,A,g=1,den=.5):
  n=max(1,round((q-p)/3.6)); d=(q-p)/n
  for j in range(n):
    for k,m in enumerate(A[j%len(A)]): t(mus,p+j*d,gesek(NT(m),min(d+.6,W["LAMA"]-p-j*d),.6,.7,br=900),.040*g,(-.35,.35,0,.2)[k%4])
  z=p; i=0
  while z<q-.1: t(mus,z,pizz(A[int((z-p)/d)%len(A)][0]-12 if A[0][0]>44 else A[int((z-p)/d)%len(A)][0],.3),(.085 if i%2==0 else .05)*g); z+=den; i+=1
# mars kereta: cepat dan girang
AM=[(43,(59,62,67)),(43,(59,62,67)),(48,(60,64,67)),(50,(60,66,69))]; ML=[67,71,74,74,71,74,79,None,76,79,76,72,74,74,None,None]
def mars(p,q,g=1,ket=.20):
  z=p; i=0
  while z<q-.1:
    B,c=AM[(i//8)%4]
    if i%4==0: t(mus,z,bas(B,.3),.16*g); t(mus,z,kick(),.12*g)
    if i%4==2: t(mus,z,bas(B+7-12,.3),.12*g); t(mus,z,snare(),.055*g)
    if i%2: 
      for k,m in enumerate(c): t(mus,z+k*.006,uke(m,.2),.034*g,.3)
    m=ML[i%16]
    if m: t(mus,z,trom(m-12,ket*1.05),.055*g,-.2); t(mus,z,clar(m,ket*.9),.026*g,.2)
    z+=ket; i+=1
# megah: Yogyakarta
def megah(p,q,g=1):
  C=[(43,55,59,62,67),(48,55,60,64,67),(40,55,59,64,67),(50,57,60,66,69)]; d=(q-p)/max(2,round((q-p)/2.0)); j=0; z=p
  while z<q-.2:
    for k,m in enumerate(C[j%4]): t(mus,z,gesek(NT(m),min(d+.5,W["LAMA"]-z),.12,.5,br=2200),.032*g,(-.4,.4,-.2,.2,0)[k])
    t(mus,z,timpani(NT(C[j%4][0]-(12 if C[j%4][0]>45 else 0))),.10*g)
    for k,m in enumerate((67,71,74,79)): t(mus,z+k*d/4,trom(m-12+(5 if j%4==1 else 0),d/4),.045*g,.1)
    z+=d; j+=1
endap(.10,a("e1")-.1); endap(a("e1")+.1,a("r2")-.1,.7); 
for k,m in enumerate((57,60,63,66)): t(mus,b("r2")-.1+k*.07,pizz(m),.11)
for k,(m,dd) in enumerate(((62,.16),(62,.16),(62,.16),(67,.55))): t(mus,W["tB"]+.12+k*.17,trom(m-12,dd),.10); t(mus,W["tB"]+.12+k*.17,snare(),.05)
tegang(W["tB"]+1.0,W["tPeta"],[(45,52,57,60),(44,52,56,59)],1.0); tegang(W["tPeta"],W["tC"],[(45,52,57),(41,53,57),(43,50,59)],.8,.42)
tegang(W["tC"],a("u1")-.2,[(45,52,57,60),(46,53,58,61)],1.05,.5); endap(a("u1")-.1,a("c2")-.1,.9); tegang(a("c2")+.3,W["tJ"],[(45,52,58)],.8)
endap(W["tJ"]+.1,W["tM"]-.1,.8,.36); tegang(W["tM"],W["tHa"]-.1,[(40,47,52,55),(41,48,53,56),(40,47,52,58)],1.25,.62)
d=W["tHb"]-W["tHa"]; t(mus,W["tHa"],(gesek(NT(52),d,.3,.03,vib=8,br=1500)+gesek(NT(58),d,.5,.03,vib=9,br=2200))*sap(d,.2,1.3),.11); tegang(W["tHb"]+.5,W["tN"],[(45,52,57)],.7)
tegang(W["tN"],W["tNy"],[(43,50,55),(45,50,54,57)],1.1,.25); mars(W["tNy"]+.05,W["tY"]-.1,1.15); megah(W["tY"]+.05,W["tG"]-.05,1.15)
endap(W["tG"]+.1,a("r3")-.1,.75); endap(a("r3"),W["tX"]-.35,.9,.33); endap(a("r4")-.2,a("l2")-.2,.6); endap(a("e3")-.2,W["tEnd"]-.05,.75); mars(W["tEnd"]+.05,W["LAMA"]-.75,1.0,.19)
for k,m in enumerate((43,55,59,62,67)): t(mus,W["LAMA"]-.75,trom(m,.6),.05)
# ===== suasana =====
def suasana(p,q,x,g):
  n=int((q-p)*SR); x=np.resize(x,n)*np.minimum(1,np.minimum(np.arange(n)/9600,(n-np.arange(n))/9600)); t(sfx,p,x,g)
def jangkrik(p,q,g=.010): z=T(q-p); suasana(p,q,np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*31*z)>0)*(np.sin(2*np.pi*1.7*z)>.1)+.5*np.sin(2*np.pi*3700*z)*(np.sin(2*np.pi*24*z)>.2)*(np.sin(2*np.pi*1.1*z+1)>.3),g)
jangkrik(0,W["tB"]); jangkrik(W["tK"],W["tPeta"],.007); jangkrik(W["tC"],W["tM"],.007); jangkrik(W["tG"],W["LAMA"])
d=W["tK"]-W["tB"]; n=int(d*SR); kr=np.zeros(n); kr[R.integers(0,n,int(d*25))]=R.uniform(-1,1,int(d*25)); suasana(W["tB"],W["tK"],f(kr,[800,6000],"band"),.035)
# ===== kereta =====
def chuf(k=1): d=.34/k**.5; z=T(d); return f(G(d),[180,1500],"band")*np.minimum(1,z/.02)*np.exp(-z/(.09/k**.4))+.5*f(G(d),160,"low")*np.exp(-z/.07)
def uap(d=1.2): z=T(d); return f(G(d),[1800,8000],"band")*np.minimum(1,z/.05)*np.minimum(1,(d-z)/.5)
def peluit(d=1.1,g=1): z=T(d); v=1+.006*np.sin(2*np.pi*6*z)-.05*np.exp(-z/.06); x=sum(np.sin(fase(F*v)) for F in(523,659,784,988)); return (x+f(G(d),[500,3000],"band")*.5)*np.minimum(1,z/.06)*np.minimum(1,(d-z)/.18)
def besi(): z=T(.5); return (np.sin(2*np.pi*620*z)+.7*np.sin(2*np.pi*987*z)+.5*np.sin(2*np.pi*1543*z))*np.exp(-z/.10)+f(G(.5),500,"low")*np.exp(-z/.04)
def jarak(q):
  if W["tJ"]<=q<W["tM"]: return .75*(q-W["tJ"])
  if W["tN"]<=q<W["tY"]:
    u=q-W["tN"]; v=max(0,q-W["tNy"]); return 2.2*u+(v**3/2*.95 if v<2 else 3.8+(v-2)*5.7)
  if W["tC"]<=q<W["tJ"]: return .9*(q-W["tC"])
  if W["tM"]<=q<W["tI"]: return 1.2*(1-(1-min(1,(q-W["tM"])/2.6))**3)
  if W["tY"]<=q<W["tG"]: return 13*(1-(1-min(1,(q-W["tY"])/3.6))**3)
  return 0
for p,q,g in((W["tC"],W["tJ"],.10),(W["tJ"],W["tM"],.12),(W["tM"],W["tI"],.12),(W["tN"],W["tY"],.17),(W["tY"],W["tG"],.15)):
  n0=0
  for z in np.arange(p,q-.05,1/240):
    n=int(jarak(z)/.88)
    if n>n0: n0=n; v=(jarak(z)-jarak(z-.02))/.02; t(sfx,z,chuf(1+max(0,v)*.35),g*(1.15 if n%4==0 else .85))
suasana(W["tC"],W["tM"],f(G(2),[60,220],"band"),.05); suasana(W["tN"],W["tY"],f(G(2),[60,300],"band"),.07); suasana(W["tI"],W["tN"],f(G(2),90,"low"),.05)
t(sfx,W["tC"]+.2,uap(1.3),.05); t(sfx,W["tM"]+1.9,uap(1.6),.06); t(sfx,W["tM"]+2.3,besi(),.10); t(sfx,W["tNy"]+.45,peluit(.35),.10); t(sfx,W["tNy"]+.95,peluit(1.1),.12); t(sfx,W["tY"]+.35,peluit(.4),.085); t(sfx,W["tY"]+.85,peluit(1.0),.09); t(sfx,W["tY"]+3.2,uap(1.6),.06)
def klik(): z=T(.06); return f(G(.06),[1500,6000],"band")*np.exp(-z/.006)+np.sin(2*np.pi*900*z)*np.exp(-z/.008)*.5
for i in range(14): t(sfx,W["tNy"]+.02+i*.09,klik(),.10*(1-i*.05),.3-i*.05)
t(sfx,W["tNy"],bugh(.4,80),.22)
# ===== orang ramai =====
def ramai(d,ns=26):
  x=np.zeros(int(d*SR))
  for i in range(ns):
    F0=R.uniform(130,330); dd=R.uniform(.35,.8); z=T(dd); p=fase(F0*(1+.12*np.sin(np.pi*z/dd))); y=sum(np.sin(h*p)/h for h in range(1,14)); q=R.choice([600,750,900,1100]); y=(f(y,[q*.75,q*1.3],"band")+.4*f(y,[2000,3000],"band"))*np.sin(np.pi*z/dd)**.6; k=int(R.uniform(0,max(.01,d-dd))*SR); x[k:k+len(y)]+=y
  return x
d=W["tG"]-W["tY"]; t(sfx,W["tY"],gema(ramai(d,int(d*16)),.8,.2)[:int(d*SR)]*np.minimum(1,np.minimum(T(d)/.4,(d-T(d))/.3)),.12); z=T(d); t(sfx,W["tY"],f(G(d),[900,5000],"band")*(.6+.4*np.sin(2*np.pi*4.6*z))*np.minimum(1,np.minimum(z/.5,(d-z)/.3)),.028)
# ===== kejadian =====
def jinjit(k=1): z=T(.12); return f(G(.12),[250,1400],"band")*np.exp(-z/.018)
for i in range(6): t(sfx,.42+i*.40,jinjit(),.075,-.5+i*.08)
t(sfx,1.76,boing(.35,260,420),.05); t(sfx,W["tB"]+.12,bugh(),.22); t(sfx,W["tB"]+.37,bugh(h=55),.28)
for w in np.arange(W["tK"]+.2,W["tPeta"]-.2,.5): t(sfx,w,bugh(.18,95),.10,-.3); t(sfx,w+.03,jinjit(),.05,-.3)
for q in(W["tPeta"]+.15,K["w2"]["kata"][5]-.05): t(sfx,q,plop(),.20)
t(sfx,K["w2"]["kata"][6],peluit(.3),.045)
for i in range(int((W["tC"]-K["w2"]["kata"][6])/.22)): t(sfx,K["w2"]["kata"][6]+i*.22,chuf(2),.05)
def mbek(d=.85): z=T(d); F=300*(1+.05*np.sin(np.pi*z/d)); y=sum(np.sin(h*fase(F))/h**.7 for h in range(1,16)); y=f(y,[650,1500],"band")+.5*f(y,[2200,3400],"band"); return y*(.55+.45*np.sin(2*np.pi*13*z))*np.minimum(1,z/.04)*np.minimum(1,(d-z)/.2)
t(sfx,W["tKmb"]+.55,mbek(),.17,.1)
for i in range(16): t(sfx,W["tKmb"]-.2+i*.17,klik(),.035,-.6+i*.08)
for q in(W["tM"]+1.0,W["tM"]+1.3): t(sfx,q,klik(),.12)
for i in range(4): t(sfx,W["tM"]+.1+i*.48,bugh(.18,95),.10,.4)
t(sfx,W["tKs"]+.05,bugh(),.20)
# tahan bersin
def tarik(d): z=T(d); return f(G(d),[700,3200],"band")*(z/d)**1.5*(.7+.3*np.sin(2*np.pi*9*z))
t(sfx,W["tHa"]-.02,tarik(.42),.07); t(sfx,W["tHa"]+.52,tarik(.75),.12); t(sfx,W["tHb"],bugh(.25,120),.30); z=T(.35); t(sfx,W["tHb"]+.02,f(np.sin(fase(sap(.35,240,120)))*np.exp(-z/.09),[120,600],"band"),.22); t(sfx,W["tHb"]+.05,boing(.35,300,180),.07)
for i in range(6): t(sfx,W["tHa"]-1.2+i*.62,bugh(.2,58),.12+.02*i)
# gedubrak
def panci(F,d=.7): z=T(d); return sum(np.sin(2*np.pi*F*k*z+k)*np.exp(-z*(6+2.4*k)) for k in(1,1.52,2.31,3.17,4.4))+f(G(d),[1500,8000],"band")*np.exp(-z/.01)
t(sfx,W["tX"],bugh(.5,70),.5)
for i in range(26): t(sfx,W["tX"]+.02+(i/26)**1.7*1.75,panci(R.uniform(480,1250)),.26*(1-i/34),R.uniform(-.5,.7))
z=T(1.1); t(sfx,W["tX"]+1.45,np.sin(2*np.pi*820*z)*(np.abs(np.sin(2*np.pi*(3+9*z)*z)))*np.exp(-z/.5),.05,.3)
t(sfx,W["tL"]-.05,klik(),.16); t(sfx,W["tL"]+.02,f(np.sign(np.sin(fase(sap(.5,95,190)))),[400,2400],"band")*np.sin(np.pi*T(.5)/.5),.07); jeng(W["tL"]+.12,A=((50,57,62,65),(49,56,61,64,68)),jr=(0,.26),g=.10)
t(sfx,W["tEnd"]+.05,bugh(),.26); t(sfx,W["tEnd"]+.30,bugh(h=55),.30); t(sfx,W["tEnd"]+.35,peluit(.8),.06)
# ===== dialog =====
LV=dict(R=.95,E=1.08,W=1.0,C=1.0,U=.95,L=.95); PN=dict(R=.05,E=.05,W=0,C=.12,U=-.12,L=.05); kunci=np.zeros(N)
for d in Q:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); x=f(x,75,"high"); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.tanh(x*(.15/r)*LV[d["siapa"]]*1.35)/1.2
  y=gema(x,.9,.05); t(dlg,d["mulai"],y,1,PN[d["siapa"]],0); k=int(d["mulai"]*SR); kunci[k:k+len(x)]=1
h=np.hanning(int(.35*SR)); h/=h.sum(); dk=1-.52*np.clip(fftconvolve(kunci,h,"same"),0,1); mix=dlg+sfx*(1-.35*(1-dk)/.52)[:,None]+mus*1.35*dk[:,None]; e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
pk=maximum_filter1d(np.abs(mix).max(1),480); gn=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-6)),480); mix*=gn[:,None]
sf.write(D/"audio/mix.wav",mix,SR); q=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); m=kunci>0; print("dialog",q(dlg[m]),"musik+bunyi di bawah dialog",q((mix-dlg*gn[:,None])[m]),"puncak",round(np.abs(mix).max(),2),"lama",round(N/SR,2))
