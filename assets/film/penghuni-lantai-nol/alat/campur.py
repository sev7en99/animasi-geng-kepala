# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Bikin semua efek suara dari nol, campur dengan dialog, tulis stem dan audio/mix.wav (48 kHz stereo, tepat 300 detik)."""
import json,csv,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
D=Path(__file__).resolve().parent.parent; SR=48000; N=SR*300; R=np.random.default_rng(77); Q=json.loads((D/"film/data.js").read_text(encoding="utf8")[15:]); fr=lambda f:f/24
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],"band",fs=SR,output="sos"),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,"low",fs=SR,output="sos"),x)
def hp(x,a,o=2): return sosfilt(butter(o,a,"high",fs=SR,output="sos"),x)
T=lambda d:np.arange(int(d*SR))/SR; W=lambda d:R.standard_normal(int(d*SR))
def env(d,a,r): t=T(d); return np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/r)
def res(d,F,exc=.002): t=T(d); return sum(g*np.sin(2*np.pi*f*t+i)*np.exp(-t/q) for i,(f,g,q) in enumerate(F))+W(d)*np.exp(-t/exc)*.35
def bel(d,x): return x/np.abs(x).max()*d
S={}
S["kotak"]=lambda:lp(res(.22,[(150,1,.03),(310,.5,.02),(620,.2,.012)],.006),1800)+bp(W(.22),1500,5000)*env(.22,.004,.03)*.25
S["plastik"]=lambda d=.7:sum(_sisip(d,bp(W(.03),2500,9000)*env(.03,.001,.006)*R.uniform(.15,1)) for _ in range(int(d*70)))
def _sisip(d,x): y=np.zeros(int(d*SR)); k=int(R.uniform(0,max(.001,d-.035))*SR); y[k:k+len(x)]+=x[:len(y)-k]; return y
S["tok"]=lambda k=1:hp(res(.2,[(410,1,.022),(870,.75,.016),(1630,.42,.010),(2750,.2,.006)],.0016),180)*k
S["bel"]=lambda:res(1.6,[(1318,1,.5),(2637,.35,.3),(3955,.16,.18),(5270,.07,.1)],.001)*np.minimum(1,T(1.6)/.002)
S["klik"]=lambda:hp(res(.06,[(1900,1,.005),(3400,.6,.004),(700,.5,.008)],.0012),400)
S["sol"]=lambda:lp(W(.16),900)*env(.16,.006,.03)*1.6+bp(W(.16),1200,4200)*env(.16,.012,.022)*.25
S["solbasah"]=lambda:S["sol"]()+bp(W(.16),2500,8000)*env(.16,.03,.03)*.3
def derit(d,f0,f1,k=.5): t=T(d); f=np.interp(t,[0,d*.4,d],[f0,f1,f0*.9])*(1+.02*np.sin(2*np.pi*23*t)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.5*np.sin(2.01*p)+.3*np.sin(3.02*p))*np.sin(np.pi*t/d)**.7*k+bp(W(d),f0,f1*3)*np.sin(np.pi*t/d)*.3
S["kain"]=lambda d=.45:bp(W(d),700,5200)*np.sin(np.pi*T(d)/d)**1.6*(.6+.4*np.abs(np.interp(T(d),np.linspace(0,d,12),R.uniform(0,1,12))))
S["telapak"]=lambda:lp(res(.14,[(170,1,.02),(330,.4,.012)],.006),1300)+bp(W(.14),900,3500)*env(.14,.002,.012)*.3
S["rantang"]=lambda:res(.9,[(1240,.6,.16),(1985,1,.22),(2890,.55,.14),(4310,.3,.09),(5630,.14,.05)],.001)
S["enamel"]=lambda:res(.5,[(2150,1,.08),(3480,.7,.06),(5200,.35,.04),(980,.3,.03)],.0009)
S["kursi"]=lambda:derit(.5,240,410,.35)*.6+lp(np.pad(res(.2,[(110,1,.04),(230,.5,.03)],.008),(0,int(.3*SR))),900)
S["bugh"]=lambda:lp(res(.3,[(88,1,.06),(160,.5,.04)],.01),500)
S["getar"]=lambda d=.5:(np.sign(np.sin(2*np.pi*155*T(d)))*.35+np.sin(2*np.pi*155*T(d)))*np.minimum(1,np.minimum(T(d),d-T(d))/.03)*(1+.3*np.sin(2*np.pi*31*T(d)))
S["napas"]=lambda d=.6,a=1:bp(W(d),500,2600)*np.sin(np.pi*T(d)/d)**1.4*a
S["teredam"]=lambda:lp(np.sin(2*np.pi*np.cumsum(np.interp(T(.55),[0,.15,.55],[185,215,165]))/SR)*env(.55,.03,.16)+.4*W(.55)*env(.55,.02,.1),700)
def keruk(d): t=T(d); return (bp(W(d),2200,7600)*(.5+.5*np.abs(np.interp(t,np.linspace(0,d,int(d*26)),R.uniform(0,1,int(d*26)))))+.35*np.sin(2*np.pi*3050*t+3*np.sin(2*np.pi*19*t))*np.abs(np.interp(t,np.linspace(0,d,9),R.uniform(0,1,9))))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.4
S["kunyah"]=lambda:lp(W(.13),1100)*env(.13,.03,.03)
S["wajan"]=lambda:res(.7,[(720,1,.12),(1180,.7,.1),(1930,.5,.07),(3100,.3,.04)],.002)
def pintu(d): t=T(d); return lp(W(d),420)*.9*np.minimum(1,np.minimum(t/.12,(d-t)/.15))+.12*np.sin(2*np.pi*np.interp(t,[0,d],[96,118])*t)*np.minimum(1,(d-t)/.2)
def ruang(x,d,k): t=T(d); h=hp(W(d)*np.exp(-t*6.9/d),250); h[:int(.004*SR)]=0; h/=np.sqrt((h**2).sum()); return x+k*lp(fftconvolve(x,h)[:len(x)],5200)
EF=np.zeros((N,2)); AM=np.zeros((N,2)); DL=np.zeros((N,2)); MAN=[]
def taruh(t,n,g,pan=0,bus=None,*a):
  x=S[n](*a) if isinstance(n,str) else n; nm=n if isinstance(n,str) else a[0] if a else "bunyi"; x=x/max(1e-9,np.abs(x).max())*g; k=int(round(t*SR)); x=x[:max(0,N-k)]; B=EF if bus is None else bus
  l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); B[k:k+len(x),0]+=x*l*1.2; B[k:k+len(x),1]+=x*r*1.2; MAN.append([round(t,3),nm,round(g,3),"prosedural, dibuat campur.py","final"])
