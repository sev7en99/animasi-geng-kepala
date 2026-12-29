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
# 1. barisan
dron(0,W["tVial"]+.2,(33,34),.10,300); jantung(.15,W["tHari"],1.0,.9,.20); P(.10,33,.16); P(1.6,64,.05,.3); t(sfx,.75,logam(1400),.05,.4)
u=(W["tMati"]-W["tHari"])/3
for i in range(3): t(sfx,W["tHari"]+i*u,gema(ketuk(),1.4,.3),.26); P(W["tHari"]+i*u,(45,44,41)[i],.13)
riser(W["tHari"],W["tMati"],.09,40)
for r in range(13): t(sfx,W["tMati"]+(12-r)*.05+.60,topi(),.09+.012*(12-r),.5*np.sin(r*2.2)); 
bum(W["tMati"],.40); P(W["tMati"]+.02,29,.20); gesekT(W["tMati"]+.05,1.9,75,.028)
# 2. botol dan telepon
P(W["tVial"]+.15,57,.08,-.2); P(W["tVial"]+1.35,58,.08,.2); t(sfx,W["tVial"]+.05,logam(2100),.035)
z=W["tTel"]+.05
while z<W["tAng"]-.05: t(sfx,z,gema(dering(min(.72,W["tAng"]-z)),1.2,.16),.17,.12); z+=1.15
ketikan("KLENDER, JAKARTA",W["tTel"]+.15); ketikan("6 AGUSTUS 1944",W["tTel"]+.75); t(sfx,W["tAng"]+.02,tik2(),.16); t(sfx,W["tAng"]+.05,logam(1250),.04)
dron(W["tAng"],W["tJln"],(38,39),.05,600); jantung(W["tP"]+.1,W["tJln"],.62,.42,.22); riser(W["tP"],W["tJln"]-.02,.12,50); wus(W["tP2"],.08); bum(W["tP2"],.22)
# 3. romusha
an=f(G(4.0),[250,900],"band"); suasana(W["tJln"],W["tLab"],an,.030); dron(W["tJln"],W["tLab"],(45,52,57),.055,700)
for k,(w,m) in enumerate(((.1,57),(.75,60),(1.4,64),(2.05,62),(2.9,60),(3.7,57),(4.5,53),(5.4,52),(6.3,45))): P(W["tJln"]+w,m,.085,.2*np.sin(k*2))
for i in range(int((W["tMuka"]-W["tJln"])/.18)): t(sfx,W["tJln"]+i*.18,f(G(.12),[200,1100],"band")*np.exp(-T(.12)/.03),.035,.4*np.sin(i))
# 4. laboratorium
dron(W["tLab"],W["tM"],(33,40),.08,340); P(W["tLab"]+.05,45,.12)
for i in range(int((W["tRac"]-W["tLab"])/1.0)): t(sfx,W["tLab"]+i*1.0,tik2(0 if i%2 else 2),.028,-.4)
ketikan("PROF. ACHMAD MOCHTAR",W["tNama"]+.05); ketikan("DIREKTUR LEMBAGA EIJKMAN",W["tNama"]+.55); bum(W["tNama"],.18); t(sfx,W["tTab"]-.5,logam(2600),.035,.2)
for k,m in enumerate((69,70,69,70,73)): P(W["tTab"]+.3+k*.95,m,.05,.3)
jantung(W["tM"]-1.2,W["tRac"]-.05,.9,.55,.20); riser(W["tM"]-.8,W["tRac"],.10,45); bum(W["tRac"],.42); P(W["tRac"],28,.22); gesekT(W["tRac"]+.03,1.7,74,.045)
# 5. deretan botol
dron(W["tPeti"],W["tTlis"],(33,34,40),.10,420); k0=K["n7"]["kata"]
for r in range(9): t(sfx,k0[0]+r*.13,logam(700+90*r),.05,.4*np.sin(r)); t(sfx,k0[0]+r*.13,bugh(.25,60),.13)
for z in np.arange(k0[0],W["tTlis"]-.3,.5): t(mus,z,timpani(49,1.0),.12); t(mus,z+.25,timpani(49,.6),.05)
bum(k0[6]-.05,.32); P(k0[6]-.05,31,.16)
# 6. laporan lalu gedoran
for i in range(int((W["tDor"]-W["tTlis"]-.3)/.085)):
  if i%11<8: t(sfx,W["tTlis"]+.1+i*.085,f(G(.07),[2200,7000],"band")*np.hanning(int(.07*SR)),.020,-.1)
dron(W["tTlis"],W["tDor"]-.05,(33,39),.09,330); P(W["tTlis"]+.1,57,.08); P(W["tTlis"]+1.5,56,.08); P(W["tTlis"]+3.0,53,.08)
for i in range(4): t(sfx,K["n8"]["kata"][4]-.7+i*.42,gema(topi(),.9,.2),.06+.02*i,.6)
for w in(0,.26,.52): t(sfx,W["tDor"]+w,gema(ketuk(),1.1,.22),.62,.35)
for w in(0,.22): t(sfx,W["tDor2"]+w,gema(ketuk(),1.1,.22),.72,.35)
jantung(W["tDor"]+.75,W["tBuka"],.40,.30,.24); riser(W["tDor2"],W["tBuka"],.14,47)
t(sfx,W["tBuka"],gema(ketuk()+f(G(.5),[300,5000],"band")*np.exp(-T(.5)/.09)*1.4,1.5,.3),.80,.2)
bum(J+.25,.42); P(J+.25,28,.24); bum(J+.85,.42); P(J+.85,40,.16); gesekT(J+.9,1.6,75,.022); dron(J+.2,L0,(28,35),.10,260)
# ===== dialog =====
LV=dict(N=1.06,M=1.0,P=.92,R=.88,S=1.05); PN=dict(N=0,M=.05,P=0,R=-.05,S=.35); kunci=np.zeros(N)
for d in Q:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); x=f(x,75,"high"); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.tanh(x*(.15/r)*LV[d["siapa"]]*1.35)/1.2
  if d["siapa"]=="N": x=x+.35*f(x,170,"low")+.18*f(x,3200,"high")
  if d["siapa"]=="S": x=.55*f(x,1500,"low")+.45*x
  if d["id"]=="p1":  # lewat kabel telepon, lalu pindah ke barak
    c=int((W["tP2"]-d["mulai"])*SR); tl=np.tanh(4*f(f(x,420,"high",4),2600,"low",4))*.22; g0=np.clip((np.arange(len(x))-c)/600,0,1); x=tl*(1-g0)+x*g0
  y=gema(x,*{"N":(.7,.035),"M":(1.1,.09),"S":(1.3,.16),"P":(1.6,.12)}.get(d["siapa"],(.9,.06))); t(dlg,d["mulai"],y,1,PN[d["siapa"]],0); k=int(d["mulai"]*SR); kunci[k:k+len(x)]=1
h=np.hanning(int(.35*SR)); h/=h.sum(); dk=1-.52*np.clip(fftconvolve(kunci,h,"same"),0,1); mix=dlg+sfx*(1-.35*(1-dk)/.52)[:,None]+mus*1.35*dk[:,None]; e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
pk=maximum_filter1d(np.abs(mix).max(1),480); gn=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-6)),480); mix*=gn[:,None]
sf.write(D/"audio/mix.wav",mix,SR); q=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); m=kunci>0; print("dialog",q(dlg[m]),"musik+bunyi di bawah dialog",q((mix-dlg*gn[:,None])[m]),"puncak",round(np.abs(mix).max(),2),"lama",round(N/SR,2))