t=taruh
# Babak I
t(.8,"kotak",.32,-.1);t(2.15,"kotak",.28,.15);t(.35,"wajan",.12,.6);t(3.2,"wajan",.10,.6)
for a,b in((10.2,.4),(11.0,.6)): t(a,"plastik",.12,.1,None,b)
t(11.3,"kotak",.14,.1)
t(15.5,"kotak",.05,-.1);t(16.0,derit(.18,900,1300,.3),.05,-.1,None,"piring geser");t(17.0,lp(np.sin(2*np.pi*np.cumsum(np.interp(T(.7),[0,.3,.7],[78,120,70]))/SR)*np.sin(np.pi*T(.7)/.7)*(1+.6*np.sin(2*np.pi*11*T(.7))),420),.085,-.4,None,"perut")
t(20.2,"kain",.06,-.4);t(fr(504),"tok",.5,-.35,None,1);t(fr(512),"tok",.40,-.35,None,.8);t(22.35,"plastik",.14,-.1,None,.6);t(21.6,"sol",.09,-.4);t(21.95,"sol",.09,-.35)
for i in range(5): t(23.6+i*.36,"sol",.11,-.5-.08*i)
t(25.8,"kotak",.12,0)
def mesin(d,F): f=np.interp(T(d),*F); p=2*np.pi*np.cumsum(f)/SR; x=np.sign(np.sin(p))*.5+np.sin(p)+.6*np.sin(p*.5)+.5*np.sin(2*p+.4); return lp(x+W(d)*.35,1100)
m=mesin(1.8,([0,.15,.5,1.8],[30,60,95,88]))*np.interp(T(1.8),[0,.2,1.2,1.8],[.1,1,.6,.1]); t(28.0,m,.075,-.7,None,"starter motor")
m=mesin(4.2,([0,1.5,3.3,3.9,4.2],[112,96,52,44,8]))*np.interp(T(4.2),[0,.4,3.6,4.1,4.2],[.5,1,.7,.35,0]); t(30,m,.17,-.1,None,"mesin melambat"); t(34.0,"klik",.22,0);t(34.05,"bugh",.14,0)
# Babak II
t(35.15,pintu(.95),.14,0,None,"pintu lift");
for i in range(6): t(35.75+i*.44,"solbasah",.12,.1-.03*i)
t(38.6,pintu(1.25),.15,0,None,"pintu lift");t(39.8,"bugh",.13,0)
t(45.2,"kain",.07);t(49.05,derit(.28,1800,3600,.08)+bp(W(.28),3000,9000)*np.sin(np.pi*T(.28)/.28),.06,0,None,"resleting");t(49.8,"klik",.18,.2)
t(51,"bel",.17,.1);t(55,"bel",.16,.1);t(55.25,"bugh",.24);t(55.35,"plastik",.07,0,None,.8)
m=lp(np.sin(2*np.pi*62*T(6.6))+.5*np.sin(2*np.pi*124*T(6.6))+W(6.6)*.5,260)*np.interp(T(6.6),[0,.5,5.4,6.6],[0,1,.8,0]); t(55.3,m,.10,0,None,"motor lift turun")
t(58.6,"napas",.05,0,None,.9);t(60.2,"napas",.045,0,None,1.0);t(59.6,"plastik",.035,0,None,.4)
t(62.3,pintu(1.55),.14,0,None,"pintu lift");t(64.7,"rantang",.05,.3)
for i in range(5): t(66.4+i*.42,"sol",.10,-.2)
# Babak III
for i in range(6): t(68.1+i*.38,"sol",.11,-.55+.05*i)
t(69.9,"rantang",.07,.45);t(70.8,"rantang",.05,.45)
t(74.85,"kotak",.18,-.2);t(74.2,"sol",.08,-.3);t(74.55,"sol",.08,-.3)
for a,b in((74.6,.5),(75.8,.7),(77.8,.5),(78.85,.7)): t(a,"plastik",.12,-.2,None,b)
t(76.95,"kotak",.18,0);t(78.8,"kotak",.17,0)
def geser(d): return bp(W(d),380,2600)*np.sin(np.pi*T(d)/d)**.8
t(80.2,geser(1.2),.09,.1,None,"kotak meluncur");t(81.4,"kotak",.07,.25);t(82.85,geser(1.1),.09,-.05,None,"kotak meluncur");t(83.95,"kotak",.07,-.2)
t(86.6,"klik",.12,-.1);t(89.9,"kain",.08,-.3);t(91.75,geser(.95),.06,-.05,None,"kotak meluncur");t(101.6,"klik",.018,-.3)
t(109.45,"napas",.075,-.35,None,.32)
# Babak IV
t(119.5,"kain",.07,-.3);t(121.5,"kain",.05,-.3);t(125.5,derit(.34,620,1150,.5),.12,-.35,None,"sol menjerit");t(126.2,"kain",.07,-.35);t(126.82,"telapak",.24,-.2);t(126.85,"bugh",.17,-.2);t(126.88,geser(.12),.10,-.1,None,"kotak bergeser");t(127.6,"napas",.07,-.3,None,.5)
t(131.95,"rantang",.17,.45);t(132.06,"rantang",.07,.45);t(137.4,"kain",.05,-.3);t(146.3,"kain",.05,.4)
t(152.4,"kain",.05,.35);t(fr(3672),"klik",.24,.2)
# Babak V
t(156.2,"napas",.055,-.2,None,.7);t(162.4,"kain",.045,-.3);t(Q["dialog"][25]["kata"][2]+.26,"telapak",.13,.3);t(165.28,"telapak",.11,.3);t(178.55,"kain",.09,.25);t(179.0,"telapak",.12,.25);t(179.02,"teredam",.13,.25);t(180.1,"teredam",.08,.25);t(181.0,"napas",.05,.25,None,.35);t(185.3,"kain",.05,.3);t(186.3,"napas",.05,.3,None,.6)
t(186.9,"kain",.07,-.25);t(196.5,"napas",.07,-.3,None,.8)
# Babak VI
t(197.6,"telapak",.10,-.2);t(198.6,"kain",.08,-.3);t(199.35,"kursi",.22,-.3);t(199.4,"bugh",.10,-.3);t(204.92,"telapak",.19,-.2);t(204.2,"kain",.06,-.25);t(212.2,"napas",.075,-.1,None,.28);t(212.62,"napas",.05,-.1,None,.45)
t(fr(5268),"telapak",.12,-.2);t(fr(5284),"kain",.045,-.3)
TK=[S["tok"](1),S["tok"](.8)]
t(fr(5290),TK[0],.5,-.3,None,"tok");t(fr(5298),TK[1],.40,-.3,None,"tok")
t(226.5,"sol",.13,-.35);t(226.95,"sol",.12,-.35);t(227.5,"kursi",.16,-.3);t(228.25,"napas",.10,-.3,None,.42);t(229.6,"napas",.05,-.3,None,.6)
t(236.45,"rantang",.13,.35);t(238.15,"sol",.12,-.3);t(238.6,derit(.16,800,1300,.4),.06,-.3,None,"sol berputar")
for i in range(9): t(238.95+i*(.33-.012*i),"sol",.13+.006*i,-.3+.04*i)
t(241.9,pintu(1.5),.17,0,None,"pintu lift");t(243.35,"bugh",.17);t(242.6,"napas",.06,0,None,.5);t(243.5,"napas",.05,0,None,.6)
t(244.4,"klik",.18,-.3);m=lp(np.sin(2*np.pi*66*T(3))+W(3)*.5,260)*np.interp(T(3),[0,.4,2.2,3],[0,1,.8,0]);t(244.5,m,.09,0,None,"motor lift naik");t(246.0,"bel",.16,.1);t(247.3,pintu(.95),.14,0,None,"pintu lift")
for i in range(5): t(248.2+i*.37,"solbasah",.12,.0)
# Babak VII
for i in range(6): t(250.2+i*.38,"solbasah",.10,-.7+.06*i)
t(252.45,"kain",.09,-.4);t(253.1,"kain",.07,-.4);t(254.3,"kotak",.05,.0);t(255.3,"kotak",.10,.15)
t(257.15,"kursi",.17,-.35);[t(Q["dialog"][36]["kata"][1]+.17+i*.42,"enamel",.06,0) for i in range(3)];t(261.1,"enamel",.05,-.1);t(262.25,"napas",.06,-.3,None,1.0)
t(264.4,"getar",.13,0,None,.55);t(268.3,lp(S["getar"](.24),500),.10,0,None,"getar teredam");t(268.68,lp(S["getar"](.24),420),.07,0,None,"getar teredam");t(fr(6492),"kotak",.12,0)
for i in range(4): t(274.45+i*1.4,"kain",.022,.5)
t(282.25,"kain",.10,-.25);t(282.5,"telapak",.15,-.25);t(282.52,"teredam",.15,-.25);t(283.7,"teredam",.10,-.25);t(284.7,"napas",.05,-.25,None,.3)
t(287.5,"kain",.06,-.25);t(287.95,"enamel",.03,-.1);t(288.35,"enamel",.06,-.1);t(288.4,keruk(.42),.075,-.1,None,"sendok mengeruk");t(289.9,"enamel",.015,-.2);t(290.02,"kunyah",.05,-.25)
for i in range(5): t(290.7+i*.56,"kunyah",.045-.004*i,-.25)
t(291.7,"enamel",.035,-.1);t(294.35,"enamel",.06,-.1);k=keruk(.86);k[int(.8*SR):]*=np.linspace(1,0,len(k)-int(.8*SR));t(294.45,k,.15,-.08,None,"sendok mengeruk terakhir")
# Suasana
def bus(a,b,x,g,f=.35):
  i,j=int(a*SR),min(N,int(b*SR)); n=j-i; x=x[:n]; e=np.minimum(1,np.minimum(np.arange(n)/(f*SR+1),np.arange(n)[::-1]/(f*SR+1))); AM[i:j]+=(x.T*e).T*g; 
def st(f,d): return np.stack([f(W(d)),f(W(d))],1)
def tetes(d,r,lo,hi):
  y=np.zeros((int(d*SR)+SR,2))
  for a in np.cumsum(R.exponential(1/r,int(d*r*1.5)+3)):
    if a>=d: break
    f=R.uniform(lo,hi); x=np.sin(2*np.pi*f*T(.06)*(1+.6*T(.06)/.06))*env(.06,.001,.011)*R.uniform(.2,1); p=R.uniform(.2,.8); k=int(a*SR); y[k:k+len(x),0]+=x*(1-p); y[k:k+len(x),1]+=x*p
  return y
def norm(x): return x/np.sqrt((x**2).mean())
def hujan(d): return norm(st(lambda x:bp(x,900,7500),d)+.8*st(lambda x:lp(x,500),d))
def kipas(d,f=50): t_=T(d); h=sum(np.sin(2*np.pi*f*k*t_+k)/k**1.4 for k in(1,2,3,5)); return norm(st(lambda x:bp(x,180,900),d)*.8+np.stack([h,h],1)*.12)
def dengung(d): t_=T(d); h=sum(g*np.sin(2*np.pi*f*t_+i) for i,(f,g) in enumerate([(100,1),(200,.55),(300,.22),(400,.16),(700,.05)])); h=h*(1+.03*np.sin(2*np.pi*.37*t_)); return norm(np.stack([h,h*.96],1)+st(lambda x:bp(x,150,700),d)*.7)
def goreng(d): x=st(lambda x:hp(x,3200),d); m=np.interp(T(d),np.linspace(0,d,int(d*30)),R.uniform(.25,1,int(d*30))); return norm(x*m[:,None])
def jalanan(d): x=st(lambda x:lp(x,260),d); m=np.interp(T(d),np.linspace(0,d,int(d/2.2)+3),R.uniform(.25,1,int(d/2.2)+3)); return norm(x*m[:,None])
bus(0,30.2,hujan(30.2),.013);bus(0,30.2,tetes(30.2,26,900,2600),.05);bus(0,8.0,goreng(8),.010);bus(7,30.2,goreng(23.2),.0045);bus(0,30.2,kipas(30.2),.005);bus(0,30.2,jalanan(30.2),.008)
bus(30,38.9,hujan(8.9),.017,.15);bus(30,38.9,tetes(8.9,34,1400,3600),.045,.15);bus(38.6,57.2,kipas(18.6),.009,.4)
bus(35,62.4,norm(st(lambda x:lp(x,220),27.4)),.006,.4)
bus(62.2,243.4,dengung(181.2),.0072,.8);e=np.interp(np.arange(N)/SR,[0,192,194.2,214,216,219,220,300],[1,1,.55,.55,.8,.8,1,1]);AM[int(63*SR):int(243*SR)]*=e[int(63*SR):int(243*SR),None]
bus(243.3,250.2,kipas(6.9),.010,.3);bus(247.4,250.2,hujan(2.8),.006,.4)
bus(250,295,kipas(45),.0055,.25);bus(250,295,tetes(45,2.2,800,2200),.05,.2);bus(250,295,jalanan(45),.010,.25);bus(250,295,hujan(45),.0024,.25);bus(272,295,dengung(23),.0036,3)
for a in(6.5,24.4,266.5,279.0): 
  m=mesin(3.2,([0,1.6,3.2],[74,82,64]))*np.sin(np.pi*T(3.2)/3.2)**2; x=np.stack([m*np.linspace(1,.2,len(m)),m*np.linspace(.2,1,len(m))],1); bus(a,a+3.2,norm(x),.006,.3)
AM[int(295*SR):]=0; EF[int(295.25*SR):]=0
# Ruang per lokasi
def setiap(B,bag):
  O=np.zeros_like(B)
  for a,b,d,k in bag:
    i,j=int(a*SR),int(b*SR); x=np.concatenate([B[i:j],np.zeros((int(.6*SR),2))]); y=np.stack([ruang(x[:,c],d,k) for c in(0,1)],1); e=min(N,i+len(y)); O[i:e]+=y[:e-i]
  return O
BG=[(0,35,.22,.16),(35,62,.42,.34),(62,244,.38,.26),(244,250,.42,.34),(250,300,.22,.16)]
PAN=dict(ojol=-.12,asih=.14,lela=.12)
for d in Q["dialog"]:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); g=dict(D08=.8,D31=.9,D32=.95,D40=1.0,D41=.62).get(d["id"],1.0); x=x*g*.92; k=int(round(d["mulai"]*SR)); p=PAN[d["siapa"]]*(0 if d["shot"] in("S09","S18") else 1); DL[k:k+len(x),0]+=x*np.cos((p+1)*np.pi/4)*1.35; DL[k:k+len(x),1]+=x*np.sin((p+1)*np.pi/4)*1.35
DL=setiap(DL,[(a,b,d,k*.62) for a,b,d,k in BG]); EF=setiap(EF,BG)
for f in(4296,6780): i=int(f/24*SR); n=int(.12*SR); DL[i:i+n]*=np.linspace(1,0,n)[:,None]; DL[i+n:i+int(.9*SR)]=0
EF[int(295.25*SR):]=0
a=np.abs(DL).max(1); d=np.convolve(a[::48],np.ones(120)/120,"same"); d=np.repeat(np.clip(d/.05,0,1),48)[:N]; d=np.pad(d,(0,N-len(d))); AM*=(1-.32*d)[:,None]
mix=DL+EF*.95+AM
try:
  import pyloudnorm as pl; L=pl.Meter(SR).integrated_loudness(mix)
except ImportError: L=None
def lufs(x):
  y=sosfilt(np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585]]),x,axis=0); y=sosfilt(np.array([[1,-2,1,1,-1.99004745483398,.99007225036621]]),y,axis=0); n=int(.4*SR); z=np.array([(y[i:i+n]**2).mean(0).sum() for i in range(0,len(y)-n,n//4)]); l=-.691+10*np.log10(z+1e-12); g=z[l>-70]; r=-.691+10*np.log10(g.mean())-10; return -.691+10*np.log10(z[(l>-70)&(l>r)].mean())
G=10**((-16-lufs(mix))/20); mix*=G
def batas(x,c=.82):
  p=np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1); g=np.minimum(1,c/np.maximum(p,1e-9)); w=int(.004*SR); from scipy.ndimage import minimum_filter1d,uniform_filter1d; return x*uniform_filter1d(minimum_filter1d(g,2*w+1),2*w+1)[:,None]
mix=batas(mix); tp=20*np.log10(np.abs(resample_poly(mix,4,1,axis=0)).max()); assert len(mix)==14_400_000
sf.write(D/"audio/mix.wav",mix,SR,subtype="PCM_16"); ((D/"_kerja"/"stem")).mkdir(parents=True,exist_ok=True)
for n,x in(("dialog",DL),("efek",EF*.95),("suasana",AM)): sf.write(str(D/"_kerja"/f"stem/{n}.wav"),np.clip(x*G,-1,1),SR,subtype="PCM_16")
with open(D/"audio/manifest-bunyi.csv","w",newline="",encoding="utf8") as f: w=csv.writer(f); w.writerow(["detik","bunyi","keras","asal","status"]); w.writerows(sorted(MAN)); w.writerows([[d["mulai"],"dialog "+d["id"],"", "suara-as.mp3 (asli)" if d["id"]=="D14" else "VoxCPM2, suara AI","menunggu penilaian"] for d in Q["dialog"]])
print("LUFS",round(lufs(mix),2),"true peak",round(tp,2),"dB; ekor 296-300 puncak",round(float(np.abs(mix[296*SR:]).max()),5)); dl,ot=DL*G,(EF*.95+AM)*G
for d in Q["dialog"]:
  i,j=int(d["mulai"]*SR),int(d["akhir"]*SR); a,b=[np.sqrt((x[i:j]**2).mean()) for x in(dl,ot)]; 
  if 20*np.log10(a/b)<9: print(" tipis",d["id"],round(20*np.log10(a/b),1),"dB")
